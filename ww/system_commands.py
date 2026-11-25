"""Platform and cross-platform entry points for existing system tools."""

import platform
import sys
from typing import NoReturn

# Each entry contains the public name, existing command path, and help text.
PROCESS_COMMANDS = (
    ("kill-port", ("proc", "kill-port"), "Kill the process listening on a port"),
    ("kill-pattern", ("proc", "kill-pattern"), "Kill processes matching a pattern"),
)

SYSTEM_COMMANDS = {
    "linux": (
        ("system", ("linux", "system"), "Show a system overview"),
        ("disk", ("linux", "disk"), "Show disk usage"),
        ("battery", ("linux", "battery"), "Show battery status"),
        ("gpu", ("linux", "gpu"), "Show GPU and CUDA details"),
        ("check-fan", ("linux", "check-fan"), "Diagnose loud fans"),
        ("memory", ("memory",), "Diagnose memory on a Linux host over SSH"),
        ("setup", ("linux", "setup"), "Run Linux setup tasks"),
        ("proxy-setup", ("linux", "proxy-setup"), "Configure the APT proxy"),
        ("screen-lock", ("linux", "screen-lock"), "Control GNOME screen locking"),
        ("switch-keys", ("linux", "switch-keys"), "Swap Caps Lock and Left Control"),
        ("pinyin", ("linux", "pinyin"), "Set up Chinese Pinyin input"),
        ("terminal", ("linux", "terminal"), "Open a fullscreen terminal"),
        ("screenshot", ("screenshot-linux",), "Take a screenshot"),
        ("wol", ("linux", "wol"), "Send a Wake-on-LAN packet"),
    ),
    "macos": (
        ("system-info", ("macos", "system-info"), "Show system information"),
        ("find-large-dirs", ("macos", "find-large-dirs"), "Find large directories"),
        ("list-disks", ("macos", "list-disks"), "List portable disks"),
        ("process", ("macos", "process"), "Analyze running processes"),
        ("apps", ("macos", "apps"), "Audit installed apps"),
        ("list-fonts", ("macos", "list-fonts"), "List installed fonts"),
        ("dock", ("macos", "dock"), "List Dock apps"),
        ("install", ("macos", "install"), "Run macOS install tasks"),
        ("open-terminal", ("macos", "open-terminal"), "Open a terminal window"),
        ("display", ("display",), "Control the system appearance"),
        ("screenshot", ("screenshot",), "Take a screenshot"),
        ("toast", ("macos", "toast"), "Show a notification"),
        ("alarm", ("alarm",), "Manage Clock alarms"),
        ("charge-watch", ("macos", "charge-watch"), "Monitor charging"),
        ("settings-proxy", ("macos", "settings-proxy"), "Configure the system proxy"),
    ),
    "windows": PROCESS_COMMANDS,
    "shared": PROCESS_COMMANDS
    + (
        ("ip", ("network", "ip"), "Show the public IP address"),
        ("speed", ("network", "speed"), "Test internet speed"),
    ),
}

PLATFORM_HELP = {
    "linux": "Linux diagnostics, desktop tools, and setup",
    "macos": "macOS diagnostics, desktop tools, and setup",
    "windows": "Process tools with Windows support",
    "shared": "Cross-platform process and network tools",
}

LOCAL_COMMANDS = {
    "info": "Show basic information about this computer",
    "screenshot": "Take a screenshot on Linux or macOS",
    "terminal": "Open a terminal on Linux or macOS",
}

LOCAL_ROUTES = {
    "linux": {"screenshot": ("screenshot-linux",), "terminal": ("linux", "terminal")},
    "darwin": {"screenshot": ("screenshot",), "terminal": ("macos", "open-terminal")},
}

HELP_ARGS = ("-h", "--help", "help")


def print_system_overview():
    print("  ww system                 Browse local tools and platform groups")


def _print_system_help():
    print("Usage: ww system <command or platform> [options]")
    print("\nLocal commands:")
    for name, description in LOCAL_COMMANDS.items():
        print(f"  {name:<16} {description}")

    print("\nPlatform groups:")
    for name, description in PLATFORM_HELP.items():
        print(f"  {name:<16} {description}")


def _print_local_info(args: list[str]):
    if args and args[0] in HELP_ARGS:
        print("Usage: ww system info")
    elif args:
        _fail(f"Unexpected argument for ww system info: {args[0]}")
    else:
        system = platform.uname()
        print(f"Host:         {system.node}")
        print(f"OS:           {system.system} {system.release}")
        print(f"Architecture: {system.machine}")


def _fail(message: str) -> NoReturn:
    print(message, file=sys.stderr)
    raise SystemExit(1)


def _resolve_local_command(command: str, args: list[str]) -> list[str]:
    if command == "info":
        _print_local_info(args)
        return []
    else:
        host = platform.system()
        path = LOCAL_ROUTES.get(host.lower(), {}).get(command)
        if path:
            return [*path, *args]
        else:
            _fail(
                f"ww system {command} is unavailable on {host}. Run ww system for supported tools."
            )


def _resolve_platform_command(name: str, args: list[str]) -> list[str]:
    commands = SYSTEM_COMMANDS[name]
    if not args or args[0] in HELP_ARGS:
        print(f"Usage: ww system {name} <command> [options]")
        print("\nCommands:")
        for command, _, description in commands:
            print(f"  {command:<16} {description}")
        return []
    else:
        command, *options = args
        for candidate, path, _ in commands:
            if candidate == command:
                return [*path, *options]
        else:
            _fail(
                f"Unknown system {name} command: {command}. Run ww system {name} for help."
            )


def resolve_system_command(args: list[str]) -> list[str]:
    """Resolve a system command to its existing CLI path, or run a local action."""
    if not args or args[0] in HELP_ARGS:
        _print_system_help()
        return []
    else:
        name, *options = args
        if name in LOCAL_COMMANDS:
            return _resolve_local_command(name, options)
        elif name in SYSTEM_COMMANDS:
            return _resolve_platform_command(name, options)
        else:
            _fail(
                f"Unknown system command or platform: {name}. Run ww system for help."
            )


def print_completions(args: list[str]):
    if not args:
        entries = {**LOCAL_COMMANDS, **PLATFORM_HELP}.items()
    else:
        entries = (
            (name, description)
            for name, _, description in SYSTEM_COMMANDS.get(args[0], ())
        )

    for name, description in entries:
        print(f"{name}:{description}")
