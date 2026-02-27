from datetime import datetime, timedelta
import re

def parse_timestamp(ts_str):
    """Parse 'YYYY-MM-DD HH:MM:SS UTC±HH:MM' into a UTC datetime."""
    # Example: "2026-01-01 10:00:00 UTC+03:00"
    match = re.match(r'(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) UTC([+-])(\d{2}):(\d{2})', ts_str)
    if not match:
        raise ValueError("Invalid format")
    
    datetime_part, sign, hh, mm = match.groups()
    dt = datetime.strptime(datetime_part, "%Y-%m-%d %H:%M:%S")
    
    offset_hours = int(hh) + int(mm) / 60
    if sign == '-':
        offset_hours = -offset_hours
    
    # Convert to UTC: UTC = local - offset
    return dt - timedelta(hours=offset_hours)

def main():
    start_str = input().strip()
    end_str = input().strip()
    
    start_utc = parse_timestamp(start_str)
    end_utc = parse_timestamp(end_str)
    
    duration = int((end_utc - start_utc).total_seconds())
    print(duration)

if __name__ == "__main__":
    main()
