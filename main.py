from scheduler.fcfs import fcfs
from scheduler.sjf import sjf
from scheduler.roundrobbin import round_robin
from utils import print_table

processes = [
    {"pid": 1, "arrival": 0, "burst": 5},
    {"pid": 2, "arrival": 1, "burst": 3},
    {"pid": 3, "arrival": 2, "burst": 8}
]

print("FCFS Scheduling")
print_table(fcfs(processes))

print("\nSJF Scheduling")
print_table(sjf(processes))

print("\nRound Robin Scheduling (Quantum = 2)")
print_table(round_robin(processes, 2))