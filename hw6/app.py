import argparse
import collections
import datetime
import math
import os
import queue
import signal
import sys
import threading
import time
from dataclasses import dataclass, field
from typing import Dict, List, Optional

import plotext as plt
from rich.console import Console
from rich.layout import Layout
from rich.live import Live
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

# Scapy imports
from scapy.all import sniff
from scapy.layers.inet import TCP, UDP, IP
from scapy.packet import Packet


@dataclass
class PacketEvent:
    timestamp: float
    size: int
    proto: str  # "TCP", "UDP", "ICMP", "OTHER"
    src_ip: Optional[str] = None
    dst_ip: Optional[str] = None
    src_port: Optional[int] = None
    dst_port: Optional[int] = None


@dataclass
class Bucket:
    start_time: float
    duration: float
    total_packets: int = 0
    total_bytes: int = 0
    proto_bytes: Dict[str, int] = field(default_factory=lambda: collections.defaultdict(int))
    talkers_src_bytes: Dict[str, int] = field(default_factory=lambda: collections.defaultdict(int))
    talkers_dst_bytes: Dict[str, int] = field(default_factory=lambda: collections.defaultdict(int))
    ports_src_bytes: Dict[int, int] = field(default_factory=lambda: collections.defaultdict(int))
    ports_dst_bytes: Dict[int, int] = field(default_factory=lambda: collections.defaultdict(int))


class TrafficAggregator:
    def __init__(self, window_seconds: float, interval: float):
        self.window_seconds = window_seconds
        self.interval = interval
        # Number of buckets needed to cover the window + current incomplete bucket
        self.num_buckets = math.ceil(window_seconds / interval) + 1
        self.buckets: collections.deque[Bucket] = collections.deque(maxlen=self.num_buckets)
        
        # Initialize with one bucket starting at current time (aligned to interval if desired, 
        # but simple start time is fine)
        self.add_bucket(time.time())

    def add_bucket(self, timestamp: float):
        self.buckets.append(Bucket(start_time=timestamp, duration=self.interval))

    def process_event(self, event: PacketEvent):
        # Find the appropriate bucket. 
        # In a strict live system, events usually fall into the latest bucket.
        # If processing lag occurs, they might fall into previous buckets.
        
        if not self.buckets:
            return

        current_bucket = self.buckets[-1]
        
        # If event is newer than current bucket's end, create new buckets
        while event.timestamp >= current_bucket.start_time + current_bucket.duration:
            next_start = current_bucket.start_time + current_bucket.duration
            self.add_bucket(next_start)
            current_bucket = self.buckets[-1]

        # Use the latest bucket for now (simple approximation for live view)
        # Ideally we'd binary search or index, but for live tailing, it's usually the last one.
        target_bucket = self.buckets[-1]
        
        target_bucket.total_packets += 1
        target_bucket.total_bytes += event.size
        target_bucket.proto_bytes[event.proto] += event.size
        
        if event.src_ip:
            target_bucket.talkers_src_bytes[event.src_ip] += event.size
        if event.dst_ip:
            target_bucket.talkers_dst_bytes[event.dst_ip] += event.size
        if event.src_port:
            target_bucket.ports_src_bytes[event.src_port] += event.size
        if event.dst_port:
            target_bucket.ports_dst_bytes[event.dst_port] += event.size

    def prune_old_buckets(self, current_time: float):
        # We rely on deque maxlen to handle capacity, 
        # but we can also check time bounds if we want to be strict about 'window-seconds'.
        # The deque maxlen logic is usually sufficient for fixed intervals.
        
        # However, we must ensure we are advancing time even if no packets arrive.
        if not self.buckets:
            self.add_bucket(current_time)
            return

        last_bucket = self.buckets[-1]
        while current_time >= last_bucket.start_time + last_bucket.duration:
            next_start = last_bucket.start_time + last_bucket.duration
            self.add_bucket(next_start)
            last_bucket = self.buckets[-1]

    def get_aggregate_stats(self):
        # Sum up all buckets currently in the deque
        agg = Bucket(start_time=0, duration=0) # Dummy bucket for aggregation
        
        # For plot history
        history_bytes_sec = []
        
        for b in self.buckets:
            agg.total_packets += b.total_packets
            agg.total_bytes += b.total_bytes
            
            for k, v in b.proto_bytes.items():
                agg.proto_bytes[k] += v
            for k, v in b.talkers_src_bytes.items():
                agg.talkers_src_bytes[k] += v
            for k, v in b.talkers_dst_bytes.items():
                agg.talkers_dst_bytes[k] += v
            for k, v in b.ports_src_bytes.items():
                agg.ports_src_bytes[k] += v
            for k, v in b.ports_dst_bytes.items():
                agg.ports_dst_bytes[k] += v

            # Rate for this specific bucket
            if b.duration > 0:
                history_bytes_sec.append(b.total_bytes / b.duration)
            else:
                history_bytes_sec.append(0)

        return agg, history_bytes_sec


def capture_thread_func(iface: str, event_queue: queue.Queue, stop_event: threading.Event):
    def packet_callback(pkt: Packet):
        if stop_event.is_set():
            return

        try:
            ts = time.time()
            size = len(pkt)
            
            proto = "OTHER"
            src_ip = None
            dst_ip = None
            src_port = None
            dst_port = None

            if IP in pkt:
                src_ip = pkt[IP].src
                dst_ip = pkt[IP].dst
                
                if TCP in pkt:
                    proto = "TCP"
                    src_port = pkt[TCP].sport
                    dst_port = pkt[TCP].dport
                elif UDP in pkt:
                    proto = "UDP"
                    src_port = pkt[UDP].sport
                    dst_port = pkt[UDP].dport
                elif "ICMP" in pkt: # Scapy sometimes layers ICMP differently
                    proto = "ICMP"
            
            event = PacketEvent(
                timestamp=ts,
                size=size,
                proto=proto,
                src_ip=src_ip,
                dst_ip=dst_ip,
                src_port=src_port,
                dst_port=dst_port
            )
            event_queue.put(event)
        except Exception:
            # Minimize overhead in capture thread, ignore malformed packets
            pass

    try:
        sniff(iface=iface, prn=packet_callback, store=False, stop_filter=lambda x: stop_event.is_set())
    except PermissionError:
        # This is caught in the main thread usually, but scapy might raise it inside sniff
        pass
    except Exception as e:
        # If sniff fails critically
        pass


def make_layout() -> Layout:
    layout = Layout(name="root")
    layout.split(
        Layout(name="top", ratio=2),
        Layout(name="bottom", ratio=1)
    )
    layout["top"].split_row(
        Layout(name="summary", ratio=1),
        Layout(name="tables", ratio=2)
    )
    return layout


def generate_table(title: str, data: Dict[str, int], top_n: int, value_label="Bytes") -> Table:
    table = Table(title=title, expand=True)
    table.add_column("Key", style="cyan", no_wrap=True)
    table.add_column(value_label, style="magenta", justify="right")
    
    sorted_items = sorted(data.items(), key=lambda x: x[1], reverse=True)[:top_n]
    for k, v in sorted_items:
        table.add_row(str(k), f"{v:,}")
    return table


def main():
    parser = argparse.ArgumentParser(description="Live Network Traffic Analyzer TUI")
    parser.add_argument("--iface", required=True, help="Network interface name")
    parser.add_argument("--interval", type=float, default=0.5, help="UI update cadence and aggregation bucket size (seconds)")
    parser.add_argument("--window-seconds", type=float, default=60.0, help="Rolling window width (seconds)")
    parser.add_argument("--top-n", type=int, default=10, help="Number of rows in top tables")

    args = parser.parse_args()

    # Validation
    if args.interval <= 0:
        print("Error: interval must be > 0", file=sys.stderr)
        sys.exit(1)
    if args.window_seconds <= 0:
        print("Error: window-seconds must be > 0", file=sys.stderr)
        sys.exit(1)
    if args.top_n <= 0:
        print("Error: top-n must be > 0", file=sys.stderr)
        sys.exit(1)

    iface_path = f"/sys/class/net/{args.iface}"
    if not os.path.exists(iface_path):
        print(f"Interface does not exist: {args.iface}", file=sys.stderr)
        sys.exit(2)

    # Permissions check (simple attempt to bind raw socket, scapy does this internally but we want fail-fast message)
    if os.geteuid() != 0:
        # We can't easily check CAP_NET_RAW from python without deps, so we rely on try/catch around sniff or socket
        # But user asked for specific error message on permission fail. 
        # We will attempt a test socket creation.
        try:
            import socket
            s = socket.socket(socket.AF_PACKET, socket.SOCK_RAW, socket.ntohs(0x0003))
            s.close()
        except PermissionError:
            print("Capture needs CAP_NET_RAW capabilities", file=sys.stderr)
            sys.exit(1)
        except Exception:
             # Interface might be down or other issue, but let scapy handle it or fail later
             pass

    # Setup Queues and Threads
    event_queue = queue.Queue()
    stop_event = threading.Event()

    aggregator = TrafficAggregator(args.window_seconds, args.interval)

    # Start Capture Thread
    cap_thread = threading.Thread(
        target=capture_thread_func, 
        args=(args.iface, event_queue, stop_event),
        daemon=True
    )
    cap_thread.start()

    # Setup UI
    console = Console()
    layout = make_layout()

    # Handle Ctrl+C
    def signal_handler(sig, frame):
        stop_event.set()
        # Give capture thread a moment (it might be blocking on sniff select)
        # Scapy sniff loop checks stop_filter.
        sys.exit(0)

    signal.signal(signal.SIGINT, signal_handler)

    with Live(layout, refresh_per_second=1/args.interval, screen=True, console=console) as live:
        try:
            while not stop_event.is_set():
                start_loop = time.time()

                # Drain Queue
                while True:
                    try:
                        evt = event_queue.get_nowait()
                        aggregator.process_event(evt)
                    except queue.Empty:
                        break
                
                # Advance time in aggregator (adds buckets if needed)
                aggregator.prune_old_buckets(time.time())

                # Get stats
                agg_stats, history_rates = aggregator.get_aggregate_stats()

                # --- Update UI ---
                
                # Summary Panel
                total_duration = min(args.window_seconds, len(aggregator.buckets) * args.interval)
                if total_duration <= 0: total_duration = args.interval # prevent div0
                
                bps = agg_stats.total_bytes / total_duration
                pps = agg_stats.total_packets / total_duration
                
                summary_text = Text()
                summary_text.append(f"Vibecoded Network Analyzer\n", style="bold green")
                summary_text.append(f"Interface: {args.iface}\n")
                summary_text.append(f"Window: {args.window_seconds}s | Interval: {args.interval}s\n")
                summary_text.append(f"Time: {datetime.datetime.now().strftime('%H:%M:%S')}\n\n")
                
                summary_text.append(f"Total Traffic (Window)\n", style="bold underline")
                summary_text.append(f"Bytes: {agg_stats.total_bytes:,}\n")
                summary_text.append(f"Packets: {agg_stats.total_packets:,}\n")
                summary_text.append(f"Rate: {bps:,.2f} B/s | {pps:,.2f} pkt/s\n\n")

                summary_text.append(f"Protocol Breakdown (Bytes)\n", style="bold underline")
                total_proto_bytes = sum(agg_stats.proto_bytes.values())
                if total_proto_bytes == 0:
                    summary_text.append("No traffic\n")
                else:
                    for proto, b in agg_stats.proto_bytes.items():
                        pct = (b / total_proto_bytes) * 100
                        summary_text.append(f"{proto}: {b:,} ({pct:.1f}%)\n")

                layout["summary"].update(Panel(summary_text, title="Summary"))

                # Top Tables
                tables_layout = Layout()
                tables_layout.split_row(
                    Layout(name="src_ip"),
                    Layout(name="dst_ip"),
                    Layout(name="dst_port")
                )
                
                tables_layout["src_ip"].update(generate_table("Top Src IP", agg_stats.talkers_src_bytes, args.top_n))
                tables_layout["dst_ip"].update(generate_table("Top Dst IP", agg_stats.talkers_dst_bytes, args.top_n))
                
                # Convert port keys to string for table
                ports_dst_str = {str(k): v for k, v in agg_stats.ports_dst_bytes.items()}
                tables_layout["dst_port"].update(generate_table("Top Dst Ports", ports_dst_str, args.top_n))

                layout["tables"].update(tables_layout)

                # Bandwidth Graph (Bottom)
                # Plotext writes to a string which we put in a Panel
                plt.clear_figure()
                plt.theme("dark")
                plt.hlines()
                
                # We need x-axis (time relative) and y-axis (rates)
                y_data = history_rates
                x_data = list(range(len(y_data))) # Just bucket indices for simplicity
                
                plt.plot(x_data, y_data, label="Bytes/sec")
                plt.title("Bandwidth History (Window)")
                plt.xlabel("Buckets")
                plt.ylabel("B/s")
                plt.frame(True)
                
                # Get terminal size to fit plot
                width = console.size.width
                height = console.size.height // 3 # Occupy bottom 1/3 roughly
                if height < 5: height = 5
                
                plt.plotsize(width, height)
                
                # Capture plot output
                plot_str = plt.build()
                # Plotext uses ANSI codes, Rich needs to treat it as raw ANSI text
                layout["bottom"].update(Panel(Text.from_ansi(plot_str), title="Bandwidth Visualizer"))

                # Sleep until next interval
                elapsed = time.time() - start_loop
                sleep_time = max(0.0, args.interval - elapsed)
                time.sleep(sleep_time)

        except KeyboardInterrupt:
            stop_event.set()
            pass
        finally:
            stop_event.set()

if __name__ == "__main__":
    main()
