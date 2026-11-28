#!/usr/bin/env bash
# Fault-injection lab: baseline, delay, loss, restore.

trap 'sudo tc qdisc del dev lo root 2>/dev/null' EXIT

echo "== Baseline =="
python3 ping_check.py

echo "== 100 ms delay =="
sudo tc qdisc add dev lo root netem delay 100ms
python3 ping_check.py

echo "== 50% loss =="
sudo tc qdisc change dev lo root netem loss 50%
python3 ping_check.py

echo "== Restored =="
sudo tc qdisc del dev lo root
tc qdisc show dev lo
python3 ping_check.py
