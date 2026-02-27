from datetime import datetime, timedelta
import re
import math

def parse_moment(moment_str):
    """Parse 'YYYY-MM-DD UTC±HH:MM' into a UTC datetime (midnight)."""
    match = re.match(r'(\d{4}-\d{2}-\d{2}) UTC([+-])(\d{2}):(\d{2})', moment_str)
    if not match:
        raise ValueError("Invalid format")
    date_part, sign, hh, mm = match.groups()
    date = datetime.strptime(date_part, "%Y-%m-%d")
    offset_hours = int(hh) + int(mm) / 60
    if sign == '-':
        offset_hours = -offset_hours
    # Local midnight in UTC = local - offset
    return date - timedelta(hours=offset_hours), offset_hours

def is_leap(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

def get_local_midnight(year, month, day, tz_offset):
    """Get UTC time of local midnight in given time zone for a specific date."""
    try:
        if month == 2 and day == 29 and not is_leap(year):
            local_date = datetime(year, 2, 28)
        else:
            local_date = datetime(year, month, day)
    except ValueError:
        local_date = datetime(year, month, day)
    return local_date - timedelta(hours=tz_offset)

def main():
    birth_str = input().strip()
    current_str = input().strip()
    
    # Parse both moments to UTC and get offsets
    birth_utc, birth_offset = parse_moment(birth_str)
    current_utc, current_offset = parse_moment(current_str)
    
    # Get birth month/day from original birth local time
    birth_local = birth_utc + timedelta(hours=birth_offset)
    birth_month = birth_local.month
    birth_day = birth_local.day
    
    # Current year's birthday candidate
    current_year = (current_utc + timedelta(hours=current_offset)).year
    
    # Try birthday in current year
    candidate_utc = get_local_midnight(current_year, birth_month, birth_day, birth_offset)
    
    # If candidate is before current moment, try next year
    if candidate_utc < current_utc:
        candidate_utc = get_local_midnight(current_year + 1, birth_month, birth_day, birth_offset)
    
    # Calculate days until birthday (ceiling)
    delta = candidate_utc - current_utc
    days = math.ceil(delta.total_seconds() / 86400)
    
    print(days)

if __name__ == "__main__":
    main()
