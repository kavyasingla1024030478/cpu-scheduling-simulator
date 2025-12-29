
def fcfs(processes):
    time = 0
    result = []

    for p in sorted(processes, key=lambda x: x["arrival"]):
        if time < p["arrival"]:
            time = p["arrival"]

        completion = time + p["burst"]
        turnaround = completion - p["arrival"]
        waiting = turnaround - p["burst"]

        result.append({
            "pid": p["pid"],
            "arrival": p["arrival"],
            "burst": p["burst"],
            "completion": completion,
            "turnaround": turnaround,
            "waiting": waiting
        })

        time = completion

    return result