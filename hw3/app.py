import os
import sys
import subprocess
import json
import textwrap
from typing import Literal, Any, Optional, TypedDict
from langchain_core import messages
from pydantic import BaseModel, Field, model_validator

from langgraph.graph import StateGraph, MessagesState, END
from langgraph.graph.message import AnyMessage
from langgraph.prebuilt import ToolNode
from langgraph.checkpoint.memory import MemorySaver

from langchain_core.messages import HumanMessage, AIMessage, ToolMessage, BaseMessage
from langchain_core.tools import tool

from langchain_experimental.tools import PythonREPLTool
from langchain_community.tools.file_management.read import ReadFileTool
from langchain_community.tools.file_management.list_dir import ListDirectoryTool
from langchain_community.tools.file_management.file_search import FileSearchTool

if len(sys.argv) != 2:
    print(f"Usage: {sys.argv[0]} /path/to/repo")
    sys.exit(1)

REPO_PATH = sys.argv[1]

# -------------------------
# Tools
# -------------------------
@tool
def execute_command(command: str) -> str:
    """Executes a shell command and returns the output."""
    result = subprocess.run(
        command,
        shell=True,
        cwd=REPO_PATH,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    if result.returncode == 0:
        return result.stdout
    return f"Error:\n{result.stderr}"


@tool
def repo_summary() -> str:
    """
    Provides a structured summary of the repository's state. Useful for when needing info on the repository. 

    Returns JSON with the following keys:
      - branch: conains branch info with subkeys for oid, head, upstream, ahead, and behind
      - stash: conatins number of stash entries
      - files_by_state: contains a info on all staged/unstaged/unmerged/untracked/ignored files
      - counts: contains counts for different file by their state
      - clean: true if and only no staged/unstaged/unmerged/untracked files
    """
    result = subprocess.run(
        ["git", "status", "--porcelain=v2", "--show-stash", "-b"],
        cwd=REPO_PATH,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    if result.returncode != 0:
        return json.dumps({"error": result.stderr.strip()}, indent=2)

    branch: dict[str, object] = {
        "oid": None,
        "head": None,
        "upstream": None,
        "ahead": None,
        "behind": None,
    }
    stash = 0
    staged_paths: set[str] = set()
    unstaged_paths: set[str] = set()
    unmerged_paths: set[str] = set()
    untracked_paths: set[str] = set()
    ignored_paths: set[str] = set()

    # parses the various types of header lines 
    def parse_header(line: str) -> None:
        """Parse header lines.

        Args:
          line (str): a single header line
        Returns:
          None
        """
        nonlocal stash
        parts = line.split() # parts[0] = '#', parts[1] holds header type, parts[2:] holds value(s)
        if len(parts) < 3:
            return
        header_type = parts[1]
        if header_type == "branch.oid":
            branch["oid"] = parts[2]
        elif header_type == "branch.head":
            branch["head"] = parts[2]
        elif header_type == "branch.upstream":
            branch["upstream"] = parts[2]
        elif header_type == "branch.ab":
            ahead = None
            behind = None
            for tok in parts[2:]:
                # ahead
                if tok.startswith("+"):
                    # try/except in case of failed cast
                    try:
                        ahead = int(tok[1:])
                    except ValueError:
                        ahead = None
                # behind
                elif tok.startswith("-"):
                    try:
                        behind = int(tok[1:])
                    except ValueError:
                        behind = None
            branch["ahead"] = ahead
            branch["behind"] = behind
        elif header_type == "stash":
            try:
                stash = int(parts[2])
            except ValueError:
                stash = 0

    def apply_xy(xy: str, path: str) -> None:
        """Read the state (XY) string and add path to proper group.

        Args:
          line (str): XY (staged, unstaged, modified, etc)
          path (str): file path
        Returns:
          None
        """
        if len(xy) != 2:
            return
        if xy[0] != ".":
            staged_paths.add(path)
        if xy[1] != ".":
            unstaged_paths.add(path)

    def parse_ordinary(line: str) -> None:
        """Parse an ordinary changed entry.

        Args:
          line (str): a single header line
        Returns:
          None
        """
        parts = line.split(" ", maxsplit=8)
        if len(parts) < 9:
            return
        xy = parts[1]
        path = parts[8]
        apply_xy(xy, path)

    def parse_rename_copy(line: str) -> None:
        """Parse a renamed or copied changed entry. This needs a seperate function as these entries have more fields than the ordinary.

        Args:
          line (str): a single header line
        Returns:
          None
        """
        parts = line.split(" ", maxsplit=9)
        if len(parts) < 10:
            return
        xy = parts[1]
        paths_field = parts[9]
        path = paths_field.split("\t", 1)[0]
        apply_xy(xy, path)

    def parse_unmerged(line: str) -> None:
        """Parse an unerged entry.

        Args:
          line (str): a single header line
        Returns:
          None
        """
        parts = line.split(" ", maxsplit=10)
        if len(parts) < 11:
            return
        path = parts[10]
        unmerged_paths.add(path)

    def parse_untracked(line: str) -> None:
        """Parse an untracked entry.

        Args:
          line (str): a single header line
        Returns:
          None
        """
        if len(line) >= 3:
            untracked_paths.add(line[2:])

    def parse_ignored(line: str) -> None:
        """Parse an ignored entry.

        Args:
          line (str): a single header line
        Returns:
          None
        """
        if len(line) >= 3:
            ignored_paths.add(line[2:])

    for line in result.stdout.splitlines():
        if not line:
            continue
        if line.startswith("# "):
            parse_header(line)
        elif line.startswith("1 "):
            parse_ordinary(line)
        elif line.startswith("2 "):
            parse_rename_copy(line)
        elif line.startswith("u "):
            parse_unmerged(line)
        elif line.startswith("? "):
            parse_untracked(line)
        elif line.startswith("! "):
            parse_ignored(line)

    files_by_state = {
        "staged": sorted(staged_paths),
        "unstaged": sorted(unstaged_paths),
        "unmerged": sorted(unmerged_paths),
        "untracked": sorted(untracked_paths),
        "ignored": sorted(ignored_paths),
    }
    counts = {
        "staged": len(staged_paths),
        "unstaged": len(unstaged_paths),
        "unmerged": len(unmerged_paths),
        "untracked": len(untracked_paths),
        "ignored": len(ignored_paths),
    }
    clean = (
        counts["staged"] == 0
        and counts["unstaged"] == 0
        and counts["unmerged"] == 0
        and counts["untracked"] == 0
    )
    summary = {
        "repo_path": REPO_PATH,
        "branch": branch,
        "stash": stash,
        "files_by_state": files_by_state,
        "counts": counts,
        "clean": clean,
    }
    return json.dumps(summary, indent=2)

class RecentCommitsInput(BaseModel):
    """Validater to confirm agent does not request over 30 recent commits"""
    n: int = Field(default=10, description="Number of recent commits to return (must be in range 1-30).")
    @model_validator(mode="before")
    def validate_n(cls, values: dict[str, any]) -> dict[str, any]:
        n = values.get("n", 10)
        if not isinstance(n, int) or not (1 <= n <= 30):
            raise ValueError("Malformed n: must be an integer between 1 and 30")
        return values
@tool("recent_commits", args_schema=RecentCommitsInput, return_direct=True)
def recent_commits(n: int = 10) -> str:
    """
    Provides information on the 'n' most recent commits in the repository.  

    Args:
      n (int): Number of commits to include, default is 10

    Returns JSON with the following keys:
      - repo_path: contains the repository's path
      - n: contains the number of commits 
      - commits: contains a list of {hash, author_name, author_email, date, subject}
    """

    # format: hash, author_name, author_email, date, subject
    # fields are seperated by ASCII field seperator (31)
    # record terminated by ASCII record seperator (30). 
    fmt = "%H%x1f%an%x1f%ae%x1f%ad%x1f%s%x1e"
    result = subprocess.run(
        ["git", "log", f"-n{n}", "--date=iso-strict", f"--pretty=format:{fmt}"],
        cwd=REPO_PATH,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    if result.returncode != 0:
        return json.dumps({"error": result.stderr.strip()}, indent=2)

    raw = result.stdout
    records = [r for r in raw.split("\x1e") if r]
    commits: list[dict[str, str]] = []
    for record in records:
        # was getting \n in some fields, so added some extra stripping to remove whitespace
        record = record.strip()
        if not record:
            continue 
        fields = [f.strip() for f in record.split("\x1f")]
        if len(fields) != 5:
            continue
        commits.append(
            {
                "hash": fields[0],
                "author_name": fields[1],
                "author_email": fields[2],
                "date": fields[3],
                "subject": fields[4],
            }
        )

    return_dict = {
        "repo_path": REPO_PATH,
        "n": n,
        "commits": commits,
        # this field was added because the agent was getting the ordering wrong in testing
        "commit_ordering": "most recent commit comes first in the commits list",
    }
    return json.dumps(return_dict, indent=2)

@tool
def diff_changes() -> str:
    """
    Provides diffs per file for both unstaged and staged changes.

    Returns JSON with the following keys:
      - repo_path: contains the repository's path
      - unstaged: unstaged files with the subfields
          - files: list of filenames included
          - diffs: per file diffs 
      - staged: staged files with the subfields
          - files: list of filenames included
          - diffs: per file diffs 
      - truncated: true if any diffs had to be truncated (therefore if true, be aware you do not have the full diff for all files)
      - limits: the maximum sizes before truncation happens
          - "max_files_per_bucket": max number of files each of staged or unstaged can hold
          - "max_chars_total": total number of allowed character across all diffs
    """
    def run(cmd: list[str]) -> tuple[int, str, str]:
        r = subprocess.run(
            cmd,
            cwd=REPO_PATH,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        return r.returncode, r.stdout, r.stderr

    rc, out, err = run(["git", "diff", "--name-only"])
    if rc != 0:
        return json.dumps({"error": err.strip()}, indent=2)
    unstaged_files = [ln.strip() for ln in out.splitlines() if ln.strip()]
    rc, out, err = run(["git", "diff", "--cached", "--name-only"])
    if rc != 0:
        return json.dumps({"error": err.strip()}, indent=2)
    staged_files = [ln.strip() for ln in out.splitlines() if ln.strip()]

    max_files_per_bucket = 10
    max_chars_total = 30000
    total = 0
    truncated = False
    unstaged_diffs: dict[str, str] = {}
    staged_diffs: dict[str, str] = {}

    def add_diff(bucket: dict[str, str], cmd: list[str], path: str) -> None:
        nonlocal total, truncated
        if truncated:
            return

        rc, diff, err = run(cmd)
        if rc != 0:
            bucket[path] = f"Error:\n{err.strip()}"
            return

        # if we reach the limit
        if total + len(diff) > max_chars_total:
            remaining = max_chars_total - total
            if remaining > 0:
                bucket[path] = diff[:remaining] + "\n...TRUNCATED...\n"
            truncated = True
            return

        bucket[path] = diff
        total += len(diff)

    for path in unstaged_files[:max_files_per_bucket]:
        add_diff(unstaged_diffs, ["git", "diff", "--", path], path)
        if truncated:
            break

    for path in staged_files[:max_files_per_bucket]:
        add_diff(staged_diffs, ["git", "diff", "--cached", "--", path], path)
        if truncated:
            break

    return json.dumps(
        {
            "repo_path": REPO_PATH,
            "unstaged": {
                "files": unstaged_files,
                "diffs": unstaged_diffs,
            },
            "staged": {
                "files": staged_files,
                "diffs": staged_diffs,
            },
            "truncated": truncated,
            "limits": {
                "max_files_per_bucket": max_files_per_bucket,
                "max_total_chars": max_chars_total,
            },
        },
        indent=2,
    )

python_repl = PythonREPLTool()
read_file = ReadFileTool(root_dir=REPO_PATH)
list_dir = ListDirectoryTool(root_dir=REPO_PATH)
file_search = FileSearchTool(root_dir=REPO_PATH)

# per function tool nodes
git_tools = [repo_summary, recent_commits, diff_changes]
fs_tools = [read_file, list_dir, file_search]
repl_tools = [python_repl]
terminal_tools = [execute_command]

git_tools_node = ToolNode(git_tools)
fs_tools_node = ToolNode(fs_tools)
repl_tools_node = ToolNode(repl_tools)
terminal_tools_node = ToolNode(terminal_tools)

# mapping to give tool name -> tool node
TOOL_TO_NODE: dict[str, str] = {
    "repo_summary": "git_tools",
    "recent_commits": "git_tools",
    "diff_changes": "git_tools",
    "read_file": "fs_tools",
    "list_directory": "fs_tools",
    "file_search": "fs_tools",
    "python_repl": "repl_tools",
    "Python_REPL": "repl_tools",
    "execute_command": "terminal_tools",
}

# tools to get human review for
DANGEROUS_TOOL_NODES = {"terminal_tools", "repl_tools"}

# -------------------------
# LLM
# -------------------------
from langchain_google_genai import ChatGoogleGenerativeAI, HarmCategory, HarmBlockThreshold
tools_llm = ChatGoogleGenerativeAI(
    model=os.getenv("GOOGLE_MODEL"),
    safety_settings={
        HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT: HarmBlockThreshold.BLOCK_NONE
    },
).bind_tools(git_tools + fs_tools + repl_tools + terminal_tools)
planner_llm = ChatGoogleGenerativeAI(
    model=os.getenv("GOOGLE_MODEL"),
    safety_settings={
        HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT: HarmBlockThreshold.BLOCK_NONE
    },
)

# -------------------------
# Graph nodes
# -------------------------
class AppState(TypedDict):
    messages: list[AnyMessage]
    user_request: str
    plan: Optional[dict[str, Any]]
    step_index: int
    step_results: dict[str, Any]
    completed_steps: set[int]

#def call_model(state: MessagesState):
#    response = tools_llm.invoke(state["messages"])
#    return {"messages": [response]}

def plan_node(state: AppState):
    user_request = state["user_request"]

    prompt = f"""
    You are a planner for use in a dev assistant tool (operating inside a local git repository).
    You MUST Return STRICT JSON only that follows the below schema exactly.

    Schema:
    {{
      "steps": [
        {{ "type": "repo_summary" }},
        {{ "type": "recent_commits", "n": 3 }},
        {{ "type": "diff_changes" }},
        {{ "type": "execute_command", "command": "<shell command>" }},
        {{ "type": "run_tests", "target": "<path or module>" }},
        {{ "type": "git_stage", "paths": ["<path>"] }},
        {{ "type": "git_commit", "message": "<message>" }},
        {{ "type": "git_push" }},
        {{
          "type": "conditional",
          "if": "tests_pass",
          "then": [ ...steps... ],
          "else": [ ...steps... ]
        }}
        {{ "type": "respond" }},
      ]
    }}

    Rules:
    - Create steps that correspond only for what the user asked.
    - Ensure there is always a final step in the plan of type "respond" (except for plans that use run_tests step) so that every plan ends in a natural language response
    - Prefer git tools (repo_summary/recent_commits/diff_changes) for git questions, but use other tools if these can not accomplish the task.
    - For unit test requests, include run_tests and expect execution via filesystem tools + PythonREPL.
    - Only include git_stage/git_commit/git_push if that is explicitly requested by the user.
    - recent_commits(n) must be between 1 and 30.

    Return the expected JSON only. Include nothing else.

    User request: {user_request}
    """

    # the model kept putting JSON in code blocks, so this will hopefully make this more robust
    def extract_json(text: str) -> str:
        text = text.strip()
        if text.startswith("```"):
            lines = text.splitlines()
            lines = lines[1:]
            # remove trailing ```
            if lines and lines[-1].strip().startswith("```"):
                lines = lines[:-1]
            text = "\n".join(lines).strip()
        return text
    raw = planner_llm.invoke(prompt).content
    cleaned_up = extract_json(raw)

    try:
        plan = json.loads(cleaned_up)
        if not isinstance(plan, dict) or "steps" not in plan:
            plan = {"error": "malformed_plan", "raw": raw, "steps": []}
    except Exception as e:
        plan = {"error": f"json_parse_failed: {e}", "raw": raw, "steps": []}

    plan_msg = AIMessage(content="PLAN\n" + json.dumps(plan, indent=2))
    return {"plan": plan, "step_index": 0, "step_results": {}, "completed_steps": set(), "messages": [plan_msg]}

def execute_step_node(state: AppState):
    plan = state.get("plan") or {}
    steps = plan.get("steps", [])
    i = state.get("step_index", 0)
    completed = state.get("completed_steps", set())
    # to avoid duplicate tool calls
    if i in completed:
      return {}

    if not isinstance(steps, list) or i >= len(steps):
        return {}

    step = steps[i]
    # this should be the final step in all plans, so we pass a different instruction and return.
    if isinstance(step, dict) and step.get("type") == "respond":
        prompt = HumanMessage(content=(
            f"Original user request: {state['user_request']}\n\n"
            "Summarize the tool results as relevant to the above user request.\n"
            "If one of the tool calls was a unit test, and test execution ran zero tests, say so explicitly.\n"
            "Do not call tools."
        ))
        response = tools_llm.invoke(state["messages"] + [prompt])
        return {"messages": [response]}

    if isinstance(step, dict) and step.get("type") == "run_tests":
        target = step.get("target", "")
        code = textwrap.dedent(f""" 
        import os, importlib.util, unittest
        path = {json.dumps(target)}
        spec = importlib.util.spec_from_file_location("target_module", path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        suite = unittest.defaultTestLoader.discover(start_dir=".", pattern="test*.py"
        result = unittest.TextTestRunner(verbosity=2).run(suite)
        print({{"ran": result.testsRun, "failures": len(result.failures), "errors": len(result.errors)}})
        """).strip() #dedent since the indent was causing errors in REPL
        prompt = HumanMessage(content=(
            f"Run unit tests for {target} using ONLY Python_REPL and unittest.\n"
            "Call Python_REPL exactly once with the following code:\n\n" + code
        ))
        response = tools_llm.invoke(state["messages"] + [prompt])
        return {"messages": [response]}

    if isinstance(step, dict) and step.get("type") == "execute_command":
        command = step.get("command", "")
        prompt = HumanMessage(content=(
            "Execute this step using the terminal tool.\n"
            "Call execute_command exactly once with the following command:\n\n"
            f"{command}\n"
        ))
        response = tools_llm.invoke(state["messages"] + [prompt])
        return {"messages": [response]}

    instruction = {
        "step_index": i,
        "step": step,
        "repo_path": REPO_PATH,
        "rules": [
            "Execute ONLY this one step.",
            "If a tool is needed, then call the appropriate tool.",
            "You MUST make at most ONE tool call.",
            "Do not advance the plan yourself. You are just executing this one step",
            "If the step is complete, just respond with a normal message and do no tool calls.",
        ],
    }

    exec_msg = HumanMessage(content="EXECUTE_STEP\n" + json.dumps(instruction, indent=2))
    #dbg = AIMessage(content=f"EXEC_STEP index={i} step={json.dumps(step)}")
    response = tools_llm.invoke(state["messages"] + [exec_msg])
    return {"messages": [response]}

def advance_step_node(state: AppState):
    i = state.get("step_index", 0)
    completed = state.get("completed_steps", set())
    completed.add(i)
    return {"step_index": i + 1, "completed_steps": completed}

def human_review_node(state: AppState):
    """
    No message to return.  Execution pauses here due to interrupt_before.
    """
    return {}

# -------------------------
# Routing
# -------------------------

#def route_after_call(state: AppState) -> Literal[
#    "human_review",
#    "git_tools",
#    "fs_tools",
#    "repl_tools",
#    "terminal_tools",
#    END,
#]:
#    last = state["messages"][-1]
#    if isinstance(last, AIMessage) and last.tool_calls:
#        # only get human review on DANGEROUS_TOOL_NODES
#        tool_name = last.tool_calls[0]["name"]
#        node = TOOL_TO_NODE.get(tool_name)
#        if node is None:
#            return "human_review"
#        if node in DANGEROUS_TOOL_NODES:
#            return "human_review"
#        return node
#    return END

def route_after_execute_step(state: AppState) -> Literal[
    "human_review",
    "git_tools",
    "fs_tools",
    "repl_tools",
    "terminal_tools",
    "advance_step",
    END,
]:
    last = state["messages"][-1]
    plan = state.get("plan") or {}
    steps = plan.get("steps", [])
    i = state.get("step_index")
    if not isinstance(steps, list) or i >= len(steps):
        return END

    if isinstance(last, AIMessage) and last.tool_calls:
        tool_name = last.tool_calls[0]["name"]
        node = TOOL_TO_NODE.get(tool_name)
        if node is None:
            return "human_review"
        if node in DANGEROUS_TOOL_NODES:
            return "human_review"
        return node

    # since no tool calls, then advance to next step
    return "advance_step"

def route_after_human(state: AppState) -> Literal["git_tools", "fs_tools", "repl_tools", "terminal_tools", "execute_step"]:
    """
    If the last message is still an AI tool call → user approved → execute tool.
    Otherwise → go back to model.
    """
    last = state["messages"][-1]
    if isinstance(last, AIMessage) and last.tool_calls:
        tool_name = last.tool_calls[0]["name"]
        node = TOOL_TO_NODE.get(tool_name)
        if node is None:
            return "execute_step"
        return node
    return "execute_step"

# -------------------------
# Build workflow
# -------------------------

workflow = StateGraph(AppState)

#workflow.add_node("call", call_model)
workflow.add_node("plan", plan_node)
workflow.add_node("execute_step", execute_step_node)
workflow.add_node("advance_step", advance_step_node)
workflow.add_node("human_review", human_review_node)
workflow.add_node("git_tools", git_tools_node)
workflow.add_node("fs_tools", fs_tools_node)
workflow.add_node("repl_tools", repl_tools_node)
workflow.add_node("terminal_tools", terminal_tools_node)
workflow.set_entry_point("plan")

#workflow.add_conditional_edges("call", route_after_call)
workflow.add_conditional_edges("execute_step", route_after_execute_step)
workflow.add_conditional_edges("human_review", route_after_human)

workflow.add_edge("plan", "execute_step")
workflow.add_edge("advance_step", "execute_step")
workflow.add_edge("git_tools", "advance_step")
workflow.add_edge("fs_tools", "advance_step")
workflow.add_edge("repl_tools", "advance_step")
workflow.add_edge("terminal_tools", "advance_step")

app = workflow.compile(
    checkpointer=MemorySaver(),
    interrupt_before=["human_review"],
)

# -------------------------
# Human feedback handler
# -------------------------
def get_feedback(app, thread):
    state = app.get_state(thread)
    last = state.values["messages"][-1]

    tool_call = last.tool_calls[0]
    tool_call_id = tool_call["id"]
    tool_name = tool_call["name"]

    user_response = input(
        "\nPress 'y' to approve the tool call\n"
        "or describe how it should be changed:\n> "
    )

    if user_response.strip().lower() == "y":
        return

    feedback = ToolMessage(
        content=f"User requested changes: {user_response}",
        tool_call_id=tool_call_id,
        name=tool_name,
    )

    app.update_state(
        thread,
        {"messages": [feedback]},
        as_node="human_review",
    )


# -------------------------
# REPL loop
# -------------------------

thread = {"configurable": {"thread_id": "1"}}

print(
  "This app implements a human-in-the-loop git helper and task runner.\n"
  f"Target repo: {REPO_PATH}\n"
  "Provide queries or requests using natural language. Tool calls require human approval and feedback.\n"
  "Enter blank line to exit."
)

while True:
    user_input = input("\n>> ")
    if not user_input:
        break

    inputs = [HumanMessage(content=user_input)]

    last = 0
    for event in app.stream(
        {"messages": inputs, "user_request": user_input, "plan": None, "step_index": 0, "step_results": {}, "completed_steps": set()},
        thread,
        stream_mode="values",
    ):
        event["messages"][-1].pretty_print()

    while app.get_state(thread).next:
        get_feedback(app, thread)

        for event in app.stream(None, thread, stream_mode="values"):
            event["messages"][-1].pretty_print()
