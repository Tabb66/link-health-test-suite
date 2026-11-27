import re
import subprocess
import sys

MAX_LOSS = 0       # percent
MAX_RTT = 50.0     # milliseconds


def parse_ping(output):
    """Return (loss_percent, avg_rtt_ms). avg is None if no replies."""
    loss_match = re.search(r"(\d+(?:\.\d+)?)% packet loss", output)
    if loss_match is None:
        raise ValueError("No packet loss line found")
    loss = float(loss_match.group(1))

    rtt_match = re.search(r"= [\d.]+/([\d.]+)/", output)
    avg = float(rtt_match.group(1)) if rtt_match else None
    return loss, avg


def check(loss, avg):
    """PASS only if loss and latency are within limits."""
    if avg is None or loss > MAX_LOSS or avg > MAX_RTT:
        return "FAIL"
    return "PASS"


if __name__ == "__main__":
    hosts = sys.argv[1:] or ["127.0.0.1"]
    for host in hosts:
        result = subprocess.run(["ping", "-c", "4", "-W", "1", host],
                                capture_output=True, text=True)
        loss, avg = parse_ping(result.stdout)
        print(host, "- Loss:", loss, "% Avg RTT:", avg, "ms ->", check(loss, avg))
