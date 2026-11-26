def timeConversion(s):
    """Convert a 12-hour HH:MM:SSAM/PM string to 24-hour format."""
    hour = int(s[:2])
    suffix = s[-2:]
    minute_second = s[2:-2]

    if suffix == "AM":
        hour = 0 if hour == 12 else hour
    else:
        hour = 12 if hour == 12 else hour + 12

    return f"{hour:02d}{minute_second}"


if __name__ == "__main__":
    print(timeConversion(input().strip()))
