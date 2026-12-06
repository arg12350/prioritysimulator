# Priority Scheduling Simulator

Run the application from this folder with:

```powershell
python main.py
```

`priority.py` remains available as a backward-compatible launcher.

## Code layout

- `main.py` starts the Tkinter window and event loop.
- `app.py` builds the interface, accepts process input, and connects actions to the scheduler and chart.
- `scheduler.py` defines process data and contains the scheduling simulation, separate from Tkinter.
- `gantt_chart.py` draws the CPU timeline from the scheduler's time slices.
- `theme.py` keeps UI colors and ttk table styling in one place.

## Scheduling behavior

- A lower priority number means higher urgency; ties are resolved by arrival time and then process ID in preemptive mode.
- Preemptive mode selects a ready process for each time unit. It records idle time before processes arrive and coalesces adjacent timeline slices for the same process.
- Aging is optional in preemptive mode. Every three waiting time units by default, a waiting process's priority number improves by one, down to priority 1.
- Non-preemptive mode runs each process to completion, ordered by initial priority and then process ID. To preserve the original simulator's behavior, it starts at time zero and does not wait for arrival times in this mode.
- The scheduler works on copies of the input processes, so running a simulation does not alter the original process queue.
