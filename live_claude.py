import json
import os
import subprocess
import sys
from pathlib import Path

import repair_loop


def claude_attempts(model, spec):
    messages = [{"role": "user", "content": "Write the body for:\n\n" + spec}]
    folder = Path(__file__).resolve().parent / "live_attempts"
    folder.mkdir(exist_ok=True)
    round_no = 0
    while True:
        round_no += 1
        prompt = "\n\n".join(m["role"] + ":\n" + m["content"] for m in messages)
        env = os.environ.copy()
        for name in ("HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY", "http_proxy", "https_proxy", "all_proxy"):
            env.pop(name, None)
        result = subprocess.run(
            ["claude", "-p", "--tools", "", "--strict-mcp-config",
             "--mcp-config", '{"mcpServers":{}}', "--disable-slash-commands",
             "--no-session-persistence", "--system-prompt", repair_loop.SYSTEM,
             "--output-format", "json"],
            input=prompt, capture_output=True, text=True, env=env, timeout=300,
            cwd=folder,
        )
        if result.returncode != 0:
            raise RuntimeError("Claude request failed: " + result.stderr)
        data = json.loads(result.stdout)
        if data.get("is_error"):
            raise RuntimeError("Claude request failed: " + data.get("result", "unknown error"))
        reply = data["result"]
        (folder / f"reply{round_no}.txt").write_text(reply)
        feedback = yield reply
        messages.append({"role": "assistant", "content": reply})
        messages.append({"role": "user", "content": feedback})
        (folder / f"feedback{round_no}.txt").write_text(feedback or "Verified.")


if __name__ == "__main__":
    repair_loop.live_attempts = claude_attempts
    sys.exit(repair_loop.main())
