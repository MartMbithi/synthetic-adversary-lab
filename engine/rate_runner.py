import time, requests

HEADERS = {"User-Agent": "Internal-Security-Test-Bot/2.0 (authorized)"}

def RunRateScenario(url, logger):
    for i in range(10):
        r = requests.get(url, headers=HEADERS)
        logger.Log("RATE_TEST", {"iteration": i, "status": r.status_code})
        time.sleep(0.2)
