"""Color palette and ttk styling for the simulator interface."""

BACKGROUND_COLOR = "#1e1e2e"
PANEL_COLOR = "#313244"
TEXT_COLOR = "#cdd6f4"
SUBTLE_TEXT_COLOR = "#a6adc8"
PROCESS_COLORS = [
    "#89b4fa",
    "#a6e3a1",
    "#f9e2af",
    "#f38ba8",
    "#cba6f7",
    "#94e2d5",
    "#fab387",
]
IDLE_COLOR = "#585b70"


def setup_styles(style):
    """Configure the themed ttk widgets used by the process table."""
    style.theme_use("clam")
    style.configure(
        "Treeview",
        background=PANEL_COLOR,
        foreground=TEXT_COLOR,
        fieldbackground=PANEL_COLOR,
        rowheight=26,
    )
    style.configure(
        "Treeview.Heading",
        background="#45475a",
        foreground="#ffffff",
        font=("Segoe UI", 10, "bold"),
    )
