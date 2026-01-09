from contextlib import contextmanager

from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich.progress import (
    Progress,
    BarColumn,
    TimeRemainingColumn,
)

console = Console()


def render_header() -> None:
    title = Text("Pomodoro CLI", style="bold red")
    console.print(
        Panel.fit(
            Text.assemble(title),
            border_style="red",
        )
    )


def build_session_info_panel(
    focus_minutes: int,
    break_minutes: int,
    current_session: int,
    total_sessions: int,
) -> Panel:
    text = Text()
    text.append("Focus Time   : ", style="bold cyan")
    text.append(f"{focus_minutes} minutes\n")

    text.append("Break Time   : ", style="bold cyan")
    text.append(f"{break_minutes} minutes\n")

    text.append("Session      : ", style="bold cyan")
    text.append(f"{current_session} / {total_sessions}")

    return Panel(
        text,
        title="Session Info",
        border_style="cyan",
    )


@contextmanager
def progress_bar(label: str, color: str, total_seconds: int):
    with Progress(
        f"[bold {color}]{label}",
        BarColumn(),
        TimeRemainingColumn(),
        console=console,
        transient=True,
    ) as progress:
        task_id = progress.add_task(label, total=total_seconds)
        yield progress, task_id
