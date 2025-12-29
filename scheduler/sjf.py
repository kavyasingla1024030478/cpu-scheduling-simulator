def sjf(processes):
    time = 0
    completed = []
    processes = processes.copy()

    while processes:
        available = [p for p in processes if p["arrival"] <= time]

        if not available:
            time += 1
            continue

        shortest = min(available, key=lambda x: x["burst"])
        time += shortest["burst"]

        completed.append({
            "pid": shortest["pid"],
            "arrival": shortest["arrival"],
            "burst": shortest["burst"],
            "completion": time,
            "turnaround": time - shortest["arrival"],
            "waiting": time - shortest["arrival"] - shortest["burst"]
        })

        processes.remove(shortest)

    return completed