import requests

HEADERS = {"User-Agent": "Internal-Security-Test-Bot/2.0 (authorized)"}

def SubmitForms(form, payloads, logger):
    for payload in payloads:
        r = requests.request(
            form["method"],
            form["action"],
            data=payload,
            headers=HEADERS,
            timeout=10
        )

        logger.Log("FORM_SUBMIT", {
            "url": form["action"],
            "status": r.status_code,
            "len": len(r.text)
        })
