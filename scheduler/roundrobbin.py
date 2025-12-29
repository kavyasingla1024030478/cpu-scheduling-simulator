from collections import deque

def round_robin(processes, quantum):
    time = 0
    queue = deque()
    processes = sorted(processes, key=lambda x: x["arrival"])

    remaining = {p["pid"]: p["burst"] for p in processes}
    arrived = 0
    completed = {}

    while arrived < len(processes) or queue:
        while arrived < len(processes) and processes[arrived]["arrival"] <= time:
            queue.append(processes[arrived])
            arrived += 1

        if not queue:
            time += 1
            continue

        current = queue.popleft()
        pid = current["pid"]

        exec_time = min(quantum, remaining[pid])
        time += exec_time
        remaining[pid] -= exec_time

        while arrived < len(processes) and processes[arrived]["arrival"] <= time:
            queue.append(processes[arrived])
            arrived += 1

        if remaining[pid] > 0:
            queue.append(current)
        else:
            completed[pid] = time

    result = []
    for p in processes:
        ct = completed[p["pid"]]
        tat = ct - p["arrival"]
        wt = tat - p["burst"]

        result.append({
            "pid": p["pid"],
            "arrival": p["arrival"],
            "burst": p["burst"],
            "completion": ct,
            "turnaround": tat,
            "waiting": wt
        })

    return result