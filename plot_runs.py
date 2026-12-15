import csv
import os
import matplotlib.pyplot as plt
import numpy as np

experiments = {
    "E0_Default": ["E0_run2.csv"],
    "E1_50_100": ["E1_run1.csv", "E1_run2.csv"],
    "E2_Wrong_Initial_Pose": ["E2_run1.csv", "E2_run2.csv"],
}

os.makedirs("results", exist_ok=True)

with open("results/metrics.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow([
        "Experiment", "Run", "Samples",
        "Mean_Error_m", "Max_Error_m",
        "Final_Error_m", "Convergence_Percent"
    ])

    for experiment, files in experiments.items():
        plt.figure(figsize=(9, 5))

        for filename in files:
            with open(filename) as csvfile:
                rows = list(csv.DictReader(csvfile))

            times = [float(r["time"]) for r in rows]
            errors = [float(r["pos_err"]) for r in rows]

            writer.writerow([
                experiment,
                filename,
                len(errors),
                round(float(np.mean(errors)), 4),
                round(float(np.max(errors)), 4),
                round(errors[-1], 4),
                round(100 * sum(e < 0.2 for e in errors) / len(errors), 2)
            ])

            plt.plot(times, errors, marker=".", markersize=4,
                     label=filename)

        plt.axhline(0.2, linestyle="--", label="0.2 m threshold")
        plt.xlabel("Time (seconds)")
        plt.ylabel("Position Error (m)")
        plt.title(experiment.replace("_", " "))
        plt.legend()
        plt.grid(True)
        plt.tight_layout()
        plt.savefig(f"results/{experiment}.png", dpi=180)
        plt.close()

print("Plots and metrics generated in results/")
