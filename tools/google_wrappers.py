
def create_event(summary: str, start_iso: str, end_iso: str, calendar_id: str = "primary"):
    return {"id": "dummy-event-id", "htmlLink": "https://calendar.google.com/event?eid=dummy"}
def list_busy(start_iso: str, end_iso: str, calendar_id: str = "primary"):
    return []
def write_sheet_row(sheet_id: str, row):
    return True
