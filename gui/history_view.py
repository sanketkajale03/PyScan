import flet as ft
from utils.helpers import format_timestamp


def build_history_rows(records, on_delete, on_export):
    if not records:
        return ft.Text("No scan history yet.", color="#9EABC2")
    rows = []
    for record in records:
        scan_id = record.get("scan_id", "")
        rows.append(
            ft.Container(
                content=ft.Row(
                    [
                        ft.Column(
                            [
                                ft.Text(record.get("target", "Unknown target"), weight=ft.FontWeight.BOLD),
                                ft.Text(format_timestamp(record.get("started_at", "")), size=11, color="#9EABC2"),
                                ft.Text(f"{len(record.get('open_ports', []))} open ports", size=11, color="#9EABC2"),
                            ],
                            spacing=3,
                            expand=True,
                        ),
                        ft.IconButton(icon=ft.Icons.DOWNLOAD, tooltip="Export TXT", on_click=lambda e, r=record: on_export(r, "txt")),
                        ft.IconButton(icon=ft.Icons.DELETE_OUTLINE, tooltip="Delete record", on_click=lambda e, sid=scan_id: on_delete(sid)),
                    ],
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                padding=10,
                border=ft.Border(bottom=ft.BorderSide(1, "#2A3853")),
            )
        )
    return ft.Column(rows, spacing=0, scroll=ft.ScrollMode.AUTO)
