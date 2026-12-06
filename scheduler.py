class Process:
    """A process and the timing metrics collected while it is scheduled."""

    def __init__(self, pid, arrival_time, burst_time, priority):
        self.pid = pid
        self.arrival_time = int(arrival_time)
        self.burst_time = int(burst_time)
        self.remaining_time = int(burst_time)
        self.base_priority = int(priority)
        self.current_priority = int(priority)
        self.start_time = -1
        self.completion_time = 0
        self.waiting_time = 0
        self.turnaround_time = 0
        self.response_time = 0


class PrioritySchedulerEngine:

    @staticmethod
    def simulate(process_list, preemptive=False, enable_aging=False, aging_interval=3):
        processes = [
            Process(p.pid, p.arrival_time, p.burst_time, p.base_priority)
            for p in process_list
        ]
        gantt_chart = []

        if not preemptive:
            ordered = sorted(processes, key=lambda p: (p.base_priority, p.pid))
            current_time = 0

            for process in ordered:
                process.start_time = current_time
                process.waiting_time = current_time
                process.response_time = current_time
                current_time += process.burst_time
                process.completion_time = current_time
                process.turnaround_time = process.completion_time
                process.remaining_time = 0
                gantt_chart.append(
                    (process.pid, process.start_time, process.completion_time)
                )

            return ordered, gantt_chart

        process_count = len(processes)
        completed = 0
        current_time = 0
        wait_counters = {process.pid: 0 for process in processes}

        while completed < process_count:
            ready_queue = [
                process for process in processes
                if process.arrival_time <= current_time and process.remaining_time > 0
            ]

            if not ready_queue:
                if gantt_chart and gantt_chart[-1][0] == "IDLE":
                    gantt_chart[-1] = ("IDLE", gantt_chart[-1][1], current_time + 1)
                else:
                    gantt_chart.append(("IDLE", current_time, current_time + 1))
                current_time += 1
                continue

            ready_queue.sort(
                key=lambda process: (
                    process.current_priority,
                    process.arrival_time,
                    process.pid,
                )
            )
            selected = ready_queue[0]

            if selected.start_time == -1:
                selected.start_time = current_time

            if gantt_chart and gantt_chart[-1][0] == selected.pid:
                gantt_chart[-1] = (
                    selected.pid,
                    gantt_chart[-1][1],
                    current_time + 1,
                )
            else:
                gantt_chart.append((selected.pid, current_time, current_time + 1))

            selected.remaining_time -= 1
            current_time += 1
            wait_counters[selected.pid] = 0

            if enable_aging:
                for process in ready_queue:
                    if process.pid != selected.pid and process.remaining_time > 0:
                        wait_counters[process.pid] += 1
                        if (
                            wait_counters[process.pid] >= aging_interval
                            and process.current_priority > 1
                        ):
                            process.current_priority -= 1
                            wait_counters[process.pid] = 0

            if selected.remaining_time == 0:
                completed += 1
                selected.completion_time = current_time
                selected.turnaround_time = (
                    selected.completion_time - selected.arrival_time
                )
                selected.waiting_time = (
                    selected.turnaround_time - selected.burst_time
                )
                selected.response_time = selected.start_time - selected.arrival_time

        return processes, gantt_chart
