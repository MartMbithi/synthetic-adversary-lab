import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

HEADERS = {"User-Agent": "Internal-Security-Test-Bot/2.0 (authorized)"}

def ScanForForms(url, logger):
    r = requests.get(url, headers=HEADERS, timeout=10)
    soup = BeautifulSoup(r.text, "html.parser")
    forms = []

    for form in soup.find_all("form"):
        inputs = []
        csrf = None

        for field in form.find_all("input"):
            name = field.get("name")
            ftype = field.get("type", "text")

            if "csrf" in (name or "").lower():
                csrf = name

            inputs.append({
                "name": name,
                "type": ftype,
                "required": field.has_attr("required")
            })

        forms.append({
            "action": urljoin(url, form.get("action")),
            "method": form.get("method", "post").lower(),
            "inputs": inputs,
            "csrf": csrf
        })

        logger.Log("FORM_DISCOVERED", {
            "action": form.get("action"),
            "csrf_detected": bool(csrf),
            "fields": len(inputs)
        })

    return forms
