import tkinter as tk
from tkinter import messagebox, ttk

from gantt_chart import draw_gantt_chart
from scheduler import PrioritySchedulerEngine, Process
from theme import BACKGROUND_COLOR, PANEL_COLOR, SUBTLE_TEXT_COLOR, TEXT_COLOR, setup_styles


class PrioritySimulatorApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Process Priority Management Simulator")
        self.root.geometry("960x680")
        self.root.configure(bg=BACKGROUND_COLOR)

        self.processes = []
        setup_styles(ttk.Style())
        self._build_ui()
        self._load_sample_data()

    def _build_ui(self):
        header = tk.Label(
            self.root,
            text="Process Priority Management Simulator",
            font=("Segoe UI", 18, "bold"),
            bg=BACKGROUND_COLOR,
            fg=TEXT_COLOR,
        )
        header.pack(pady=(12, 2))

        subtitle = tk.Label(
            self.root,
            text="Lower Priority Number = Higher Urgency (1 = Highest Priority)",
            font=("Segoe UI", 10),
            bg=BACKGROUND_COLOR,
            fg=SUBTLE_TEXT_COLOR,
        )
        subtitle.pack(pady=(0, 10))

        input_frame = tk.Frame(
            self.root, bg=PANEL_COLOR, padx=15, pady=12
        )
        input_frame.pack(fill="x", padx=20)

        tk.Label(
            input_frame, text="Process ID:", bg=PANEL_COLOR, fg=TEXT_COLOR
        ).grid(row=0, column=0, padx=5)
        self.pid_entry = tk.Entry(input_frame, width=8)
        self.pid_entry.grid(row=0, column=1, padx=5)

        tk.Label(
            input_frame, text="Arrival Time:", bg=PANEL_COLOR, fg=TEXT_COLOR
        ).grid(row=0, column=2, padx=5)
        self.arrival_entry = tk.Entry(input_frame, width=8)
        self.arrival_entry.grid(row=0, column=3, padx=5)

        tk.Label(
            input_frame, text="Burst Time:", bg=PANEL_COLOR, fg=TEXT_COLOR
        ).grid(row=0, column=4, padx=5)
        self.burst_entry = tk.Entry(input_frame, width=8)
        self.burst_entry.grid(row=0, column=5, padx=5)

        tk.Label(
            input_frame, text="Priority (1-10):", bg=PANEL_COLOR, fg=TEXT_COLOR
        ).grid(row=0, column=6, padx=5)
        self.priority_entry = tk.Entry(input_frame, width=8)
        self.priority_entry.grid(row=0, column=7, padx=5)

        tk.Button(
            input_frame,
            text="+ Add Task",
            bg="#a6e3a1",
            fg="#11111b",
            font=("Segoe UI", 9, "bold"),
            command=self.add_process,
        ).grid(row=0, column=8, padx=8)

        tk.Button(
            input_frame,
            text="Clear All",
            bg="#f38ba8",
            fg="#11111b",
            command=self.clear_processes,
        ).grid(row=0, column=9, padx=4)

        controls_frame = tk.Frame(self.root, bg=BACKGROUND_COLOR, pady=10)
        controls_frame.pack(fill="x", padx=20)

        self.mode_var = tk.StringVar(value="non_preemptive")
        tk.Radiobutton(
            controls_frame,
            text="Non-Preemptive Priority",
            variable=self.mode_var,
            value="non_preemptive",
            bg=BACKGROUND_COLOR,
            fg=TEXT_COLOR,
            selectcolor=PANEL_COLOR,
        ).pack(side="left", padx=10)

        tk.Radiobutton(
            controls_frame,
            text="Preemptive Priority",
            variable=self.mode_var,
            value="preemptive",
            bg=BACKGROUND_COLOR,
            fg=TEXT_COLOR,
            selectcolor=PANEL_COLOR,
        ).pack(side="left", padx=10)

        self.aging_var = tk.BooleanVar(value=True)
        tk.Checkbutton(
            controls_frame,
            text="Enable Aging (Preemptive Anti-Starvation)",
            variable=self.aging_var,
            bg=BACKGROUND_COLOR,
            fg="#f9e2af",
            selectcolor=PANEL_COLOR,
        ).pack(side="left", padx=15)

        tk.Button(
            controls_frame,
            text="▶ Run Simulation",
            bg="#89b4fa",
            fg="#11111b",
            font=("Segoe UI", 10, "bold"),
            padx=14,
            command=self.run_simulation,
        ).pack(side="right", padx=5)

        table_frame = tk.Frame(self.root, bg=BACKGROUND_COLOR)
        table_frame.pack(fill="both", expand=True, padx=20)

        columns = (
            "PID",
            "Arrival",
            "Burst",
            "Initial Priority",
            "Final Priority",
            "Completion",
            "Turnaround",
            "Waiting",
            "Response",
        )
        self.tree = ttk.Treeview(
            table_frame, columns=columns, show="headings", height=8
        )
        for column in columns:
            self.tree.heading(column, text=column)
            self.tree.column(column, width=95, anchor="center")
        self.tree.pack(fill="both", expand=True)

        tk.Label(
            self.root,
            text="CPU Execution Timeline (Gantt Chart)",
            font=("Segoe UI", 11, "bold"),
            bg=BACKGROUND_COLOR,
            fg=TEXT_COLOR,
        ).pack(pady=(10, 4))

        self.gantt_canvas = tk.Canvas(
            self.root, height=90, bg=PANEL_COLOR, highlightthickness=0
        )
        self.gantt_canvas.pack(fill="x", padx=20)

        self.metrics_label = tk.Label(
            self.root,
            text="Add tasks and click 'Run Simulation' to view CPU metrics.",
            font=("Segoe UI", 11, "bold"),
            bg=BACKGROUND_COLOR,
            fg="#a6e3a1",
        )
        self.metrics_label.pack(pady=12)

    def _load_sample_data(self):
        self.processes = [
            Process("P1", 0, 5, 3),
            Process("P2", 1, 3, 1),
            Process("P3", 2, 4, 4),
            Process("P4", 4, 2, 2),
        ]
        self._refresh_table(self.processes)

    def add_process(self):
        try:
            pid = self.pid_entry.get().strip() or f"P{len(self.processes) + 1}"
            arrival_text = self.arrival_entry.get().strip()
            arrival = int(arrival_text) if arrival_text else 0
            burst = int(self.burst_entry.get())
            priority = int(self.priority_entry.get())

            if arrival < 0 or burst <= 0 or priority < 1:
                raise ValueError

            self.processes.append(Process(pid, arrival, burst, priority))
            self._refresh_table(self.processes)

            for entry in (
                self.pid_entry,
                self.arrival_entry,
                self.burst_entry,
                self.priority_entry,
            ):
                entry.delete(0, tk.END)
        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Enter valid positive integers (Burst > 0, Priority >= 1, Arrival >= 0).",
            )

    def clear_processes(self):
        self.processes.clear()
        self._refresh_table([])
        self.gantt_canvas.delete("all")
        self.metrics_label.config(text="Process queue cleared.")

    def _refresh_table(self, process_list):
        for row in self.tree.get_children():
            self.tree.delete(row)
        for process in process_list:
            self.tree.insert(
                "",
                "end",
                values=(
                    process.pid,
                    process.arrival_time,
                    process.burst_time,
                    process.base_priority,
                    process.current_priority,
                    process.completion_time,
                    process.turnaround_time,
                    process.waiting_time,
                    process.response_time,
                ),
            )

    def run_simulation(self):
        if not self.processes:
            messagebox.showwarning(
                "Empty Queue", "Please add at least one process first."
            )
            return

        is_preemptive = self.mode_var.get() == "preemptive"
        use_aging = self.aging_var.get()
        results, gantt = PrioritySchedulerEngine.simulate(
            self.processes,
            preemptive=is_preemptive,
            enable_aging=use_aging,
        )
        self._refresh_table(results)
        draw_gantt_chart(self.root, self.gantt_canvas, gantt)

        average_waiting_time = sum(p.waiting_time for p in results) / len(results)
        average_turnaround_time = (
            sum(p.turnaround_time for p in results) / len(results)
        )
        average_response_time = sum(p.response_time for p in results) / len(results)

        self.metrics_label.config(
            text=f"Average Waiting Time: {average_waiting_time:.2f} ms   |   "
            f"Average Turnaround Time: {average_turnaround_time:.2f} ms   |   "
            f"Average Response Time: {average_response_time:.2f} ms"
        )
