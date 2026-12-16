import logging
import psycopg2 as p
import httpx
import time
import datetime
from email.utils import parsedate_to_datetime

URLS = [
    "https://httpbin.org/get",
    "https://docs.postman-echo.com",
]

def check_fallback(client: httpx.CLient, urls: list[str]) -> httpx.Response | None:
    for url in urls:
        try:
            resp = client.get(url, timeout=80.0)
            resp.raise_for_status()
            status_code = resp.status_code
            server = resp.headers.get("server")
            content_type = resp.headers.get("content-type")
            moscow_tz = datetime.timezone(datetime.timedelta(hours=3))
            date_header = resp.headers.get("date")
            date_header = parsedate_to_datetime(date_header).astimezone(moscow_tz)
            formatted_date = date_header.strftime("%Y.%m.%d %H:%M:%S")
            print(f"status: {status_code}, server: {server}, url: {url}, content_type {content_type}, date_header: {formatted_date}")
            return resp
        except httpx.HTTPError as err:
            print(f'Error in {url} : {err}')

    return None

with httpx.Client(timeout=10.0, follow_redirects=True) as client:
    while True:
        response = check_fallback(client, URLS)
        print(response)
        # if response:
        #     print(f"Success {response.url}")
        # else:
        #     print(f"Error")

    time.sleep(60)

# data = res.json()
# origin_ip = data.get("origin")
# user_agent = data.get("headers", {}).get("User-Agent")

#print(res)

# conn = p.connect(db_name="site_req_data", host="", user="site_req_agent", password="", port="5432")

# cursor = conn.cursor



# conn.close()