"""Check the execution graph and print the next assignable packets."""
import json
from graphlib import TopologicalSorter
from pathlib import Path


def main():
    plan = json.loads(Path(__file__).with_name("lab-plan.json").read_text())
    packets = {p["id"]: p for p in plan["packages"]}
    if len(packets) != len(plan["packages"]):
        raise ValueError("Duplicate packet ID")
    if {p["stage"] for p in packets.values()} != {f"R{i:02}" for i in range(12)}:
        raise ValueError("Expected fixed stages R00 through R11")
    graph = {}
    for key, packet in packets.items():
        parents = packet["dependencies"]
        if set(parents) - packets.keys():
            raise ValueError(f"{key}: unknown prerequisite")
        if packet["owner"] == packet["reviewer"]:
            raise ValueError(f"{key}: author reviews own work")
        for field in ("question", "inputs", "artifact", "acceptance", "owner", "reviewer"):
            if not packet[field].strip():
                raise ValueError(f"{key}: missing {field}")
        if packet["status"] == "blocked" and not packet["blocker"]:
            raise ValueError(f"{key}: missing blocker")
        graph[key] = parents

    for key in TopologicalSorter(graph).static_order():
        packet = packets[key]
        if packet["status"] in ("ready", "in progress"):
            if any(packets[parent]["status"] != "accepted" for parent in graph[key]):
                raise ValueError(f"{key}: prerequisite awaiting acceptance")
            print(f"{key} ({packet['owner']}): {packet['acceptance']}")


if __name__ == "__main__":
    main()
