def print_table(processes):
    print("PID AT BT CT TAT WT")
    for p in processes:
        print(
            p["pid"],
            p["arrival"],
            p["burst"],
            p["completion"],
            p["turnaround"],
            p["waiting"]
        )

        