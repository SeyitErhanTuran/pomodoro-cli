import os
import sys
import typer
from rich.live import Live
from rich.panel import Panel
from rich.text import Text

from app.timer import PomodoroTimer
from app.ui import (
    console,
    render_header,
    build_session_info_panel,
    progress_bar,
)

app = typer.Typer(help="Modern Pomodoro CLI application.")


@app.callback()
def main() -> None:
    pass


@app.command()
def start() -> None:
    # ---- SHOW BANNER FIRST ----
    render_header()

    # ---- USER INPUT ----
    focus_minutes = typer.prompt("Focus time (minutes)", default=25, type=int)
    break_minutes = typer.prompt("Break time (minutes)", default=5, type=int)
    sessions = typer.prompt("Number of sessions", default=4, type=int)

    # ---- HARD CLEAR ----
    os.system("clear")

    # ---- DISABLE STDIN DURING LIVE UI ----
    original_stdin = sys.stdin
    sys.stdin = open(os.devnull)

    try:
        # ---- RENDER HEADER AGAIN FOR MAIN UI ----
        render_header()

        with Live(
            build_session_info_panel(
                focus_minutes,
                break_minutes,
                current_session=1,
                total_sessions=sessions,
            ),
            console=console,
            refresh_per_second=10,
            screen=True,
        ) as live:

            for session in range(1, sessions + 1):
                live.update(
                    build_session_info_panel(
                        focus_minutes,
                        break_minutes,
                        current_session=session,
                        total_sessions=sessions,
                    )
                )

                # ---- FOCUS ----
                with progress_bar(
                    label="FOCUS",
                    color="red",
                    total_seconds=focus_minutes * 60,
                ) as (progress, task_id):
                    PomodoroTimer(
                        focus_minutes * 60,
                        lambda: progress.update(task_id, advance=1),
                    ).start()

                # ---- BREAK ----
                if session < sessions:
                    with progress_bar(
                        label="BREAK",
                        color="green",
                        total_seconds=break_minutes * 60,
                    ) as (progress, task_id):
                        PomodoroTimer(
                            break_minutes * 60,
                            lambda: progress.update(task_id, advance=1),
                        ).start()

        console.print(
            Panel(
                Text("All sessions completed.", style="bold green"),
                border_style="green",
            )
        )

    except KeyboardInterrupt:
        console.print(
            Panel(
                Text("Session interrupted.", style="bold yellow"),
                border_style="yellow",
            )
        )
        raise typer.Exit()

    finally:
        sys.stdin = original_stdin
