import flet as ft


NAVY = "#101B33"
PANEL = "#172541"
ACCENT = "#4F8CFF"
GREEN = "#25B982"
MUTED = "#9EABC2"


def section_card(title: str, content: ft.Control):
    return ft.Container(
        content=ft.Column([ft.Text(title, size=16, weight=ft.FontWeight.BOLD), content], spacing=12),
        padding=18,
        bgcolor=PANEL,
        border_radius=14,
        expand=True,
    )


def metric_card(label: str, value: str, icon: str):
    return ft.Container(
        content=ft.Row(
            [
                ft.Icon(icon, color=ACCENT, size=25),
                ft.Column(
                    [ft.Text(label, color=MUTED, size=12), ft.Text(value, size=23, weight=ft.FontWeight.BOLD)],
                    spacing=2,
                ),
            ],
            spacing=12,
        ),
        bgcolor=PANEL,
        padding=16,
        border_radius=12,
        expand=True,
    )
