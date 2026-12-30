# import asyncio
# import json
# import socket
# from datetime import datetime
# from pathlib import Path

# HISTORY_FILE = Path(__file__).with_name("scan_history.json")

# SERVICE_MAP = {
#     20: "FTP-DATA",
#     21: "FTP",
#     22: "SSH",
#     23: "TELNET",
#     25: "SMTP",
#     53: "DNS",
#     80: "HTTP",
#     110: "POP3",
#     135: "MS-RPC",
#     139: "NETBIOS",
#     143: "IMAP",
#     443: "HTTPS",
#     445: "SMB",
#     3306: "MySQL",
#     3389: "RDP",
#     5432: "PostgreSQL",
#     5900: "VNC",
#     6379: "Redis",
#     8080: "HTTP-PROXY",
#     8443: "HTTPS-ALT",
#     27017: "MongoDB",
# }


# class PortScanner:

#     def __init__(self, max_workers=50):
#         self.max_workers = max_workers
#         self.stop_event = asyncio.Event()
#         self.history = self.load_history()

#     # -----------------------------------------
#     # LOAD HISTORY
#     # -----------------------------------------

#     def load_history(self):

#         if not HISTORY_FILE.exists():
#             return []

#         try:
#             with open(HISTORY_FILE, "r", encoding="utf-8") as file:
#                 data = json.load(file)

#             return data if isinstance(data, list) else []

#         except (json.JSONDecodeError, OSError):
#             return []

#     # -----------------------------------------
#     # SAVE HISTORY
#     # -----------------------------------------

#     def save_history(self):

#         temporary_file = HISTORY_FILE.with_suffix(".tmp")

#         with open(temporary_file, "w", encoding="utf-8") as file:
#             json.dump(self.history, file, indent=4)

#         temporary_file.replace(HISTORY_FILE)

#     # -----------------------------------------
#     # RESOLVE HOSTNAME
#     # -----------------------------------------

#     def resolve_target(self, target):

#         try:
#             return socket.gethostbyname(target)

#         except socket.gaierror:
#             raise ValueError(
#                 "Unable to resolve target. Check the IP address or hostname."
#             )

#     # -----------------------------------------
#     # SCAN SINGLE TCP PORT
#     # -----------------------------------------

#     async def scan_port(self, ip, port, timeout):

#         service = SERVICE_MAP.get(port, "Unknown")

#         if self.stop_event.is_set():
#             return None

#         writer = None

#         try:

#             _, writer = await asyncio.wait_for(
#                 asyncio.open_connection(ip, port), timeout=timeout
#             )

#             return {
#                 "port": port,
#                 "status": "OPEN",
#                 "service": service,
#             }

#         except asyncio.TimeoutError:

#             return {
#                 "port": port,
#                 "status": "FILTERED",
#                 "service": service,
#             }

#         except (ConnectionRefusedError, OSError):

#             return {
#                 "port": port,
#                 "status": "CLOSED",
#                 "service": service,
#             }

#         finally:

#             if writer is not None:
#                 writer.close()

#                 try:
#                     await writer.wait_closed()
#                 except OSError:
#                     pass

#     # -----------------------------------------
#     # MAIN SCAN FUNCTION
#     # -----------------------------------------

#     async def scan(
#         self,
#         target,
#         start_port,
#         end_port,
#         timeout=1.0,
#         progress_callback=None,
#     ):

#         target = target.strip()

#         if not target:
#             raise ValueError("Target cannot be empty.")

#         if not 1 <= start_port <= 65535:
#             raise ValueError("Start port must be between 1 and 65535.")

#         if not 1 <= end_port <= 65535:
#             raise ValueError("End port must be between 1 and 65535.")

#         if start_port > end_port:
#             raise ValueError("Start port cannot exceed end port.")

#         total_ports = end_port - start_port + 1

#         if total_ports > 4096:
#             raise ValueError("Maximum 4096 ports are allowed per scan.")

#         if not 0.1 <= timeout <= 5:
#             raise ValueError("Timeout must be between 0.1 and 5 seconds.")

#         self.stop_event.clear()

#         ip = await asyncio.to_thread(self.resolve_target, target)

#         semaphore = asyncio.Semaphore(self.max_workers)

#         results = []
#         scanned = 0

#         # -------------------------------------
#         # WORKER
#         # -------------------------------------

#         async def worker(port):

#             nonlocal scanned

#             if self.stop_event.is_set():
#                 return

#             async with semaphore:

#                 if self.stop_event.is_set():
#                     return

#                 result = await self.scan_port(ip, port, timeout)

#                 if result is None:
#                     return

#                 results.append(result)
#                 scanned += 1

#                 if progress_callback:
#                     await progress_callback(scanned, total_ports, result)

#         # -------------------------------------
#         # CREATE TASKS
#         # -------------------------------------

#         tasks = [
#             asyncio.create_task(worker(port))
#             for port in range(start_port, end_port + 1)
#         ]

#         try:

#             await asyncio.gather(*tasks)

#         finally:

#             if self.stop_event.is_set():

#                 for task in tasks:
#                     if not task.done():
#                         task.cancel()

#                 await asyncio.gather(*tasks, return_exceptions=True)

#         results.sort(key=lambda item: item["port"])

#         open_ports = [item for item in results if item["status"] == "OPEN"]

#         filtered_ports = [item for item in results if item["status"] == "FILTERED"]

#         completed = not self.stop_event.is_set()

#         # -------------------------------------
#         # SCAN RECORD
#         # -------------------------------------

#         scan_record = {
#             "target": target,
#             "ip": ip,
#             "start_port": start_port,
#             "end_port": end_port,
#             "total_ports": total_ports,
#             "scanned_ports": scanned,
#             "open_ports": open_ports,
#             "filtered_count": len(filtered_ports),
#             "results": results,
#             "completed": completed,
#             "date": datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
#         }

#         self.history.insert(0, scan_record)

#         # Keep the latest 100 scans
#         self.history = self.history[:100]

#         self.save_history()

#         return scan_record

#     # -----------------------------------------
#     # STOP SCAN
#     # -----------------------------------------

#     def stop(self):

#         self.stop_event.set()

import asyncio
import csv
import io
import json
import socket
from datetime import datetime
from pathlib import Path


HISTORY_FILE = Path(__file__).with_name("scan_history.json")

SERVICE_MAP = {
    20: "FTP-DATA",
    21: "FTP",
    22: "SSH",
    23: "TELNET",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    135: "MS-RPC",
    139: "NETBIOS",
    143: "IMAP",
    443: "HTTPS",
    445: "SMB",
    3306: "MySQL",
    3389: "RDP",
    5432: "PostgreSQL",
    5900: "VNC",
    6379: "Redis",
    8080: "HTTP-PROXY",
    8443: "HTTPS-ALT",
    27017: "MongoDB",
}


class PortScanner:

    def __init__(self, max_workers=50):
        self.max_workers = max_workers
        self.stop_event = asyncio.Event()
        self.history = self.load_history()

    # =========================================
    # HISTORY MANAGEMENT
    # =========================================

    def load_history(self):

        if not HISTORY_FILE.exists():
            return []

        try:
            with open(HISTORY_FILE, "r", encoding="utf-8") as file:
                data = json.load(file)

            return data if isinstance(data, list) else []

        except (json.JSONDecodeError, OSError):
            return []

    def save_history(self):

        temporary_file = HISTORY_FILE.with_suffix(".tmp")

        with open(temporary_file, "w", encoding="utf-8") as file:
            json.dump(self.history, file, indent=4)

        temporary_file.replace(HISTORY_FILE)

    def delete_history(self, index):

        if not 0 <= index < len(self.history):
            raise IndexError("Invalid history record.")

        deleted_record = self.history.pop(index)

        self.save_history()

        return deleted_record

    def clear_history(self):

        self.history.clear()
        self.save_history()

    # =========================================
    # TARGET RESOLUTION
    # =========================================

    def resolve_target(self, target):

        try:
            return socket.gethostbyname(target)

        except socket.gaierror:
            raise ValueError(
                "Unable to resolve target. Check the IP address or hostname."
            )

    # =========================================
    # TCP PORT SCAN
    # =========================================

    async def scan_port(self, ip, port, timeout):

        if self.stop_event.is_set():
            return None

        service = SERVICE_MAP.get(port, "Unknown")
        writer = None

        try:

            _, writer = await asyncio.wait_for(
                asyncio.open_connection(ip, port),
                timeout=timeout,
            )

            return {
                "port": port,
                "status": "OPEN",
                "service": service,
            }

        except asyncio.TimeoutError:

            return {
                "port": port,
                "status": "FILTERED",
                "service": service,
            }

        except (ConnectionRefusedError, OSError):

            return {
                "port": port,
                "status": "CLOSED",
                "service": service,
            }

        finally:

            if writer is not None:
                writer.close()

                try:
                    await writer.wait_closed()
                except OSError:
                    pass

    # =========================================
    # MAIN SCAN
    # =========================================

    async def scan(
        self,
        target,
        start_port,
        end_port,
        timeout=1.0,
        progress_callback=None,
    ):

        target = target.strip()

        if not target:
            raise ValueError("Target cannot be empty.")

        if not 1 <= start_port <= 65535:
            raise ValueError("Start port must be between 1 and 65535.")

        if not 1 <= end_port <= 65535:
            raise ValueError("End port must be between 1 and 65535.")

        if start_port > end_port:
            raise ValueError("Start port cannot exceed end port.")

        total_ports = end_port - start_port + 1

        if total_ports > 4096:
            raise ValueError("Maximum 4096 ports are allowed per scan.")

        if not 0.1 <= timeout <= 5:
            raise ValueError("Timeout must be between 0.1 and 5 seconds.")

        self.stop_event.clear()

        ip = await asyncio.to_thread(
            self.resolve_target,
            target,
        )

        semaphore = asyncio.Semaphore(self.max_workers)

        results = []
        scanned = 0

        async def worker(port):

            nonlocal scanned

            if self.stop_event.is_set():
                return

            async with semaphore:

                if self.stop_event.is_set():
                    return

                result = await self.scan_port(
                    ip,
                    port,
                    timeout,
                )

                if result is None:
                    return

                results.append(result)
                scanned += 1

                if progress_callback:
                    await progress_callback(
                        scanned,
                        total_ports,
                        result,
                    )

        tasks = [
            asyncio.create_task(worker(port))
            for port in range(start_port, end_port + 1)
        ]

        try:
            await asyncio.gather(*tasks)

        finally:

            if self.stop_event.is_set():

                for task in tasks:
                    if not task.done():
                        task.cancel()

                await asyncio.gather(
                    *tasks,
                    return_exceptions=True,
                )

        results.sort(key=lambda item: item["port"])

        open_ports = [
            item for item in results
            if item["status"] == "OPEN"
        ]

        filtered_ports = [
            item for item in results
            if item["status"] == "FILTERED"
        ]

        closed_ports = [
            item for item in results
            if item["status"] == "CLOSED"
        ]

        completed = not self.stop_event.is_set()

        record = {
            "target": target,
            "ip": ip,
            "start_port": start_port,
            "end_port": end_port,
            "timeout": timeout,
            "total_ports": total_ports,
            "scanned_ports": scanned,
            "open_ports": open_ports,
            "filtered_count": len(filtered_ports),
            "closed_count": len(closed_ports),
            "results": results,
            "completed": completed,
            "date": datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
        }

        self.history.insert(0, record)
        self.history = self.history[:100]

        self.save_history()

        return record

    # =========================================
    # TEXT REPORT
    # =========================================

    def generate_text_report(self, record):

        open_ports = record.get("open_ports", [])
        results = record.get("results", [])

        lines = [
            "=" * 65,
            "                         PYSCAN",
            "                 TCP PORT SCAN REPORT",
            "=" * 65,
            "",
            "SCAN INFORMATION",
            "-" * 65,
            f"Target             : {record.get('target', 'N/A')}",
            f"Resolved IP        : {record.get('ip', 'N/A')}",
            f"Scan Date          : {record.get('date', 'N/A')}",
            f"Port Range         : {record.get('start_port', 0)} - {record.get('end_port', 0)}",
            f"Timeout            : {record.get('timeout', 'N/A')} seconds",
            f"Scan Status        : {'COMPLETED' if record.get('completed') else 'STOPPED'}",
            "",
            "SCAN STATISTICS",
            "-" * 65,
            f"Total Ports        : {record.get('total_ports', 0)}",
            f"Scanned Ports      : {record.get('scanned_ports', 0)}",
            f"Open Ports         : {len(open_ports)}",
            f"Closed Ports       : {record.get('closed_count', 0)}",
            f"Filtered Ports     : {record.get('filtered_count', 0)}",
            "",
            "OPEN PORTS AND SERVICES",
            "-" * 65,
            f"{'PORT':<12}{'SERVICE':<25}{'STATUS':<15}",
            "-" * 65,
        ]

        if open_ports:

            for item in open_ports:
                lines.append(
                    f"{item['port']:<12}"
                    f"{item['service']:<25}"
                    f"{item['status']:<15}"
                )

        else:
            lines.append("No open ports were detected.")

        lines.extend([
            "",
            "ALL SCANNED PORTS",
            "-" * 65,
            f"{'PORT':<12}{'SERVICE':<25}{'STATUS':<15}",
            "-" * 65,
        ])

        if results:

            for item in results:
                lines.append(
                    f"{item['port']:<12}"
                    f"{item['service']:<25}"
                    f"{item['status']:<15}"
                )

        else:
            lines.append("No ports were scanned.")

        lines.extend([
            "",
            "=" * 65,
            "Report generated by PyScan.",
            "Only scan systems you own or are authorized to test.",
            "=" * 65,
        ])

        return "\n".join(lines)

    # =========================================
    # CSV REPORT
    # =========================================

    def generate_csv_report(self, record):

        output = io.StringIO(newline="")

        writer = csv.writer(output)

        writer.writerow(["PYSCAN TCP PORT SCAN REPORT"])
        writer.writerow(["Target", record.get("target", "N/A")])
        writer.writerow(["Resolved IP", record.get("ip", "N/A")])
        writer.writerow(["Date", record.get("date", "N/A")])
        writer.writerow([
            "Port Range",
            f"{record.get('start_port', 0)}-{record.get('end_port', 0)}",
        ])
        writer.writerow(["Timeout", record.get("timeout", "N/A")])
        writer.writerow([
            "Scan Status",
            "COMPLETED" if record.get("completed") else "STOPPED",
        ])

        writer.writerow([])
        writer.writerow(["SCAN STATISTICS", "VALUE"])
        writer.writerow(["Total Ports", record.get("total_ports", 0)])
        writer.writerow(["Scanned Ports", record.get("scanned_ports", 0)])
        writer.writerow(["Open Ports", len(record.get("open_ports", []))])
        writer.writerow(["Closed Ports", record.get("closed_count", 0)])
        writer.writerow(["Filtered Ports", record.get("filtered_count", 0)])

        writer.writerow([])
        writer.writerow(["PORT DETAILS"])
        writer.writerow(["Port", "Service", "Status"])

        for item in record.get("results", []):

            writer.writerow([
                item["port"],
                item["service"],
                item["status"],
            ])

        return output.getvalue()

    # =========================================
    # STOP SCAN
    # =========================================

    def stop(self):
        self.stop_event.set()
