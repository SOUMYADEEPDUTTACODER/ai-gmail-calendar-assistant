from services.calender_service import list_events, create_event

def calendar_list_events(time_min: str, time_max: str):
    return list_events(time_min, time_max)

def calendar_create_event(start: str, end: str, title: str):
    return create_event(start, end, title)