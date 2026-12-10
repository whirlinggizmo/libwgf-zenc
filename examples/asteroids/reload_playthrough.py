#!/usr/bin/env python3
"""Runs libwgf's Asteroids playthrough (its autopilot) while the game is edited three times,
through hot reload:
  - a rock callback held by libwgf (version 2, while the ship shoots);
  - a field added at the front of the game's state (version 3, while the ship flies into the
    field: every field moves);
  - the explosion (version 4, on the game-over screen).
Every one of the playthrough's expectations must hold, as without the edits.

    python3 reload_playthrough.py [HOST]   (HOST: a headless asteroids-dev, by default
                                           build-headless/asteroids-dev: CMakeLists.txt)

The run is headless, where frames aren't paced by the autopilot. So the game is held by the
host at each of those frames (RELOAD_HOLD) until the next version loads. The edits are made to
a copy of src/ while the game is held. Each edit is one file, so each save is one reload.

Python, as all of libwgf-zenc's tooling is (docs/CONVENTIONS.md, at the repo's root, says why).
Windows, macOS, and Linux (the host's .exe on Windows).
"""
import os, shutil, subprocess, sys, tempfile, time

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "autopilot", "playthrough.autopilot")
EXE = ".exe" if os.name == "nt" else ""
HOST = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(HERE, "build-headless", "asteroids-dev" + EXE)

# (the frame to hold at, the edit: file, old, new)
EDITS = [
    (200, ("src/game/rock.zc", "let corners: int = 9 + wgf_rng_next_int(WGF_RNG_GLOBAL, 0, 3);",
           "let corners: int = 8 + wgf_rng_next_int(WGF_RNG_GLOBAL, 0, 3);")),
    (800, ("src/game/state.zc", "struct GameState {\n", "struct GameState {\n    edits: int;\n")),
    (2405, ("src/game/rock.zc", "let count = 14;", "let count = 16;")),
]


def read(path):
    with open(path, encoding="utf-8", errors="replace") as f:  # (\r\n read as \n)
        return f.read()


def main():
    if not os.path.exists(HOST):
        sys.exit(f"{HOST} doesn't exist: build the headless host first (CMakeLists.txt says how)")
    work = tempfile.mkdtemp(prefix="asteroids_reload_")
    shutil.copytree(os.path.join(HERE, "src"), os.path.join(work, "src"))
    os.makedirs(os.path.join(work, "build"))
    log_path = os.path.join(work, "run.log")
    log = open(log_path, "w", encoding="utf-8")
    env = dict(os.environ, LIBWGF_AUTOPILOT=SCRIPT, RELOAD_HOLD=",".join(str(f) for f, _ in EDITS),
               ASTEROIDS_GAME="src/game/game.zc")  # the copy's
    host = subprocess.Popen([HOST], cwd=work, env=env, stdout=log, stderr=subprocess.STDOUT)

    def wait_for(text, seconds):
        end = time.time() + seconds
        while time.time() < end:
            if text in read(log_path):
                return True
            if host.poll() is not None:
                return text in read(log_path)
            time.sleep(0.02)
        return False

    ok = wait_for("version 1 of src/game/game.zc loaded", 30)
    for n, (frame, (path, old, new)) in enumerate(EDITS):
        version = n + 2
        ok = ok and wait_for(f"host: holding at frame {frame} for version {version}", 60)
        time.sleep(0.05)  # (a modification time apart from the version before's)
        p = os.path.join(work, path)
        s = read(p)
        if old not in s:
            sys.exit(f"{path}: '{old}' isn't there")
        with open(p, "w", encoding="utf-8", newline="") as f:
            f.write(s.replace(old, new, 1))
        ok = ok and wait_for(f"version {version} of src/game/game.zc loaded", 30)
        print(f"frame {frame}: version {version} {'loaded' if ok else 'NOT loaded'}")
    try:
        host.wait(timeout=60)
    except subprocess.TimeoutExpired:
        host.kill()
    log.close()
    text = read(log_path)
    for l in text.splitlines():
        if "wgf_autopilot: FAIL" in l or "wgf_autopilot: PASS" in l or l.startswith(("reload:", "host:")):
            print("  " + (l.split("] ")[-1] if "] " in l else l))
    passed = (ok and host.returncode == 0 and "wgf_autopilot: PASS" in text
              and "wgf_autopilot: FAIL" not in text)
    print("PASS" if passed else f"FAIL (the log: {log_path})")
    if passed:
        shutil.rmtree(work, ignore_errors=True)
    sys.exit(0 if passed else 1)


if __name__ == "__main__":
    main()
