
from llm_report_plugin.prompt_builder import BuildPrompt
from llm_report_plugin.llm_client import AnalyzeTelemetry
from llm_report_plugin.pdf_renderer import RenderPDF

def GenerateSecurityReport(
    telemetry_path="telemetry.json",
    output_pdf="security_assessment_report.pdf"
):
    prompt = BuildPrompt(telemetry_path)
    analysis = AnalyzeTelemetry(prompt)
    RenderPDF(analysis, output_pdf)
    print(f"[SAL] Report generated: {output_pdf}")
