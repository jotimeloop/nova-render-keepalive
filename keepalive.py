
import time
import random
import urllib.request
import urllib.error
from datetime import datetime

SERVER_URL = (
    "https://nova-pc-controller-backend.onrender.com/health/"
)

MIN_INTERVAL = 5 * 60
MAX_INTERVAL = 14 * 60
RETRY_DELAY = 15

def ping_server():
    while True:
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        try:
            request = urllib.request.Request(
                SERVER_URL,
                headers={"User-Agent": "NOVA-KeepAlive"}
            )

            with urllib.request.urlopen(
                request, timeout=120
            ) as response:

                if 200 <= response.status < 300:
                    print(
                        f"[{now}] SUCCESS "
                        f"HTTP {response.status}",
                        flush=True
                    )
                    return True

                print(f"[{now}] FAILED HTTP {response.status}",
                      flush=True)

        except urllib.error.HTTPError as e:
            print(f"[{now}] HTTP ERROR {e.code}", flush=True)

        except Exception as e:
            print(f"[{now}] CONNECTION ERROR {e}", flush=True)

        print(f"Retrying in {RETRY_DELAY} seconds...",
              flush=True)
        time.sleep(RETRY_DELAY)


print("NOVA KEEP-ALIVE STARTED", flush=True)

# Run for 5 hours 45 minutes per GitHub job
end_time = time.monotonic() + (4 * 3600 + 55 * 60)

while time.monotonic() < end_time:
    ping_server()

    interval = random.randint(
        MIN_INTERVAL, MAX_INTERVAL
    )

    print(
        f"Next ping in {interval // 60}m "
        f"{interval % 60}s",
        flush=True
    )

    remaining = end_time - time.monotonic()

    if remaining <= interval:
        break

    time.sleep(interval)

print("NOVA KEEP-ALIVE SESSION FINISHED", flush=True)
