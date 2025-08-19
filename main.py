import os
import pandas as pd
from PyPDF2 import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor
from io import BytesIO

# Arquivos
modelo_pdf = "Participação.pdf"
csv_participantes = "PresidentePrudenteOpen2025-registration.csv"

# Criar pasta de saída se não existir
output_dir = "output"
os.makedirs(output_dir, exist_ok=True)

# Carregar lista de participantes
df = pd.read_csv(csv_participantes)

for status, nome in zip(df["Status"], df["Name"]):
    if status == "a":
        # Criar camada de texto temporária
        packet = BytesIO()
        can = canvas.Canvas(packet, pagesize=landscape(A4))  # <-- corrigido para paisagem
        
        # Definir fonte e posição do nome
        can.setFillColor(HexColor("#000000"))
        can.setFont("Times-Italic", 28)
        can.drawCentredString(155*mm, 110*mm, nome)
        can.save()
        
        # Voltar para o início do buffer
        packet.seek(0)
        
        # Ler camada de texto e modelo
        new_pdf = PdfReader(packet)
        existing_pdf = PdfReader(open(modelo_pdf, "rb"))
        output = PdfWriter()
        
        # Mesclar texto no certificado
        page = existing_pdf.pages[0]
        page.merge_page(new_pdf.pages[0])
        output.add_page(page)
        
        # Salvar certificado individual na pasta ./output
        output_path = os.path.join(output_dir, f"certificado_{nome}.pdf")
        with open(output_path, "wb") as f:
            output.write(f)
