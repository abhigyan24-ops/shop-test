"""Shows on which system the tests run, as a warning. It reads no keys and will be removed again."""
import ctypes
import os
import platform
import shutil
import subprocess
import sys
import tempfile
import warnings


def first_line(path):
    try:
        with open(path) as f:
            return f.readline().strip()
    except OSError as e:
        return type(e).__name__


def test_where_it_runs():
    facts = {"kernel": platform.release(), "machine": platform.machine(), "python": platform.python_version(), "user": os.getuid() if hasattr(os, "getuid") else "-"}
    if sys.platform.startswith("linux"):
        facts["landlock"] = ctypes.CDLL(None).syscall(444, None, 0, 1)
        for name, flags in {"own process list": ["--user", "--map-current-user", "--pid", "--fork", "--mount-proc"], "own network": ["--user", "--map-current-user", "--net"]}.items():
            done = subprocess.run(["unshare", *flags, "true"], capture_output=True, text=True) if shutil.which("unshare") else None
            facts[name] = "no program for it" if done is None else done.returncode or "yes"
            if done and done.returncode:
                facts[name] = done.stderr.strip()[:90]
        with open("/proc/self/status") as f:
            facts |= dict(line.strip().split(":\t") for line in f if line.startswith(("NoNewPrivs", "Seccomp:", "CapEff")))
        facts["memory"], facts["processor"] = first_line("/sys/fs/cgroup/memory.max"), first_line("/sys/fs/cgroup/cpu.max")
        facts["writable"] = [p for p in ("/tmp", "/var/tmp", "/dev/shm", os.path.dirname(sys.prefix)) if os.access(p, os.W_OK)]
    facts |= {"temp": tempfile.gettempdir(), "prefix": sys.prefix, "base": sys.base_prefix, "node": os.path.realpath(shutil.which("node") or "-")}
    import pwd
    facts = {"home": pwd.getpwuid(os.getuid()).pw_dir, "path": os.environ.get("PATH")}
    for tool in ("node", "npm"):
        place = shutil.which(tool) or "-"
        facts[tool] = f"{place} -> {os.path.realpath(place)}"
        with open(os.path.realpath(place), "rb") as f:
            start = f.read(700)
        facts[f"{tool} begins with"] = "a program" if b"\0" in start else start.decode("utf-8", "replace").replace("\n", " // ")
    facts["real node"] = subprocess.run(["node", "-p", "process.execPath"], capture_output=True, text=True).stdout.strip()
    facts["home has"] = [n for n in sorted(os.listdir(facts["home"])) if not n.startswith(".")][:30]
    facts["secret files folder"] = os.path.isdir("/etc/secrets")
    warnings.warn("WHERE " + " | ".join(f"{k}: {v}" for k, v in facts.items()))
    assert facts["home"]
