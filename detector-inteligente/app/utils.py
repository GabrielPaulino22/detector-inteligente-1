def detect_ai_text(text):
    return {
        "percentage": 42,
        "highlights": [
            {"start": 0, "end": 20, "confidence": "alta"},
            {"start": 30, "end": 50, "confidence": "média"}
        ],
        "suggestions": [
            {
                "original": "Este artigo visa elucidar...",
                "rewrite": "Este estudo tem como objetivo esclarecer..."
            }
        ]
    }

def extract_text_from_pdf(path):
    return "Texto extraído do PDF (simulado)."

def generate_pdf_report():
    path = "/tmp/relatorio_detect_ai.pdf"
    with open(path, "w") as f:
        f.write("Relatório simulado.")
    return path
