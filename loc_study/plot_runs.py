import csv
import statistics
import sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

THRESH = 0.2


def load(path):
    with open(path) as f:
        rows = list(csv.DictReader(f))

    if not rows:
        raise ValueError(f'{path} contains no data')

    return (
        [float(r['t']) for r in rows],
        [float(r['pos_err']) for r in rows]
    )


if len(sys.argv) < 3:
    print("Usage: python3 plot_runs.py output.png run1.csv run2.csv")
    sys.exit(1)

out = sys.argv[1]

for path in sys.argv[2:]:
    t, err = load(path)
    plt.plot(t, err, label=path)

    print(
        f'{path}: mean={statistics.mean(err):.2f} m '
        f'max={max(err):.2f} m '
        f'final={err[-1]:.2f} m '
        f'converged={err[-1] < THRESH}'
    )

plt.axhline(THRESH, linestyle='--', color='grey',
            label='Convergence threshold (0.2 m)')
plt.xlabel('Time (s)')
plt.ylabel('Position error (m)')
plt.title('AMCL Localization Position Error')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig(out, dpi=150)
print(f'Plot saved to {out}')
