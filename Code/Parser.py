from datetime import datetime
import re

default_year = 2026

def parse_line(line):
    pass
def parse_date(date_string,year=default_year):
    format_date= "%Y %b %d %H:%M:%S"
    try:
        date = datetime.strptime(f"{year} {date_string}",format_date)
        return date
    except ValueError:
        return None
def parse_file(file_path):
    pass

