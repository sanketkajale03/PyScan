import csv
import io
from datetime import datetime


def _rows(record):
    return record.get("open_ports", [])


def build_txt_report(record: dict) -> bytes:
    lines = [
        "PyScan - TCP PORT SCAN REPORT",
        "=" * 42,
        f"Target: {record.get('target', '')}",
        f"Scan ID: {record.get('scan_id', '')}",
        f"Started: {record.get('started_at', '')}",
        f"Finished: {record.get('finished_at', '')}",
        f"Port range: {record.get('start_port', '')}-{record.get('end_port', '')}",
        "",
        f"Open ports: {len(_rows(record))}",
        f"Closed ports: {record.get('closed_count', 0)}",
        f"Filtered/timeouts: {record.get('filtered_count', 0)}",
        "",
        "OPEN PORT DETAILS",
        "-" * 42,
    ]
    if _rows(record):
        lines.extend(f"{p.get('port')}  {p.get('service', 'unknown')}  {p.get('status', 'open')}" for p in _rows(record))
    else:
        lines.append("No open ports were detected.")
    if record.get("error"):
        lines.extend(["", f"Error: {record['error']}"])
    lines.extend(["", "Use this tool only on systems you own or are authorized to test."])
    return "\n".join(lines).encode("utf-8")


def build_csv_report(record: dict) -> bytes:
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["target", "scan_id", "started_at", "finished_at", "port", "service", "status"])
    ports = _rows(record)
    if ports:
        for item in ports:
            writer.writerow([
                record.get("target"), record.get("scan_id"),
                record.get("started_at"), record.get("finished_at"),
                item.get("port"), item.get("service"), item.get("status")
            ])
    else:
        writer.writerow([
            record.get("target"), record.get("scan_id"),
            record.get("started_at"), record.get("finished_at"), "", "", "no open ports"
        ])
    return output.getvalue().encode("utf-8-sig")
