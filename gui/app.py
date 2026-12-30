import flet as ft

from gui.components import NAVY, PANEL, ACCENT, MUTED, section_card, metric_card
from gui.dashboard import build_dashboard
from gui.history_view import build_history_rows
from services.scan_service import ScanService
from services.history_service import HistoryService
from services.report_service import build_txt_report, build_csv_report
from utils.constants import APP_NAME, APP_VERSION, DEFAULT_TIMEOUT, DEFAULT_WORKERS
from utils.helpers import safe_filename


async def main(page: ft.Page):
    page.title = f"{APP_NAME} - Network Port Scanner"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = NAVY
    page.padding = 22
    page.window.width = 1120
    page.window.height = 820
    page.window.min_width = 850
    page.window.min_height = 650

    service = ScanService()
    file_picker = ft.FilePicker()
    page.services.append(file_picker)

    target_field = ft.TextField(label="Target IP / hostname", hint_text="127.0.0.1", value="127.0.0.1", expand=True)
    start_field = ft.TextField(label="Start port", value="1", width=130, keyboard_type=ft.KeyboardType.NUMBER)
    end_field = ft.TextField(label="End port", value="1024", width=130, keyboard_type=ft.KeyboardType.NUMBER)
    timeout_field = ft.TextField(label="Timeout (seconds)", value=str(DEFAULT_TIMEOUT), width=150)
    workers_field = ft.TextField(label="Workers", value=str(DEFAULT_WORKERS), width=120, keyboard_type=ft.KeyboardType.NUMBER)

    status_text = ft.Text("Ready. Scan only systems you own or are authorized to test.", color=MUTED, size=12)
    progress = ft.ProgressBar(value=0, color=ACCENT, bgcolor="#2A3853")
    results_column = ft.Column(spacing=4, scroll=ft.ScrollMode.AUTO, expand=True)
    history_column = ft.Column(spacing=0, scroll=ft.ScrollMode.AUTO)
    open_value = ft.Text("0", size=23, weight=ft.FontWeight.BOLD)
    closed_value = ft.Text("0", size=23, weight=ft.FontWeight.BOLD)
    filtered_value = ft.Text("0", size=23, weight=ft.FontWeight.BOLD)
    scan_button = ft.Button("Start scan", icon=ft.Icons.PLAY_ARROW, bgcolor=ACCENT, color="white")
    stop_button = ft.Button("Stop scan", icon=ft.Icons.STOP, bgcolor="#9B3D49", color="white", disabled=True)

    current_record = None
    running = False

    def notify(message: str):
        page.show_dialog(ft.SnackBar(content=ft.Text(message)))

    def refresh_history():
        history_column.controls = [
            build_history_rows(HistoryService.get_history(), delete_record, export_record)
        ]
        page.update()

    async def export_record(record, file_type="txt"):
        if file_type == "csv":
            content = build_csv_report(record)
            extension = "csv"
        else:
            content = build_txt_report(record)
            extension = "txt"
        filename = f"pyscan_{safe_filename(record.get('target', 'scan'))}_{record.get('scan_id', '')[:8]}.{extension}"
        await file_picker.save_file(
            dialog_title="Save scan report",
            file_name=filename,
            file_type=ft.FilePickerFileType.CUSTOM,
            allowed_extensions=[extension],
            src_bytes=content,
        )

    def delete_record(scan_id):
        if HistoryService.delete_record(scan_id):
            notify("Scan history record deleted.")
        else:
            notify("Record was not found.")
        refresh_history()

    def clear_history(e):
        count = HistoryService.clear_history()
        notify(f"Deleted {count} history record(s).")
        refresh_history()

    def render_results(record):
        results_column.controls.clear()
        if record.error:
            results_column.controls.append(ft.Text(f"Scan error: {record.error}", color="#FF8585"))
        if not record.open_ports:
            results_column.controls.append(ft.Text("No open ports detected.", color=MUTED))
        for item in record.open_ports:
            results_column.controls.append(
                ft.Container(
                    content=ft.Row(
                        [
                            ft.Icon(ft.Icons.CHECK_CIRCLE, color="#25B982"),
                            ft.Text(str(item["port"]), weight=ft.FontWeight.BOLD, width=75),
                            ft.Text(item.get("service", "unknown"), expand=True),
                            ft.Text("OPEN", color="#25B982", weight=ft.FontWeight.BOLD),
                        ]
                    ),
                    padding=8,
                    border=ft.Border(bottom=ft.BorderSide(1, "#2A3853")),
                )
            )

    async def start_scan(e):
        nonlocal current_record, running
        if running:
            return
        try:
            start_port = int(start_field.value)
            end_port = int(end_field.value)
            timeout = float(timeout_field.value)
            workers = int(workers_field.value)
            if not 1 <= workers <= 100:
                raise ValueError("Workers must be between 1 and 100.")
        except (TypeError, ValueError) as exc:
            notify(str(exc) or "Enter valid scan settings.")
            return

        running = True
        scan_button.disabled = True
        stop_button.disabled = False
        progress.value = 0
        results_column.controls.clear()
        status_text.value = "Scanning..."
        open_value.value = closed_value.value = filtered_value.value = "0"
        page.update()

        def update_progress(done, total):
            progress.value = done / total if total else 0
            status_text.value = f"Scanning: {done}/{total} ports checked"
            page.update()

        current_record = await service.run_scan(
            target_field.value, start_port, end_port, timeout, workers, update_progress
        )
        open_value.value = str(len(current_record.open_ports))
        closed_value.value = str(current_record.closed_count)
        filtered_value.value = str(current_record.filtered_count)
        render_results(current_record)
        status_text.value = "Scan stopped." if service.stop_event is None and progress.value < 1 else "Scan completed."
        running = False
        scan_button.disabled = False
        stop_button.disabled = True
        progress.value = 1 if not current_record.error else progress.value
        refresh_history()
        page.update()

    def stop_scan(e):
        service.stop()
        status_text.value = "Stopping scan..."
        page.update()

    async def export_current_txt(e):
        if not current_record:
            notify("Run a scan before exporting a report.")
            return
        await export_record(current_record, "txt")

    async def export_current_csv(e):
        if not current_record:
            notify("Run a scan before exporting a report.")
            return
        await export_record(current_record, "csv")

    scan_button.on_click = start_scan
    stop_button.on_click = stop_scan

    scan_panel = section_card(
        "Scan configuration",
        ft.Column(
            [
                target_field,
                ft.Row([start_field, end_field, timeout_field, workers_field], wrap=True),
                ft.Row([scan_button, stop_button], wrap=True),
                progress,
                status_text,
            ],
            spacing=12,
        ),
    )

    metrics = ft.Row(
        [
            metric_card("OPEN PORTS", "0", ft.Icons.CHECK_CIRCLE),
            metric_card("CLOSED PORTS", "0", ft.Icons.LOCK),
            metric_card("TIMEOUTS", "0", ft.Icons.HOURGLASS_EMPTY),
        ],
        spacing=10,
    )
    # Keep metric labels in sync using a compact live summary.
    summary = ft.Row(
        [
            ft.Container(ft.Column([ft.Text("OPEN", color=MUTED, size=11), open_value]), bgcolor=PANEL, padding=14, border_radius=10, expand=True),
            ft.Container(ft.Column([ft.Text("CLOSED", color=MUTED, size=11), closed_value]), bgcolor=PANEL, padding=14, border_radius=10, expand=True),
            ft.Container(ft.Column([ft.Text("TIMEOUTS", color=MUTED, size=11), filtered_value]), bgcolor=PANEL, padding=14, border_radius=10, expand=True),
        ],
        spacing=10,
    )

    results_panel = section_card(
        "Open port results",
        ft.Column(
            [
                ft.Row(
                    [
                        ft.Button("Export TXT", icon=ft.Icons.DOWNLOAD, on_click=export_current_txt),
                        ft.Button("Export CSV", icon=ft.Icons.TABLE_VIEW, on_click=export_current_csv),
                    ],
                    wrap=True,
                ),
                results_column,
            ],
            expand=True,
        ),
    )

    history_panel = section_card(
        "Scan history",
        ft.Column(
            [
                ft.Row(
                    [
                        ft.Text("Saved locally on this computer", size=11, color=MUTED, expand=True),
                        ft.Button("Clear all", icon=ft.Icons.DELETE_SWEEP, bgcolor="#713B48", color="white", on_click=clear_history),
                    ]
                ),
                history_column,
            ],
            expand=True,
        ),
    )

    page.add(
        ft.Column(
            [
                ft.Row(
                    [
                        ft.Column(
                            [
                                ft.Text(APP_NAME, size=28, weight=ft.FontWeight.BOLD),
                                ft.Text("TCP Network Port Scanner  •  Desktop Edition", color=MUTED, size=12),
                            ],
                            spacing=2,
                            expand=True,
                        ),
                        ft.Text(f"v{APP_VERSION}", color=MUTED, size=12),
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),
                scan_panel,
                summary,
                ft.Row([results_panel, history_panel], spacing=14, vertical_alignment=ft.CrossAxisAlignment.START),
                ft.Text("Authorized-use tool. A timeout is classified as filtered/unknown; it does not prove a firewall is present.", color=MUTED, size=10),
            ],
            spacing=16,
            expand=True,
        )
    )
    refresh_history()
