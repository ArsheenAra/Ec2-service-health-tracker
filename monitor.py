import os
import shutil
from urllib.error import HTTPError, URLError
from urllib.request import urlopen

import mysql.connector


def check_http(url):
    try:
        with urlopen(url, timeout=5) as response:
            code = response.status
            if 200 <= code < 300:
                return "UP", code, None
            return "DOWN", code, f"Unexpected HTTP status {code}"

    except HTTPError as error:
        return "DOWN", error.code, f"HTTP {error.code}: {error.reason}"

    except (URLError, TimeoutError) as error:
        return "DOWN", None, str(error)


def get_disk_usage_percent(path):
    disk = shutil.disk_usage(path)
    return round(disk.used / disk.total * 100, 2)


def save_check(status, http_status, disk_percent, error_message):
    password = os.environ["DB_PASSWORD"]

    with mysql.connector.connect(
        host="127.0.0.1",
        user="health_monitor",
        password=password,
        database="service_health",
    ) as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                INSERT INTO health_checks
                    (checked_at, status, http_status, disk_used_pct, error_message)
                VALUES (UTC_TIMESTAMP(), %s, %s, %s, %s)
                """,
                (status, http_status, disk_percent, error_message),
            )

            cursor.execute(
                "SELECT id FROM incidents WHERE recovered_at IS NULL LIMIT 1"
            )
            open_incident = cursor.fetchone()

            if status == "DOWN" and open_incident is None:
                cursor.execute(
                    "INSERT INTO incidents (opened_at) VALUES (UTC_TIMESTAMP())"
                )
            elif status == "UP" and open_incident is not None:
                cursor.execute(
                    "UPDATE incidents SET recovered_at = UTC_TIMESTAMP() WHERE id = %s",
                    (open_incident[0],),
                )

        connection.commit()

status, http_status, error_message = check_http(os.environ["HEALTH_URL"])
disk_percent = get_disk_usage_percent("/")

print(f"Status: {status} | HTTP: {http_status} | Disk: {disk_percent:.2f}%")
save_check(status, http_status, disk_percent, error_message)
print("Saved check to MySQL.")
