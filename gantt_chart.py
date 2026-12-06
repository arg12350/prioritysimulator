from theme import IDLE_COLOR, PROCESS_COLORS, TEXT_COLOR


def draw_gantt_chart(root, canvas, gantt):
    canvas.delete("all")
    root.update_idletasks()
    canvas_width = canvas.winfo_width() - 40
    total_time = gantt[-1][2]
    if total_time == 0:
        return

    x_cursor = 20
    color_map = {}

    for pid, start, end in gantt:
        duration = end - start
        block_width = (duration / total_time) * canvas_width

        if pid == "IDLE":
            color = IDLE_COLOR
        else:
            if pid not in color_map:
                color_map[pid] = PROCESS_COLORS[len(color_map) % len(PROCESS_COLORS)]
            color = color_map[pid]

        canvas.create_rectangle(
            x_cursor,
            20,
            x_cursor + block_width,
            55,
            fill=color,
            outline="#11111b",
            width=2,
        )
        canvas.create_text(
            x_cursor + block_width / 2,
            37,
            text=pid,
            fill="#11111b",
            font=("Segoe UI", 9, "bold"),
        )
        canvas.create_text(
            x_cursor,
            68,
            text=str(start),
            fill=TEXT_COLOR,
            font=("Segoe UI", 8),
        )
        x_cursor += block_width

    canvas.create_text(
        x_cursor,
        68,
        text=str(total_time),
        fill=TEXT_COLOR,
        font=("Segoe UI", 8),
    )
