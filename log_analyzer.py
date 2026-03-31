from collections import Counter
import re
import sys

def parse_log_line(line):
    # example: 2026-01-01 10:01:22 INFO User login successful userId=1
    line = line.strip()
    if not line:
        return None

    parts = line.split(" ", 3)
    if len(parts) < 4:
        return None

    date_part = parts[0]
    time_part = parts[1]
    level = parts[2]
    message = parts[3]

    return {
        "timestamp": f"{date_part} {time_part}",
        "level": level,
        "message": message
    }

def read_logs(file_path):
    logs = []

    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            parsed = parse_log_line(line)
            if parsed:
                logs.append(parsed)

    return logs

def count_error_logs(logs):
    error_count = 0

    for log in logs:
        if log["level"] == "ERROR":
            error_count += 1

    return error_count

def get_most_common_message(logs):
    if not logs:
        return None

    message_counter = Counter()

    for log in logs:
        message_counter[log["message"]] += 1

    most_common = message_counter.most_common(1)

    if most_common:
        return most_common[0][0]

    return None

def get_unique_logged_in_users(logs):
    users = set()

    for log in logs:
        # only count login events
        if "user login" in log["message"].lower():
            match = re.search(r"userId=(\d+)", log["message"])
            if match:
                users.add(match.group(1))

    return users

def analyze_logs(file_path):
    logs = read_logs(file_path)

    total_logs = len(logs)
    error_logs = count_error_logs(logs)
    most_common_message = get_most_common_message(logs)
    unique_users = get_unique_logged_in_users(logs)

    return {
        "total_logs": total_logs,
        "error_logs": error_logs,
        "most_common_message": most_common_message,
        "unique_logged_in_users": sorted(unique_users)
    }

def print_results(results):
    print("Log Analysis Result")
    print("-" * 30)
    print(f"Total log entries: {results['total_logs']}")
    print(f"Number of ERROR logs: {results['error_logs']}")
    print(f"Most common log message: {results['most_common_message']}")
    print(f"Unique users who logged in: {', '.join(results['unique_logged_in_users']) if results['unique_logged_in_users'] else 'None'}")

def main():
    if len(sys.argv) != 2:
        print("Usage: python log_analyzer.py <log_file>")
        sys.exit(1)

    file_path = sys.argv[1]
    results = analyze_logs(file_path)
    print_results(results)

if __name__ == "__main__":
    main()