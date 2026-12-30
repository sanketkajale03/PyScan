import flet as ft


def build_dashboard(open_count: int, closed_count: int, filtered_count: int, progress: float):
    return ft.Column(
        [
            ft.Text("Scan overview", size=18, weight=ft.FontWeight.BOLD),
            ft.Row(
                [
                    ft.Container(ft.Column([ft.Text("OPEN", size=11), ft.Text(str(open_count), size=24, weight=ft.FontWeight.BOLD)]), bgcolor="#173D39", padding=14, border_radius=10, expand=True),
                    ft.Container(ft.Column([ft.Text("CLOSED", size=11), ft.Text(str(closed_count), size=24, weight=ft.FontWeight.BOLD)]), bgcolor="#26334D", padding=14, border_radius=10, expand=True),
                    ft.Container(ft.Column([ft.Text("TIMEOUT", size=11), ft.Text(str(filtered_count), size=24, weight=ft.FontWeight.BOLD)]), bgcolor="#493923", padding=14, border_radius=10, expand=True),
                ],
                spacing=10,
            ),
            ft.ProgressBar(value=progress, color="#4F8CFF", bgcolor="#2A3853"),
        ],
        spacing=12,
    )
