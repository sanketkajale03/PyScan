# import asyncio
# import flet as ft

# from scanner import PortScanner

# # =====================================================
# # COLORS
# # =====================================================

# BG = "#0B1120"
# SIDEBAR = "#111B2E"
# CARD = "#172338"
# BORDER = "#263750"

# GREEN = "#10B981"
# GREEN_LIGHT = "#34D399"

# WHITE = "#F8FAFC"
# MUTED = "#94A3B8"

# RED = "#EF4444"
# YELLOW = "#F59E0B"


# # =====================================================
# # MAIN APPLICATION
# # =====================================================


# async def main(page: ft.Page):

#     scanner = PortScanner(max_workers=50)

#     scanning = False
#     open_count = 0
#     filtered_count = 0

#     # ---------------------------------------------
#     # PAGE SETTINGS
#     # ---------------------------------------------

#     page.title = "PyScan | Network Port Scanner"
#     page.bgcolor = BG
#     page.padding = 0
#     page.spacing = 0
#     page.theme_mode = ft.ThemeMode.DARK

#     page.window.width = 1250
#     page.window.height = 800
#     page.window.min_width = 950
#     page.window.min_height = 650

#     # ---------------------------------------------
#     # COMMON STYLES
#     # ---------------------------------------------

#     def input_border():

#         return {
#             ft.ControlState.DEFAULT: ft.OutlineInputBorder(
#                 border_radius=10,
#                 side=ft.BorderSide(width=1, color=BORDER),
#             ),
#             ft.ControlState.FOCUSED: ft.OutlineInputBorder(
#                 border_radius=10,
#                 side=ft.BorderSide(width=1, color=GREEN),
#             ),
#         }

#     def show_message(message):

#         page.show_dialog(
#             ft.SnackBar(
#                 content=ft.Text(message),
#                 bgcolor=CARD,
#                 duration=3000,
#             )
#         )

#     # ---------------------------------------------
#     # INPUT FIELDS
#     # ---------------------------------------------

#     target_field = ft.TextField(
#         label="Target IP / Hostname",
#         hint_text="Example: 127.0.0.1",
#         value="127.0.0.1",
#         expand=True,
#         border=input_border(),
#     )

#     start_port_field = ft.TextField(
#         label="Start Port",
#         value="1",
#         width=130,
#         keyboard_type=ft.KeyboardType.NUMBER,
#         border=input_border(),
#     )

#     end_port_field = ft.TextField(
#         label="End Port",
#         value="1000",
#         width=130,
#         keyboard_type=ft.KeyboardType.NUMBER,
#         border=input_border(),
#     )

#     timeout_field = ft.TextField(
#         label="Timeout (seconds)",
#         value="1",
#         width=160,
#         border=input_border(),
#     )

#     # ---------------------------------------------
#     # STATISTICS
#     # ---------------------------------------------

#     total_value = ft.Text(
#         "0",
#         size=26,
#         weight=ft.FontWeight.BOLD,
#         color=WHITE,
#     )

#     scanned_value = ft.Text(
#         "0",
#         size=26,
#         weight=ft.FontWeight.BOLD,
#         color=GREEN_LIGHT,
#     )

#     open_value = ft.Text(
#         "0",
#         size=26,
#         weight=ft.FontWeight.BOLD,
#         color=GREEN,
#     )

#     filtered_value = ft.Text(
#         "0",
#         size=26,
#         weight=ft.FontWeight.BOLD,
#         color=YELLOW,
#     )

#     def create_stat_card(title, value, icon, icon_color):

#         return ft.Container(
#             expand=True,
#             bgcolor=CARD,
#             padding=18,
#             border_radius=12,
#             border=ft.Border.all(1, BORDER),
#             content=ft.Column(
#                 controls=[
#                     ft.Row(
#                         controls=[
#                             ft.Text(
#                                 title,
#                                 color=MUTED,
#                                 size=12,
#                             ),
#                             ft.Icon(
#                                 icon,
#                                 color=icon_color,
#                                 size=20,
#                             ),
#                         ],
#                         alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
#                     ),
#                     value,
#                 ],
#                 spacing=12,
#             ),
#         )

#     # ---------------------------------------------
#     # PROGRESS
#     # ---------------------------------------------

#     progress_bar = ft.ProgressBar(
#         value=0,
#         color=GREEN,
#         bgcolor=BORDER,
#         bar_height=8,
#     )

#     progress_text = ft.Text(
#         "Ready to scan",
#         color=MUTED,
#         size=12,
#     )

#     # ---------------------------------------------
#     # RESULT AND HISTORY CONTAINERS
#     # ---------------------------------------------

#     result_list = ft.Column(
#         spacing=8,
#         expand=True,
#         scroll=ft.ScrollMode.AUTO,
#     )

#     history_list = ft.Column(
#         spacing=10,
#         expand=True,
#         scroll=ft.ScrollMode.AUTO,
#     )

#     # ---------------------------------------------
#     # BUTTONS
#     # ---------------------------------------------

#     start_button = ft.Button(
#         content="Start Scan",
#         icon=ft.Icons.PLAY_ARROW,
#         bgcolor=GREEN,
#         color=WHITE,
#         height=45,
#     )

#     stop_button = ft.Button(
#         content="Stop Scan",
#         icon=ft.Icons.STOP,
#         bgcolor="#40212A",
#         color=RED,
#         height=45,
#         disabled=True,
#     )

#     # =================================================
#     # RESULT DISPLAY
#     # =================================================

#     def create_result_row(item):

#         return ft.Container(
#             bgcolor="#101C2E",
#             padding=12,
#             border_radius=8,
#             content=ft.Row(
#                 controls=[
#                     ft.Icon(
#                         ft.Icons.CIRCLE,
#                         color=GREEN,
#                         size=9,
#                     ),
#                     ft.Text(
#                         str(item["port"]),
#                         color=WHITE,
#                         width=100,
#                         weight=ft.FontWeight.BOLD,
#                     ),
#                     ft.Text(
#                         item["service"],
#                         color=MUTED,
#                         expand=True,
#                     ),
#                     ft.Text(
#                         "OPEN",
#                         color=GREEN_LIGHT,
#                         weight=ft.FontWeight.BOLD,
#                         size=12,
#                     ),
#                 ],
#             ),
#         )

#     def display_record(record):

#         result_list.controls.clear()

#         open_ports = record.get("open_ports", [])

#         if open_ports:

#             for item in open_ports:
#                 result_list.controls.append(create_result_row(item))

#         else:

#             result_list.controls.append(
#                 ft.Text(
#                     "No open ports found.",
#                     color=MUTED,
#                     size=13,
#                 )
#             )

#         total_value.value = str(record.get("total_ports", 0))

#         scanned_value.value = str(record.get("scanned_ports", 0))

#         open_value.value = str(len(open_ports))

#         filtered_value.value = str(record.get("filtered_count", 0))

#         total = max(record.get("total_ports", 1), 1)

#         progress_bar.value = record.get("scanned_ports", 0) / total

#         progress_text.value = (
#             "Scan completed" if record.get("completed") else "Scan stopped"
#         )

#         page.update()

#     # =================================================
#     # HISTORY
#     # =================================================

#     def restore_record(record):

#         target_field.value = record.get("target", "")

#         start_port_field.value = str(record.get("start_port", 1))

#         end_port_field.value = str(record.get("end_port", 1000))

#         display_record(record)

#         show_message("Previous scan loaded.")

#     def load_history():

#         history_list.controls.clear()

#         if not scanner.history:

#             history_list.controls.append(
#                 ft.Text(
#                     "No scan history available.",
#                     color=MUTED,
#                     size=12,
#                 )
#             )

#         for record in scanner.history:

#             target = record.get("target", "Unknown")
#             date = record.get("date", "Unknown date")
#             count = len(record.get("open_ports", []))

#             history_item = ft.Container(
#                 bgcolor=CARD,
#                 padding=12,
#                 border_radius=10,
#                 border=ft.Border.all(1, BORDER),
#                 content=ft.Column(
#                     controls=[
#                         ft.Text(
#                             target,
#                             color=WHITE,
#                             weight=ft.FontWeight.BOLD,
#                             size=13,
#                         ),
#                         ft.Text(
#                             date,
#                             color=MUTED,
#                             size=10,
#                         ),
#                         ft.Text(
#                             f"Open ports: {count}",
#                             color=GREEN_LIGHT,
#                             size=11,
#                         ),
#                     ],
#                     spacing=5,
#                 ),
#                 on_click=lambda e, selected=record: restore_record(selected),
#             )

#             history_list.controls.append(history_item)

#         page.update()

#     # =================================================
#     # START SCAN
#     # =================================================

#     async def start_scan(e):

#         nonlocal scanning
#         nonlocal open_count
#         nonlocal filtered_count

#         if scanning:
#             return

#         # -----------------------------------------
#         # INPUT VALIDATION
#         # -----------------------------------------

#         try:

#             target = target_field.value.strip()

#             start_port = int(start_port_field.value)
#             end_port = int(end_port_field.value)
#             timeout = float(timeout_field.value)

#             if not target:
#                 raise ValueError("Please enter a target.")

#             if not 1 <= start_port <= 65535:
#                 raise ValueError("Invalid start port.")

#             if not 1 <= end_port <= 65535:
#                 raise ValueError("Invalid end port.")

#             if start_port > end_port:
#                 raise ValueError("Start port cannot exceed end port.")

#             if end_port - start_port + 1 > 4096:
#                 raise ValueError("Maximum 4096 ports per scan.")

#             if not 0.1 <= timeout <= 5:
#                 raise ValueError("Timeout must be between 0.1 and 5 seconds.")

#         except ValueError as error:

#             show_message(str(error))
#             return

#         # -----------------------------------------
#         # INITIALIZE SCAN
#         # -----------------------------------------

#         scanning = True

#         open_count = 0
#         filtered_count = 0

#         total = end_port - start_port + 1

#         start_button.disabled = True
#         stop_button.disabled = False

#         result_list.controls.clear()

#         result_list.controls.append(
#             ft.Text(
#                 "Waiting for open ports...",
#                 color=MUTED,
#             )
#         )

#         total_value.value = str(total)
#         scanned_value.value = "0"
#         open_value.value = "0"
#         filtered_value.value = "0"

#         progress_bar.value = 0
#         progress_text.value = "Initializing scan..."

#         page.update()

#         # -----------------------------------------
#         # PROGRESS CALLBACK
#         # -----------------------------------------

#         async def update_progress(
#             scanned,
#             total_ports,
#             result,
#         ):

#             nonlocal open_count
#             nonlocal filtered_count

#             scanned_value.value = str(scanned)

#             progress_bar.value = scanned / total_ports

#             progress_text.value = f"Scanning {scanned} / {total_ports} ports"

#             if result["status"] == "OPEN":

#                 open_count += 1

#                 open_value.value = str(open_count)

#                 if len(result_list.controls) == 1 and isinstance(
#                     result_list.controls[0],
#                     ft.Text,
#                 ):
#                     result_list.controls.clear()

#                 result_list.controls.append(create_result_row(result))

#             elif result["status"] == "FILTERED":

#                 filtered_count += 1

#                 filtered_value.value = str(filtered_count)

#             # Reduce unnecessary UI updates
#             if (
#                 scanned % 10 == 0
#                 or result["status"] == "OPEN"
#                 or scanned == total_ports
#             ):
#                 page.update()

#         # -----------------------------------------
#         # EXECUTE SCAN
#         # -----------------------------------------

#         try:

#             record = await scanner.scan(
#                 target=target,
#                 start_port=start_port,
#                 end_port=end_port,
#                 timeout=timeout,
#                 progress_callback=update_progress,
#             )

#             display_record(record)

#             load_history()

#             if record["completed"]:

#                 show_message("Scan completed successfully.")

#             else:

#                 show_message("Scan stopped.")

#         except Exception as error:

#             progress_text.value = "Scan failed."

#             show_message(f"Scan error: {error}")

#             page.update()

#         finally:

#             scanning = False

#             start_button.disabled = False
#             stop_button.disabled = True

#             page.update()

#     # =================================================
#     # STOP SCAN
#     # =================================================

#     def stop_scan(e):

#         if not scanning:
#             return

#         scanner.stop()

#         stop_button.disabled = True

#         progress_text.value = "Stopping scan..."

#         page.update()

#     start_button.on_click = start_scan
#     stop_button.on_click = stop_scan

#     # =================================================
#     # SIDEBAR
#     # =================================================

#     sidebar = ft.Container(
#         width=250,
#         bgcolor=SIDEBAR,
#         padding=20,
#         content=ft.Column(
#             controls=[
#                 # Logo
#                 ft.Row(
#                     controls=[
#                         ft.Icon(
#                             ft.Icons.SHIELD,
#                             color=GREEN,
#                             size=30,
#                         ),
#                         ft.Text(
#                             "PyScan",
#                             color=WHITE,
#                             size=24,
#                             weight=ft.FontWeight.BOLD,
#                         ),
#                     ],
#                     spacing=10,
#                 ),
#                 ft.Divider(color=BORDER),
#                 ft.Text(
#                     "WORKSPACE",
#                     color=MUTED,
#                     size=10,
#                     weight=ft.FontWeight.BOLD,
#                 ),
#                 ft.Container(
#                     bgcolor="#123C32",
#                     border_radius=8,
#                     padding=12,
#                     content=ft.Row(
#                         controls=[
#                             ft.Icon(
#                                 ft.Icons.DASHBOARD,
#                                 color=GREEN_LIGHT,
#                                 size=18,
#                             ),
#                             ft.Text(
#                                 "Dashboard",
#                                 color=WHITE,
#                                 size=13,
#                             ),
#                         ],
#                         spacing=10,
#                     ),
#                 ),
#                 ft.Divider(color=BORDER),
#                 ft.Text(
#                     "SCAN HISTORY",
#                     color=MUTED,
#                     size=11,
#                     weight=ft.FontWeight.BOLD,
#                 ),
#                 history_list,
#                 ft.Container(expand=True),
#                 ft.Divider(color=BORDER),
#                 ft.Text(
#                     "PyScan v1.0.0",
#                     color=MUTED,
#                     size=11,
#                 ),
#                 ft.Text(
#                     "TCP Network Scanner",
#                     color=MUTED,
#                     size=10,
#                 ),
#             ],
#             spacing=15,
#             expand=True,
#         ),
#     )

#     # =================================================
#     # HEADER
#     # =================================================

#     header = ft.Row(
#         controls=[
#             ft.Column(
#                 controls=[
#                     ft.Text(
#                         "Network Scanner",
#                         color=WHITE,
#                         size=27,
#                         weight=ft.FontWeight.BOLD,
#                     ),
#                     ft.Text(
#                         "Monitor and discover TCP port availability.",
#                         color=MUTED,
#                         size=12,
#                     ),
#                 ],
#                 spacing=5,
#                 expand=True,
#             ),
#             ft.Container(
#                 bgcolor="#123C32",
#                 padding=12,
#                 border_radius=8,
#                 content=ft.Row(
#                     controls=[
#                         ft.Icon(
#                             ft.Icons.CIRCLE,
#                             color=GREEN,
#                             size=9,
#                         ),
#                         ft.Text(
#                             "SYSTEM READY",
#                             color=GREEN_LIGHT,
#                             size=10,
#                             weight=ft.FontWeight.BOLD,
#                         ),
#                     ],
#                     spacing=7,
#                 ),
#             ),
#         ],
#         alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
#     )

#     # =================================================
#     # CONFIGURATION CARD
#     # =================================================

#     configuration_card = ft.Container(
#         bgcolor=CARD,
#         padding=22,
#         border_radius=14,
#         border=ft.Border.all(1, BORDER),
#         content=ft.Column(
#             controls=[
#                 ft.Text(
#                     "Scan Configuration",
#                     color=WHITE,
#                     size=17,
#                     weight=ft.FontWeight.BOLD,
#                 ),
#                 ft.Text(
#                     "Enter your target and configure the port range.",
#                     color=MUTED,
#                     size=12,
#                 ),
#                 target_field,
#                 ft.Row(
#                     controls=[
#                         start_port_field,
#                         end_port_field,
#                         timeout_field,
#                     ],
#                     spacing=12,
#                     wrap=True,
#                 ),
#                 ft.Row(
#                     controls=[
#                         start_button,
#                         stop_button,
#                     ],
#                     spacing=12,
#                 ),
#             ],
#             spacing=15,
#         ),
#     )

#     # =================================================
#     # STATISTICS
#     # =================================================

#     statistics = ft.Row(
#         controls=[
#             create_stat_card(
#                 "Total Ports",
#                 total_value,
#                 ft.Icons.LAN,
#                 WHITE,
#             ),
#             create_stat_card(
#                 "Scanned",
#                 scanned_value,
#                 ft.Icons.RADAR,
#                 GREEN,
#             ),
#             create_stat_card(
#                 "Open Ports",
#                 open_value,
#                 ft.Icons.CHECK_CIRCLE,
#                 GREEN_LIGHT,
#             ),
#             create_stat_card(
#                 "Filtered",
#                 filtered_value,
#                 ft.Icons.WARNING,
#                 YELLOW,
#             ),
#         ],
#         spacing=12,
#     )

#     # =================================================
#     # PROGRESS CARD
#     # =================================================

#     progress_card = ft.Container(
#         bgcolor=CARD,
#         padding=20,
#         border_radius=14,
#         border=ft.Border.all(1, BORDER),
#         content=ft.Column(
#             controls=[
#                 ft.Row(
#                     controls=[
#                         ft.Text(
#                             "Scan Progress",
#                             color=WHITE,
#                             weight=ft.FontWeight.BOLD,
#                         ),
#                         progress_text,
#                     ],
#                     alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
#                 ),
#                 progress_bar,
#             ],
#             spacing=15,
#         ),
#     )

#     # =================================================
#     # RESULTS CARD
#     # =================================================

#     results_card = ft.Container(
#         bgcolor=CARD,
#         padding=20,
#         border_radius=14,
#         border=ft.Border.all(1, BORDER),
#         expand=True,
#         content=ft.Column(
#             controls=[
#                 ft.Row(
#                     controls=[
#                         ft.Text(
#                             "Open Ports & Services",
#                             color=WHITE,
#                             size=17,
#                             weight=ft.FontWeight.BOLD,
#                         ),
#                         ft.Text(
#                             "TCP",
#                             color=GREEN_LIGHT,
#                             size=11,
#                         ),
#                     ],
#                     alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
#                 ),
#                 ft.Divider(color=BORDER),
#                 result_list,
#             ],
#             spacing=12,
#             expand=True,
#         ),
#     )

#     # =================================================
#     # MAIN CONTENT
#     # =================================================

#     main_content = ft.Container(
#         expand=True,
#         padding=25,
#         content=ft.Column(
#             controls=[
#                 header,
#                 configuration_card,
#                 statistics,
#                 progress_card,
#                 results_card,
#             ],
#             spacing=18,
#             expand=True,
#             scroll=ft.ScrollMode.AUTO,
#         ),
#     )

#     # =================================================
#     # APPLICATION LAYOUT
#     # =================================================

#     page.add(
#         ft.Row(
#             controls=[
#                 sidebar,
#                 main_content,
#             ],
#             spacing=0,
#             expand=True,
#         )
#     )

#     load_history()


# # =====================================================
# # APPLICATION ENTRY POINT
# # =====================================================

# if __name__ == "__main__":
#     ft.run(main)

import flet as ft

from scanner import PortScanner


# =====================================================
# COLORS
# =====================================================

BG = "#0B1120"
SIDEBAR = "#111B2E"
CARD = "#172338"
BORDER = "#263750"

GREEN = "#10B981"
GREEN_LIGHT = "#34D399"

WHITE = "#F8FAFC"
MUTED = "#94A3B8"

RED = "#EF4444"
YELLOW = "#F59E0B"


# =====================================================
# MAIN APPLICATION
# =====================================================

def main(page: ft.Page):

    scanner = PortScanner(max_workers=50)

    scanning = False
    open_count = 0
    filtered_count = 0

    selected_record = (
        scanner.history[0] if scanner.history else None
    )

    # =================================================
    # PAGE CONFIGURATION
    # =================================================

    page.title = "PyScan | Network Port Scanner"
    page.bgcolor = BG
    page.padding = 0
    page.spacing = 0
    page.theme_mode = ft.ThemeMode.DARK

    page.window.width = 1250
    page.window.height = 850
    page.window.min_width = 950
    page.window.min_height = 650

    # =================================================
    # FILE PICKER
    # =================================================

    file_picker = ft.FilePicker()

    page.services.append(file_picker)

    # =================================================
    # INPUT BORDER
    # =================================================

    def input_border():

        return {
            ft.ControlState.DEFAULT: ft.OutlineInputBorder(
                border_radius=10,
                side=ft.BorderSide(
                    width=1,
                    color=BORDER,
                ),
            ),

            ft.ControlState.FOCUSED: ft.OutlineInputBorder(
                border_radius=10,
                side=ft.BorderSide(
                    width=1,
                    color=GREEN,
                ),
            ),
        }

    # =================================================
    # MESSAGE DIALOG
    # =================================================

    def show_message(message):

        dialog = ft.AlertDialog(
            modal=True,

            title=ft.Text(
                "PyScan",
                color=WHITE,
            ),

            content=ft.Text(
                message,
                color=MUTED,
            ),

            actions=[
                ft.TextButton(
                    content="OK",
                    on_click=lambda e: page.pop_dialog(),
                )
            ],

            bgcolor=CARD,
        )

        page.show_dialog(dialog)

    # =================================================
    # INPUT FIELDS
    # =================================================

    target_field = ft.TextField(
        label="Target IP / Hostname",
        hint_text="Example: 127.0.0.1",
        value="127.0.0.1",
        expand=True,
        border=input_border(),
    )

    start_port_field = ft.TextField(
        label="Start Port",
        value="1",
        width=130,
        keyboard_type=ft.KeyboardType.NUMBER,
        border=input_border(),
    )

    end_port_field = ft.TextField(
        label="End Port",
        value="1000",
        width=130,
        keyboard_type=ft.KeyboardType.NUMBER,
        border=input_border(),
    )

    timeout_field = ft.TextField(
        label="Timeout (seconds)",
        value="1",
        width=160,
        border=input_border(),
    )

    # =================================================
    # STATISTICS
    # =================================================

    total_value = ft.Text(
        "0",
        size=26,
        weight=ft.FontWeight.BOLD,
        color=WHITE,
    )

    scanned_value = ft.Text(
        "0",
        size=26,
        weight=ft.FontWeight.BOLD,
        color=GREEN_LIGHT,
    )

    open_value = ft.Text(
        "0",
        size=26,
        weight=ft.FontWeight.BOLD,
        color=GREEN,
    )

    filtered_value = ft.Text(
        "0",
        size=26,
        weight=ft.FontWeight.BOLD,
        color=YELLOW,
    )

    def create_stat_card(title, value, icon, icon_color):

        return ft.Container(
            expand=True,
            bgcolor=CARD,
            padding=18,
            border_radius=12,
            border=ft.Border.all(1, BORDER),

            content=ft.Column(
                controls=[
                    ft.Row(
                        controls=[
                            ft.Text(
                                title,
                                color=MUTED,
                                size=12,
                            ),

                            ft.Icon(
                                icon,
                                color=icon_color,
                                size=20,
                            ),
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    ),

                    value,
                ],
                spacing=12,
            ),
        )

    # =================================================
    # PROGRESS
    # =================================================

    progress_bar = ft.ProgressBar(
        value=0,
        color=GREEN,
        bgcolor=BORDER,
        bar_height=8,
    )

    progress_text = ft.Text(
        "Ready to scan",
        color=MUTED,
        size=12,
    )

    # =================================================
    # RESULT AND HISTORY CONTAINERS
    # =================================================

    result_list = ft.Column(
        spacing=8,
        expand=True,
        scroll=ft.ScrollMode.AUTO,
    )

    history_list = ft.Column(
        spacing=10,
        expand=True,
        scroll=ft.ScrollMode.AUTO,
    )

    # =================================================
    # REPORT PREVIEW
    # =================================================

    report_preview = ft.Text(
        "Run a scan or select a previous scan to view its report.",
        color=MUTED,
        size=12,
    )

    report_status = ft.Text(
        "No report selected",
        color=MUTED,
        size=11,
    )

    # =================================================
    # BUTTONS
    # =================================================

    start_button = ft.Button(
        content="Start Scan",
        icon=ft.Icons.PLAY_ARROW,
        bgcolor=GREEN,
        color=WHITE,
        height=45,
    )

    stop_button = ft.Button(
        content="Stop Scan",
        icon=ft.Icons.STOP,
        bgcolor="#40212A",
        color=RED,
        height=45,
        disabled=True,
    )

    clear_history_button = ft.Button(
        content="Clear All History",
        icon=ft.Icons.DELETE_SWEEP,
        bgcolor="#40212A",
        color=RED,
    )

    download_txt_button = ft.Button(
        content="Download TXT",
        icon=ft.Icons.DOWNLOAD,
        bgcolor=GREEN,
        color=WHITE,
        disabled=selected_record is None,
    )

    download_csv_button = ft.Button(
        content="Download CSV",
        icon=ft.Icons.TABLE_VIEW,
        bgcolor="#263750",
        color=WHITE,
        disabled=selected_record is None,
    )

    # =================================================
    # RESULT ROW
    # =================================================

    def create_result_row(item):

        return ft.Container(
            bgcolor="#101C2E",
            padding=12,
            border_radius=8,

            content=ft.Row(
                controls=[
                    ft.Icon(
                        ft.Icons.CIRCLE,
                        color=GREEN,
                        size=9,
                    ),

                    ft.Text(
                        str(item["port"]),
                        color=WHITE,
                        width=100,
                        weight=ft.FontWeight.BOLD,
                    ),

                    ft.Text(
                        item["service"],
                        color=MUTED,
                        expand=True,
                    ),

                    ft.Text(
                        "OPEN",
                        color=GREEN_LIGHT,
                        weight=ft.FontWeight.BOLD,
                        size=12,
                    ),
                ],
            ),
        )

    # =================================================
    # REPORT PREVIEW UPDATE
    # =================================================

    def update_report_panel(record):

        if record is None:

            report_preview.value = (
                "Run a scan or select a previous scan to view its report."
            )

            report_status.value = "No report selected"

            download_txt_button.disabled = True
            download_csv_button.disabled = True

            return

        report_preview.value = (
            f"Target: {record.get('target', 'N/A')}\n"
            f"IP Address: {record.get('ip', 'N/A')}\n"
            f"Date: {record.get('date', 'N/A')}\n"
            f"Port Range: {record.get('start_port', 0)} - "
            f"{record.get('end_port', 0)}\n"
            f"Total Ports: {record.get('total_ports', 0)}\n"
            f"Scanned Ports: {record.get('scanned_ports', 0)}\n"
            f"Open Ports: {len(record.get('open_ports', []))}\n"
            f"Closed Ports: {record.get('closed_count', 0)}\n"
            f"Filtered Ports: {record.get('filtered_count', 0)}\n"
            f"Status: {'Completed' if record.get('completed') else 'Stopped'}"
        )

        report_status.value = "Report ready to download"

        download_txt_button.disabled = False
        download_csv_button.disabled = False

    # =================================================
    # DISPLAY SCAN RECORD
    # =================================================

    def display_record(record):

        result_list.controls.clear()

        open_ports = record.get("open_ports", [])

        if open_ports:

            for item in open_ports:

                result_list.controls.append(
                    create_result_row(item)
                )

        else:

            result_list.controls.append(
                ft.Text(
                    "No open ports found.",
                    color=MUTED,
                    size=13,
                )
            )

        total_value.value = str(
            record.get("total_ports", 0)
        )

        scanned_value.value = str(
            record.get("scanned_ports", 0)
        )

        open_value.value = str(len(open_ports))

        filtered_value.value = str(
            record.get("filtered_count", 0)
        )

        total = max(
            record.get("total_ports", 1),
            1,
        )

        progress_bar.value = (
            record.get("scanned_ports", 0) / total
        )

        progress_text.value = (
            "Scan completed"
            if record.get("completed")
            else "Scan stopped"
        )

        update_report_panel(record)

        page.update()

    # =================================================
    # SELECT HISTORY RECORD
    # =================================================

    def restore_record(record):

        nonlocal selected_record

        selected_record = record

        target_field.value = record.get("target", "")

        start_port_field.value = str(
            record.get("start_port", 1)
        )

        end_port_field.value = str(
            record.get("end_port", 1000)
        )

        display_record(record)

        show_message("Previous scan and its report loaded.")

    # =================================================
    # DELETE SINGLE HISTORY RECORD
    # =================================================

    def confirm_delete_history(index):

        if not 0 <= index < len(scanner.history):
            return

        record = scanner.history[index]

        def delete_confirmed(e):

            nonlocal selected_record

            page.pop_dialog()

            deleted_record = scanner.delete_history(index)

            if selected_record is deleted_record:

                if scanner.history:
                    selected_record = scanner.history[0]
                    display_record(selected_record)

                else:
                    selected_record = None
                    clear_selected_record()

            load_history()

            show_message("Scan history record deleted.")

        def cancel_delete(e):
            page.pop_dialog()

        dialog = ft.AlertDialog(
            modal=True,

            title=ft.Text(
                "Delete Scan History?",
                color=WHITE,
            ),

            content=ft.Text(
                f"Delete the scan record for "
                f"{record.get('target', 'Unknown')}?\n\n"
                "This action cannot be undone.",
                color=MUTED,
            ),

            actions=[
                ft.TextButton(
                    content="Cancel",
                    on_click=cancel_delete,
                ),

                ft.Button(
                    content="Delete",
                    bgcolor=RED,
                    color=WHITE,
                    on_click=delete_confirmed,
                ),
            ],

            bgcolor=CARD,
        )

        page.show_dialog(dialog)

    # =================================================
    # CLEAR SELECTED RECORD
    # =================================================

    def clear_selected_record():

        result_list.controls.clear()

        result_list.controls.append(
            ft.Text(
                "No scan selected.",
                color=MUTED,
            )
        )

        total_value.value = "0"
        scanned_value.value = "0"
        open_value.value = "0"
        filtered_value.value = "0"

        progress_bar.value = 0
        progress_text.value = "Ready to scan"

        update_report_panel(None)

        page.update()

    # =================================================
    # CLEAR ALL HISTORY
    # =================================================

    def confirm_clear_history(e):

        if not scanner.history:

            show_message("There is no scan history to delete.")
            return

        def clear_confirmed(e):

            nonlocal selected_record

            page.pop_dialog()

            scanner.clear_history()

            selected_record = None

            clear_selected_record()

            load_history()

            show_message("All scan history has been deleted.")

        def cancel_clear(e):
            page.pop_dialog()

        dialog = ft.AlertDialog(
            modal=True,

            title=ft.Text(
                "Clear All Scan History?",
                color=WHITE,
            ),

            content=ft.Text(
                "This will permanently delete all saved scan records.\n\n"
                "This action cannot be undone.",
                color=MUTED,
            ),

            actions=[
                ft.TextButton(
                    content="Cancel",
                    on_click=cancel_clear,
                ),

                ft.Button(
                    content="Delete Everything",
                    bgcolor=RED,
                    color=WHITE,
                    on_click=clear_confirmed,
                ),
            ],

            bgcolor=CARD,
        )

        page.show_dialog(dialog)

    clear_history_button.on_click = confirm_clear_history

    # =================================================
    # LOAD HISTORY
    # =================================================

    def load_history():

        history_list.controls.clear()

        if not scanner.history:

            history_list.controls.append(
                ft.Text(
                    "No scan history available.",
                    color=MUTED,
                    size=12,
                )
            )

        for index, record in enumerate(scanner.history):

            target = record.get("target", "Unknown")
            date = record.get("date", "Unknown date")
            count = len(record.get("open_ports", []))

            history_card = ft.Container(
                bgcolor=CARD,
                padding=12,
                border_radius=10,
                border=ft.Border.all(1, BORDER),

                content=ft.Column(
                    controls=[
                        ft.Text(
                            target,
                            color=WHITE,
                            weight=ft.FontWeight.BOLD,
                            size=13,
                        ),

                        ft.Text(
                            date,
                            color=MUTED,
                            size=10,
                        ),

                        ft.Text(
                            f"Open ports: {count}",
                            color=GREEN_LIGHT,
                            size=11,
                        ),

                        ft.Row(
                            controls=[
                                ft.Button(
                                    content="Load",
                                    height=32,
                                    on_click=lambda e, r=record: restore_record(r),
                                ),

                                ft.Button(
                                    content="Delete",
                                    height=32,
                                    bgcolor="#40212A",
                                    color=RED,
                                    on_click=lambda e, i=index: confirm_delete_history(i),
                                ),
                            ],
                            spacing=8,
                        ),
                    ],
                    spacing=6,
                ),
            )

            history_list.controls.append(history_card)

        page.update()

    # =================================================
    # DOWNLOAD REPORT
    # =================================================

    async def download_report(extension):

        if selected_record is None:

            show_message("Please select a scan before downloading a report.")
            return

        try:

            if extension == "txt":

                report_content = scanner.generate_text_report(
                    selected_record
                )

            elif extension == "csv":

                report_content = scanner.generate_csv_report(
                    selected_record
                )

            else:

                show_message("Unsupported report format.")
                return

            file_name = (
                f"pyscan_report_"
                f"{selected_record.get('ip', 'scan')}.{extension}"
            )

            saved_path = await file_picker.save_file(
                dialog_title="Save PyScan Report",
                file_name=file_name,
                file_type=ft.FilePickerFileType.CUSTOM,
                allowed_extensions=[extension],
                src_bytes=report_content.encode("utf-8"),
            )

            if saved_path:

                show_message(
                    f"Report saved successfully:\n{saved_path}"
                )

        except Exception as error:

            show_message(
                f"Unable to save report: {error}"
            )

    async def download_txt(e):
        await download_report("txt")

    async def download_csv(e):
        await download_report("csv")

    download_txt_button.on_click = download_txt
    download_csv_button.on_click = download_csv

    # =================================================
    # START SCAN
    # =================================================

    async def start_scan(e):

        nonlocal scanning
        nonlocal open_count
        nonlocal filtered_count
        nonlocal selected_record

        if scanning:
            return

        try:

            target = target_field.value.strip()

            start_port = int(start_port_field.value)
            end_port = int(end_port_field.value)
            timeout = float(timeout_field.value)

            if not target:
                raise ValueError("Please enter a target.")

            if not 1 <= start_port <= 65535:
                raise ValueError("Invalid start port.")

            if not 1 <= end_port <= 65535:
                raise ValueError("Invalid end port.")

            if start_port > end_port:
                raise ValueError(
                    "Start port cannot exceed end port."
                )

            if end_port - start_port + 1 > 4096:
                raise ValueError(
                    "Maximum 4096 ports per scan."
                )

            if not 0.1 <= timeout <= 5:
                raise ValueError(
                    "Timeout must be between 0.1 and 5 seconds."
                )

        except ValueError as error:

            show_message(str(error))
            return

        scanning = True

        open_count = 0
        filtered_count = 0

        total = end_port - start_port + 1

        start_button.disabled = True
        stop_button.disabled = False

        result_list.controls.clear()

        result_list.controls.append(
            ft.Text(
                "Waiting for scan results...",
                color=MUTED,
            )
        )

        total_value.value = str(total)
        scanned_value.value = "0"
        open_value.value = "0"
        filtered_value.value = "0"

        progress_bar.value = 0
        progress_text.value = "Initializing scan..."

        page.update()

        # ---------------------------------------------
        # PROGRESS CALLBACK
        # ---------------------------------------------

        async def update_progress(
            scanned,
            total_ports,
            result,
        ):

            nonlocal open_count
            nonlocal filtered_count

            scanned_value.value = str(scanned)

            progress_bar.value = scanned / total_ports

            progress_text.value = (
                f"Scanning {scanned} / {total_ports} ports"
            )

            if result["status"] == "OPEN":

                open_count += 1
                open_value.value = str(open_count)

                if (
                    len(result_list.controls) == 1
                    and isinstance(result_list.controls[0], ft.Text)
                ):
                    result_list.controls.clear()

                result_list.controls.append(
                    create_result_row(result)
                )

            elif result["status"] == "FILTERED":

                filtered_count += 1

                filtered_value.value = str(filtered_count)

            if (
                scanned % 10 == 0
                or result["status"] == "OPEN"
                or scanned == total_ports
            ):
                page.update()

        # ---------------------------------------------
        # EXECUTE SCAN
        # ---------------------------------------------

        try:

            record = await scanner.scan(
                target=target,
                start_port=start_port,
                end_port=end_port,
                timeout=timeout,
                progress_callback=update_progress,
            )

            selected_record = record

            display_record(record)

            load_history()

            if record["completed"]:

                show_message(
                    "Scan completed. Your report is ready."
                )

            else:

                show_message(
                    "Scan stopped. Partial results have been saved."
                )

        except Exception as error:

            progress_text.value = "Scan failed."

            show_message(
                f"Scan error: {error}"
            )

            page.update()

        finally:

            scanning = False

            start_button.disabled = False
            stop_button.disabled = True

            page.update()

    # =================================================
    # STOP SCAN
    # =================================================

    def stop_scan(e):

        if not scanning:
            return

        scanner.stop()

        stop_button.disabled = True

        progress_text.value = "Stopping scan..."

        page.update()

    start_button.on_click = start_scan
    stop_button.on_click = stop_scan

    # =================================================
    # SIDEBAR
    # =================================================

    sidebar = ft.Container(
        width=270,
        bgcolor=SIDEBAR,
        padding=18,

        content=ft.Column(
            controls=[
                ft.Row(
                    controls=[
                        ft.Icon(
                            ft.Icons.SHIELD,
                            color=GREEN,
                            size=30,
                        ),

                        ft.Text(
                            "PyScan",
                            color=WHITE,
                            size=24,
                            weight=ft.FontWeight.BOLD,
                        ),
                    ],
                    spacing=10,
                ),

                ft.Divider(color=BORDER),

                ft.Text(
                    "WORKSPACE",
                    color=MUTED,
                    size=10,
                    weight=ft.FontWeight.BOLD,
                ),

                ft.Container(
                    bgcolor="#123C32",
                    border_radius=8,
                    padding=12,

                    content=ft.Row(
                        controls=[
                            ft.Icon(
                                ft.Icons.DASHBOARD,
                                color=GREEN_LIGHT,
                                size=18,
                            ),

                            ft.Text(
                                "Dashboard",
                                color=WHITE,
                                size=13,
                            ),
                        ],
                        spacing=10,
                    ),
                ),

                ft.Divider(color=BORDER),

                ft.Row(
                    controls=[
                        ft.Text(
                            "SCAN HISTORY",
                            color=MUTED,
                            size=11,
                            weight=ft.FontWeight.BOLD,
                            expand=True,
                        ),

                        ft.Icon(
                            ft.Icons.HISTORY,
                            color=MUTED,
                            size=17,
                        ),
                    ],
                ),

                history_list,

                clear_history_button,

                ft.Container(expand=True),

                ft.Divider(color=BORDER),

                ft.Text(
                    "PyScan v1.1.0",
                    color=MUTED,
                    size=11,
                ),

                ft.Text(
                    "TCP Network Scanner",
                    color=MUTED,
                    size=10,
                ),
            ],
            spacing=14,
            expand=True,
        ),
    )

    # =================================================
    # HEADER
    # =================================================

    header = ft.Row(
        controls=[
            ft.Column(
                controls=[
                    ft.Text(
                        "Network Scanner",
                        color=WHITE,
                        size=27,
                        weight=ft.FontWeight.BOLD,
                    ),

                    ft.Text(
                        "Monitor and discover TCP port availability.",
                        color=MUTED,
                        size=12,
                    ),
                ],
                spacing=5,
                expand=True,
            ),

            ft.Container(
                bgcolor="#123C32",
                padding=12,
                border_radius=8,

                content=ft.Row(
                    controls=[
                        ft.Icon(
                            ft.Icons.CIRCLE,
                            color=GREEN,
                            size=9,
                        ),

                        ft.Text(
                            "SYSTEM READY",
                            color=GREEN_LIGHT,
                            size=10,
                            weight=ft.FontWeight.BOLD,
                        ),
                    ],
                    spacing=7,
                ),
            ),
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
    )

    # =================================================
    # CONFIGURATION CARD
    # =================================================

    configuration_card = ft.Container(
        bgcolor=CARD,
        padding=22,
        border_radius=14,
        border=ft.Border.all(1, BORDER),

        content=ft.Column(
            controls=[
                ft.Text(
                    "Scan Configuration",
                    color=WHITE,
                    size=17,
                    weight=ft.FontWeight.BOLD,
                ),

                ft.Text(
                    "Enter your target and configure the port range.",
                    color=MUTED,
                    size=12,
                ),

                target_field,

                ft.Row(
                    controls=[
                        start_port_field,
                        end_port_field,
                        timeout_field,
                    ],
                    spacing=12,
                    wrap=True,
                ),

                ft.Row(
                    controls=[
                        start_button,
                        stop_button,
                    ],
                    spacing=12,
                ),
            ],
            spacing=15,
        ),
    )

    # =================================================
    # STATISTICS
    # =================================================

    statistics = ft.Row(
        controls=[
            create_stat_card(
                "Total Ports",
                total_value,
                ft.Icons.LAN,
                WHITE,
            ),

            create_stat_card(
                "Scanned",
                scanned_value,
                ft.Icons.RADAR,
                GREEN,
            ),

            create_stat_card(
                "Open Ports",
                open_value,
                ft.Icons.CHECK_CIRCLE,
                GREEN_LIGHT,
            ),

            create_stat_card(
                "Filtered",
                filtered_value,
                ft.Icons.WARNING,
                YELLOW,
            ),
        ],
        spacing=12,
    )

    # =================================================
    # PROGRESS CARD
    # =================================================

    progress_card = ft.Container(
        bgcolor=CARD,
        padding=20,
        border_radius=14,
        border=ft.Border.all(1, BORDER),

        content=ft.Column(
            controls=[
                ft.Row(
                    controls=[
                        ft.Text(
                            "Scan Progress",
                            color=WHITE,
                            weight=ft.FontWeight.BOLD,
                        ),

                        progress_text,
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),

                progress_bar,
            ],
            spacing=15,
        ),
    )

    # =================================================
    # RESULTS CARD
    # =================================================

    results_card = ft.Container(
        bgcolor=CARD,
        padding=20,
        border_radius=14,
        border=ft.Border.all(1, BORDER),
        expand=True,

        content=ft.Column(
            controls=[
                ft.Row(
                    controls=[
                        ft.Text(
                            "Open Ports & Services",
                            color=WHITE,
                            size=17,
                            weight=ft.FontWeight.BOLD,
                        ),

                        ft.Text(
                            "TCP",
                            color=GREEN_LIGHT,
                            size=11,
                        ),
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),

                ft.Divider(color=BORDER),

                result_list,
            ],
            spacing=12,
            expand=True,
        ),
    )

    # =================================================
    # REPORT CARD
    # =================================================

    report_card = ft.Container(
        bgcolor=CARD,
        padding=20,
        border_radius=14,
        border=ft.Border.all(1, BORDER),

        content=ft.Column(
            controls=[
                ft.Row(
                    controls=[
                        ft.Icon(
                            ft.Icons.DESCRIPTION,
                            color=GREEN,
                            size=22,
                        ),

                        ft.Text(
                            "Scan Report",
                            color=WHITE,
                            size=17,
                            weight=ft.FontWeight.BOLD,
                            expand=True,
                        ),

                        report_status,
                    ],
                ),

                ft.Divider(color=BORDER),

                report_preview,

                ft.Divider(color=BORDER),

                ft.Row(
                    controls=[
                        download_txt_button,
                        download_csv_button,
                    ],
                    spacing=12,
                    wrap=True,
                ),
            ],
            spacing=12,
        ),
    )

    # =================================================
    # MAIN CONTENT
    # =================================================

    main_content = ft.Container(
        expand=True,
        padding=25,

        content=ft.Column(
            controls=[
                header,
                configuration_card,
                statistics,
                progress_card,
                results_card,
                report_card,
            ],
            spacing=18,
            expand=True,
            scroll=ft.ScrollMode.AUTO,
        ),
    )

    # =================================================
    # APPLICATION LAYOUT
    # =================================================

    page.add(
        ft.Row(
            controls=[
                sidebar,
                main_content,
            ],
            spacing=0,
            expand=True,
        )
    )

    load_history()

    if selected_record is not None:
        display_record(selected_record)
    else:
        clear_selected_record()


# =====================================================
# APPLICATION ENTRY POINT
# =====================================================

if __name__ == "__main__":
    ft.run(main)
