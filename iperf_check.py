import json
import subprocess
import sys
import time


def parse_result(raw_json):
    """Take iperf3 JSON text, return (loss_percent, jitter_ms)."""
    data = json.loads(raw_json)
    if "error" in data:
        raise ValueError(data["error"])
    summary = data["end"]["sum"]
    return summary["lost_percent"], summary["jitter_ms"]


if __name__ == "__main__":
    rate = sys.argv[1] if len(sys.argv) > 1 else "50M"
    cmd = ["iperf3", "-c", "127.0.0.1", "-u", "-b", rate, "-t", "3", "-J"]

    losses = []
    jitters = []
    for run in range(1, 6):
        result = subprocess.run(cmd, capture_output=True, text=True)
        try:
            loss, jitter = parse_result(result.stdout)
        except ValueError as err:
            print("Run", run, "ERROR:", err)
            continue
        losses.append(loss)
        jitters.append(jitter)
        print("Run", run, "- Loss (%):", loss, "Jitter (ms):", jitter)
        time.sleep(1)

    print("Max loss (%):", max(losses))
    print("Avg jitter (ms):", round(sum(jitters) / len(jitters), 4))
