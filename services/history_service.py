from database import scan_history


class HistoryService:
    @staticmethod
    def get_history():
        return scan_history.get_all()

    @staticmethod
    def delete_record(scan_id: str):
        return scan_history.delete(scan_id)

    @staticmethod
    def clear_history():
        return scan_history.clear()
