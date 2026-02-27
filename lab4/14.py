from datetime import datetime, timedelta
import re

def parse_moment(moment_str):
    # Example: "2025-01-01 UTC+03:00"
    match = re.match(r'(\d{4}-\d{2}-\d{2}) UTC([+-])(\d{2}):(\d{2})', moment_str)
    if not match:
        raise ValueError("Invalid format")

    date_part, sign, hh, mm = match.groups()
    date = datetime.strptime(date_part, "%Y-%m-%d")

    offset_hours = int(hh) + int(mm) / 60
    if sign == '-':
        offset_hours = -offset_hours

    # Convert local midnight to UTC: subtract the offset
    # If offset is +03:00, local midnight = 03:00 UTC the previous day? Wait:
    # Local time = UTC + offset. So UTC = Local - offset.
    # Local midnight (00:00) in UTC = 00:00 - offset.
    utc_midnight = date - timedelta(hours=offset_hours)

    return utc_midnight

def main():
    moment1_str = input().strip()
    moment2_str = input().strip()

    utc1 = parse_moment(moment1_str)
    utc2 = parse_moment(moment2_str)

    diff = abs((utc2 - utc1).total_seconds()) / (24 * 3600)
    print(int(diff))

if __name__ == "__main__":
    main()
