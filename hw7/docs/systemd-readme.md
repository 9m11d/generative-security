# systemd unit files deep reference

source: systemd.unit manual  
ref: :contentReference[oaicite:0]{index=0}  
ref: :contentReference[oaicite:1]{index=1}  

---

## overview

a unit file is an ini-style configuration file describing a resource managed by systemd  
units represent services, sockets, devices, mounts, timers, targets, slices, scopes, and more  

common sections:

- [Unit] generic metadata and dependency logic  
- type-specific section such as [Service], [Socket], [Timer], etc  
- [Install] enable/disable integration  

unit files are loaded from compiled search paths  
user units and system units use different load paths  

---

## valid unit names

format:


prefix.suffix


suffix must be one of:


.service
.socket
.device
.mount
.automount
.swap
.target
.path
.timer
.slice
.scope


constraints:

- max length 255 chars
- prefix may contain ascii letters, digits, ":", "-", "_", ".", "\"

---

## template units and instances

template form:


name@.service


instance form:


name@instance.service


within template:

- %i expands to instance name
- other specifiers available

lookup behavior:

- systemd first searches literal unit name
- if not found and contains "@", searches template form

---

## aliasing units

aliases are symlinks in unit load paths  

example:


default.target -> graphical.target


rules:

- alias must have same suffix
- template instance alias must preserve instance name
- alias target must be valid unit location
- may be dangling

aliases may also be defined in:


[Install]
Alias=other-name.service


created during:


systemctl enable


---

## drop-in overrides

per-unit drop-in:


foo.service.d/*.conf


rules:

- parsed after main unit
- lexicographic order
- instance drop-ins applied before template drop-ins
- dash prefix hierarchy applies
- lower precedence: /usr/lib
- then /run
- highest precedence: /etc

top-level type drop-in:


service.d/.conf
socket.d/.conf


applies to all units of that type  
lower precedence than name-specific overrides  

---

## masking units

methods:

- empty file
- symlink to /dev/null

result:

- load state = masked
- cannot start

---

## dependency model

requirement deps:

| directive   | meaning |
|------------|----------|
| Wants=     | weak requirement |
| Requires=  | strong requirement |
| Requisite= | must already be active |
| BindsTo=   | strong + stops on unexpected stop |
| PartOf=    | propagate stop/restart only |
| Upholds=   | continuously keep unit running |
| Conflicts= | mutually exclusive |

ordering deps:


Before=
After=


ordering independent of requirement  

common pattern:


Wants=foo.service
After=foo.service


---

## [Unit] key directives

### Description=

human-readable label  
capitalized  
not full sentence  

### Documentation=

uris:


http://
https://
file:
info:
man:


multiple entries allowed  

---

## failure and success triggers


OnFailure=
OnSuccess=


job mode control:


OnFailureJobMode=
OnSuccessJobMode=


---

## propagation directives


PropagatesReloadTo=
ReloadPropagatedFrom=
PropagatesStopTo=
StopPropagatedFrom=


---

## isolation and cleanup


IgnoreOnIsolate=
StopWhenUnneeded=
AllowIsolate=
DefaultDependencies=
SurviveFinalKillSignal=
CollectMode=


---

## rate limiting


StartLimitIntervalSec=
StartLimitBurst=
StartLimitAction=


rate limiting applies to all start attempts  

---

## failure actions


FailureAction=
SuccessAction=
FailureActionExitStatus=
SuccessActionExitStatus=


system mode allows reboot, poweroff, halt, etc  
user mode limited to none, exit, exit-force  

---

## job timeouts


JobTimeoutSec=
JobRunningTimeoutSec=
JobTimeoutAction=
JobTimeoutRebootArgument=


job timeout != service start timeout  

---

## mount dependency helpers


RequiresMountsFor=
WantsMountsFor=


adds Requires=/Wants= and After= for mount units  

---

## conditions

checked at job execution time  
do not move unit to failed  

logical behavior:

- all normal conditions must pass
- if any triggering condition exists, at least one must pass

reset by assigning empty string  

examples:


ConditionPathExists=
ConditionArchitecture=
ConditionVirtualization=
ConditionUser=
ConditionKernelVersion=
ConditionSecurity=
ConditionCPUs=
ConditionMemory=
ConditionOSRelease=
ConditionKernelModuleLoaded=


---

## asserts

same as conditions but fail job loudly  


AssertPathExists=
AssertArchitecture=
AssertVirtualization=
...


does not transition unit to failed state  

---

## [Install] section

used only by systemctl enable/disable  

### Alias=

creates symlinks  

### WantedBy= RequiredBy= UpheldBy=

creates:


target.wants/unit
target.requires/unit
target.upholds/unit


### Also=

auto enable/disable other units  

### DefaultInstance=

used in template units  

---

## specifiers

usable in many fields  

common:

| spec | meaning |
|------|---------|
| %n   | full unit name |
| %N   | without suffix |
| %p   | prefix |
| %i   | instance |
| %I   | unescaped instance |
| %H   | hostname |
| %m   | machine id |
| %u   | username |
| %U   | uid |
| %t   | runtime dir |
| %S   | state dir |
| %%   | literal percent |

---

## escaping for unit names

rules:

- "/" -> "-"
- invalid chars -> "\xNN"
- "." escaped if first char
- "/" path rules collapse duplicates
- "/" root path encoded as "-"

tool:


systemd-escape
systemd-escape --path


---

## enabling a service example


[Unit]
Description=Foo

[Service]
ExecStart=/usr/bin/foo

[Install]
WantedBy=multi-user.target


enable:


systemctl enable foo.service


creates:


/etc/systemd/system/multi-user.target.wants/foo.service


---

## override via drop-in example


/etc/systemd/system/httpd.service.d/local.conf

[Unit]
After=memcached.service
Requires=memcached.service
AssertPathExists=
AssertPathExists=/srv/www

[Service]
Nice=0
PrivateTmp=yes


reset list directives before re-adding  
dependencies cannot be removed in drop-in  

---

## best practices

- prefer Wants= over Requires= when possible  
- combine BindsTo= with After= for strict lifecycle coupling  
- use drop-ins instead of copying vendor units  
- avoid excessive dependency graphs  
- use socket or bus activation when possible  
- mask units with /dev/null for hard disable 

# Service example

Create the drop-in directory /etc/systemd/system/user@.service.d/ and inside create a file that has the extension .conf (e.g. local.conf):

/etc/systemd/system/user@.service.d/local.conf

```
[Service]
Environment="PATH=/usr/lib/ccache/bin:/usr/local/sbin:/usr/local/bin:/usr/bin"
Environment="EDITOR=nano -c"
Environment="BROWSER=firefox"
Environment="NO_AT_BRIDGE=1"
Environment="XDG_STATE_HOME=%h/.local/var/state"
```

Re-using the shell login environment

If you normally set your environment through the shell login mechanisms (i.e. in ~/.profile, ~/.bash_profile, ~/.zprofile, or similar), the shell login environment can be read into a systemd user instance using the systemd.environment-generator(7) logic (as above). Create the following script:

/etc/systemd/user-environment-generators/10-profile

```
#!/bin/sh
env -i -- $SHELL --login -c env | grep -vE '^(_|SHLVL|PWD|OLDPWD)='
```

The script invokes your $SHELL as a login shell, and dumps the resulting environment, while removing ephemeral shell variables. This is executed only once, on manager start, and can be reloaded on demand, using systemctl --user daemon-reload.

It provides the same environment block one gets with a non-interactive login shell — the same environment one would see after loging in through Getty or SSH, but not including anything set in ~/.bashrc, ~/.zshrc, and friends — including the system-wide environment from /etc/profile and /etc/profile.d. This is similar to what e.g. gnome-shell does, which is starting a login shell, and updating systemd with the resulting environment. 
