import sys
from engine.scanner import ScanForForms
from engine.generator import GeneratePayloads
from engine.submitter import SubmitForms
from engine.rate_runner import RunRateScenario
from engine.telemetry import Logger
from engine.ui import Banner

def Run():
    Banner()
    env = input("Select environment [dev/staging/prod]: ").strip().lower()

    if env == "prod":
        confirm = input("PRODUCTION MODE. TYPE 'I AUTHORIZE' TO CONTINUE: ")
        if confirm != "I AUTHORIZE":
            print("ABORTED.")
            sys.exit(1)

    target_url = input("Enter target URL (authorized only): ").strip()
    logger = Logger(env)

    forms = ScanForForms(target_url, logger)
    for form in forms:
        payloads = GeneratePayloads(form)
        SubmitForms(form, payloads, logger)

    RunRateScenario(target_url, logger)

    logger.Flush()
    print(">> EXECUTION COMPLETE")
