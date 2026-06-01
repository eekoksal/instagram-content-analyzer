import pandas as pd
import json
from datetime import datetime
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch
import matplotlib.pyplot as plt
import matplotlib
matplotlib.rcParams['font.family'] = 'DejaVu Sans'

# JSON'u yükle
print("📂 JSON dosyası yükleniyor...")
with open('analysis_results.json', 'r', encoding='utf-8') as f:
    analysis = json.load(f)

print(f"✅ Analiz verileri yüklendi: {analysis['total_videos']} video")

# ============ EXCEL RAPORU ============
print("\n📊 Excel raporu oluşturuluyor...")

wb = Workbook()

# ===== SHEET 1: ÖZET =====
ws1 = wb.active
ws1.title = "Ozet"

# Başlık
ws1['A1'] = "INSTAGRAM İÇERİK ANALİZİ RAPORU"
ws1['A1'].font = Font(size=16, bold=True, color="FFFFFF")
ws1['A1'].fill = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid")
ws1.merge_cells('A1:D1')
ws1.row_dimensions[1].height = 25

# Tarih
ws1['A2'] = f"Analiz Tarihi: {analysis['analysis_date']}"
ws1.merge_cells('A2:D2')
ws1['A2'].font = Font(size=11)

ws1['A3'] = ""

# İstatistikler Başlığı
ws1['A4'] = "GENEL İSTATİSTİKLER"
ws1['A4'].font = Font(bold=True, size=12, color="FFFFFF")
ws1['A4'].fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
ws1.merge_cells('A4:B4')

row = 5
border = Border(
    left=Side(style='thin'),
    right=Side(style='thin'),
    top=Side(style='thin'),
    bottom=Side(style='thin')
)

stats = [
    ("Total Video", analysis['total_videos']),
    ("Total Görüntüleme", f"{int(analysis['total_views']):,}"),
    ("Total Etkileşim", f"{int(analysis['total_engagement']):,}"),
    ("Total Beğeni", f"{int(analysis['total_likes']):,}"),
    ("Total Yorum", f"{int(analysis['total_comments']):,}"),
    ("Total Paylaşım", f"{int(analysis['total_shares']):,}"),
]

for label, value in stats:
    ws1[f'A{row}'] = label
    ws1[f'B{row}'] = value
    ws1[f'A{row}'].font = Font(bold=True, size=11)
    ws1[f'B{row}'].font = Font(size=11)
    ws1[f'A{row}'].border = border
    ws1[f'B{row}'].border = border
    ws1[f'A{row}'].fill = PatternFill(start_color="E7E6E6", end_color="E7E6E6", fill_type="solid")
    row += 1

# Oranlar Başlığı
row += 1
ws1[f'A{row}'] = "ORTALAMA ORANLAR (%)"
ws1[f'A{row}'].font = Font(bold=True, size=12, color="FFFFFF")
ws1[f'A{row}'].fill = PatternFill(start_color="70AD47", end_color="70AD47", fill_type="solid")
ws1.merge_cells(f'A{row}:B{row}')

row += 1
rates = [
    ("Ortalama Engagement Rate", f"{analysis['avg_engagement_rate']:.2f}"),
    ("Ortalama Like Rate", f"{analysis['avg_likes_rate']:.2f}"),
    ("Ortalama Comment Rate", f"{analysis['avg_comments_rate']:.2f}"),
    ("Ortalama Share Rate", f"{analysis['avg_shares_rate']:.2f}"),
]

for label, value in rates:
    ws1[f'A{row}'] = label
    ws1[f'B{row}'] = value
    ws1[f'A{row}'].font = Font(bold=True, size=11)
    ws1[f'B{row}'].font = Font(size=11)
    ws1[f'A{row}'].border = border
    ws1[f'B{row}'].border = border
    ws1[f'A{row}'].fill = PatternFill(start_color="F2F2F2", end_color="F2F2F2", fill_type="solid")
    row += 1

ws1.column_dimensions['A'].width = 35
ws1.column_dimensions['B'].width = 25

# ===== SHEET 2: EN İYİ 5 VİDEO =====
ws2 = wb.create_sheet("En Iyi 5")

ws2['A1'] = "EN İYİ 5 VİDEO (Etkileşime Göre)"
ws2['A1'].font = Font(size=14, bold=True, color="FFFFFF")
ws2['A1'].fill = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid")
ws2.merge_cells('A1:G1')
ws2.row_dimensions[1].height = 20

# Başlıklar
headers = ["Sıra", "Açıklama", "Görüntüleme", "Beğeni", "Yorum", "Etkileşim", "Paylaşım"]
for col, header in enumerate(headers, 1):
    cell = ws2.cell(row=2, column=col)
    cell.value = header
    cell.font = Font(bold=True, color="FFFFFF", size=11)
    cell.fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
    cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    cell.border = border

# Veriler
for idx, video in enumerate(analysis['top_5_videos'], 1):
    row_num = idx + 2
    ws2[f'A{row_num}'] = idx
    ws2[f'B{row_num}'] = str(video['Aciklama'])[:100]
    ws2[f'C{row_num}'] = int(video['Gosterim'])
    ws2[f'D{row_num}'] = int(video['Begeni'])
    ws2[f'E{row_num}'] = int(video['Yorum'])
    ws2[f'F{row_num}'] = int(video['Etkilesim'])
    ws2[f'G{row_num}'] = int(video['Paylasma'])
    
    for col in range(1, 8):
        cell = ws2.cell(row=row_num, column=col)
        cell.border = border
        if col > 2:
            cell.alignment = Alignment(horizontal="center")

ws2.column_dimensions['A'].width = 8
ws2.column_dimensions['B'].width = 35
for col in ['C', 'D', 'E', 'F', 'G']:
    ws2.column_dimensions[col].width = 15

# ===== SHEET 3: EN KÖTÜ 5 VİDEO =====
ws3 = wb.create_sheet("En Kotu 5")

ws3['A1'] = "EN KÖTÜ 5 VİDEO (Etkileşime Göre)"
ws3['A1'].font = Font(size=14, bold=True, color="FFFFFF")
ws3['A1'].fill = PatternFill(start_color="C00000", end_color="C00000", fill_type="solid")
ws3.merge_cells('A1:G1')
ws3.row_dimensions[1].height = 20

# Başlıklar
for col, header in enumerate(headers, 1):
    cell = ws3.cell(row=2, column=col)
    cell.value = header
    cell.font = Font(bold=True, color="FFFFFF", size=11)
    cell.fill = PatternFill(start_color="C00000", end_color="C00000", fill_type="solid")
    cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    cell.border = border

# Veriler
for idx, video in enumerate(analysis['bottom_5_videos'], 1):
    row_num = idx + 2
    ws3[f'A{row_num}'] = idx
    ws3[f'B{row_num}'] = str(video['Aciklama'])[:100]
    ws3[f'C{row_num}'] = int(video['Gosterim'])
    ws3[f'D{row_num}'] = int(video['Begeni'])
    ws3[f'E{row_num}'] = int(video['Yorum'])
    ws3[f'F{row_num}'] = int(video['Etkilesim'])
    ws3[f'G{row_num}'] = int(video['Paylasma'])
    
    for col in range(1, 8):
        cell = ws3.cell(row=row_num, column=col)
        cell.border = border
        if col > 2:
            cell.alignment = Alignment(horizontal="center")

ws3.column_dimensions['A'].width = 8
ws3.column_dimensions['B'].width = 35
for col in ['C', 'D', 'E', 'F', 'G']:
    ws3.column_dimensions[col].width = 15

# Excel dosyasını kaydet
excel_file = 'Instagram_Raporu.xlsx'
wb.save(excel_file)
print(f"✅ Excel raporu kaydedildi: {excel_file}")

# ============ PDF RAPORU ============
print("📄 PDF raporu oluşturuluyor...")

pdf_filename = f"Instagram_Raporu_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
doc = SimpleDocTemplate(pdf_filename, pagesize=letter, topMargin=0.5*inch, bottomMargin=0.5*inch)
story = []
styles = getSampleStyleSheet()

# Başlık
title_style = ParagraphStyle(
    'CustomTitle',
    parent=styles['Heading1'],
    fontSize=20,
    textColor=colors.HexColor('#1F4E78'),
    spaceAfter=20,
    alignment=1,
    fontName='Helvetica-Bold'
)
story.append(Paragraph("Instagram Icerigi Analiz Raporu", title_style))
story.append(Spacer(1, 0.2*inch))

# Analiz Tarihi
date_text = f"<b>Analiz Tarihi:</b> {analysis['analysis_date']}"
story.append(Paragraph(date_text, styles['Normal']))
story.append(Spacer(1, 0.2*inch))

# Genel İstatistikler
story.append(Paragraph("<b>GENEL ISTATISTIKLER</b>", styles['Heading2']))
story.append(Spacer(1, 0.1*inch))

stats_data = [
    ['Metrik', 'Deger'],
    ['Total Video', str(analysis['total_videos'])],
    ['Total Goruntuleme', f"{int(analysis['total_views']):,}"],
    ['Total Etkilesim', f"{int(analysis['total_engagement']):,}"],
    ['Total Begeni', f"{int(analysis['total_likes']):,}"],
    ['Total Yorum', f"{int(analysis['total_comments']):,}"],
    ['Total Paylasim', f"{int(analysis['total_shares']):,}"],
]

stats_table = Table(stats_data, colWidths=[3*inch, 2*inch])
stats_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1F4E78')),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
    ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
    ('FONTSIZE', (0, 0), (-1, 0), 11),
    ('BOTTOMPADDING', (0, 0), (-1, 0), 10),
    ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#F0F0F0')),
    ('GRID', (0, 0), (-1, -1), 1, colors.black),
    ('FONTSIZE', (0, 1), (-1, -1), 10),
]))

story.append(stats_table)
story.append(Spacer(1, 0.3*inch))

# Ortalama Oranlar
story.append(Paragraph("<b>ORTALAMA ORANLAR (%)</b>", styles['Heading2']))
story.append(Spacer(1, 0.1*inch))

rates_data = [
    ['Oran', 'Yuzde'],
    ['Engagement Rate', f"{analysis['avg_engagement_rate']:.2f}%"],
    ['Like Rate', f"{analysis['avg_likes_rate']:.2f}%"],
    ['Comment Rate', f"{analysis['avg_comments_rate']:.2f}%"],
    ['Share Rate', f"{analysis['avg_shares_rate']:.2f}%"],
]

rates_table = Table(rates_data, colWidths=[3*inch, 2*inch])
rates_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#70AD47')),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
    ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
    ('FONTSIZE', (0, 0), (-1, 0), 11),
    ('BOTTOMPADDING', (0, 0), (-1, 0), 10),
    ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#F0F0F0')),
    ('GRID', (0, 0), (-1, -1), 1, colors.black),
    ('FONTSIZE', (0, 1), (-1, -1), 10),
]))

story.append(rates_table)
story.append(PageBreak())

# En İyi 5 Video
story.append(Paragraph("<b>EN IYI 5 VIDEO (Etkilesime Gore)</b>", styles['Heading2']))
story.append(Spacer(1, 0.2*inch))

top_videos_data = [['No', 'Aciklama', 'Etkilesim', 'Goruntuleme']]
for idx, video in enumerate(analysis['top_5_videos'], 1):
    desc = video['Aciklama'][:60] + "..." if len(video['Aciklama']) > 60 else video['Aciklama']
    top_videos_data.append([
        str(idx),
        desc,
        f"{int(video['Etkilesim']):,}",
        f"{int(video['Gosterim']):,}"
    ])

top_table = Table(top_videos_data, colWidths=[0.5*inch, 3*inch, 1.5*inch, 1.5*inch])
top_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#4472C4')),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
    ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
    ('ALIGN', (2, 0), (3, -1), 'CENTER'),
    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
    ('FONTSIZE', (0, 0), (-1, 0), 10),
    ('BOTTOMPADDING', (0, 0), (-1, 0), 10),
    ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#E7F0F7')),
    ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#999999')),
    ('FONTSIZE', (0, 1), (-1, -1), 9),
    ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
]))

story.append(top_table)
story.append(Spacer(1, 0.3*inch))

# En Kötü 5 Video
story.append(Paragraph("<b>EN KOTU 5 VIDEO (Etkilesime Gore)</b>", styles['Heading2']))
story.append(Spacer(1, 0.2*inch))

bottom_videos_data = [['No', 'Aciklama', 'Etkilesim', 'Goruntuleme']]
for idx, video in enumerate(analysis['bottom_5_videos'], 1):
    desc = video['Aciklama'][:60] + "..." if len(video['Aciklama']) > 60 else video['Aciklama']
    bottom_videos_data.append([
        str(idx),
        desc,
        f"{int(video['Etkilesim']):,}",
        f"{int(video['Gosterim']):,}"
    ])

bottom_table = Table(bottom_videos_data, colWidths=[0.5*inch, 3*inch, 1.5*inch, 1.5*inch])
bottom_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#C00000')),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
    ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
    ('ALIGN', (2, 0), (3, -1), 'CENTER'),
    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
    ('FONTSIZE', (0, 0), (-1, 0), 10),
    ('BOTTOMPADDING', (0, 0), (-1, 0), 10),
    ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#FBE5E6')),
    ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#999999')),
    ('FONTSIZE', (0, 1), (-1, -1), 9),
    ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
]))

story.append(bottom_table)

# PDF oluştur
doc.build(story)
print(f"✅ PDF raporu kaydedildi: {pdf_filename}")

# ============ GRAFIKLER ============
print("📈 Grafikler oluşturuluyor...")

# Grafik 1: Pasta Grafik - Etkileşim Türleri
fig, ax = plt.subplots(figsize=(10, 6))
sizes = [
    analysis['total_likes'],
    analysis['total_comments'],
    analysis['total_shares']
]
labels = ['Begeni', 'Yorum', 'Paylasim']
colors_pie = ['#FF6B6B', '#4ECDC4', '#45B7D1']
explode = (0.05, 0, 0)

ax.pie(sizes, labels=labels, colors=colors_pie, autopct='%1.1f%%', startangle=90, explode=explode)
ax.set_title('Etkilesim Turleri Dagilimi', fontsize=14, fontweight='bold', pad=20)
plt.tight_layout()
plt.savefig('etkilesim_dagitimi.png', dpi=300, bbox_inches='tight')
print("✅ Grafik kaydedildi: etkilesim_dagitimi.png")
plt.close()

# Grafik 2: Bar Grafik - Oranlar
fig, ax = plt.subplots(figsize=(10, 6))
metrics = ['Engagement\nRate', 'Like\nRate', 'Comment\nRate', 'Share\nRate']
values = [
    analysis['avg_engagement_rate'],
    analysis['avg_likes_rate'],
    analysis['avg_comments_rate'],
    analysis['avg_shares_rate']
]
colors_bar = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4']

bars = ax.bar(metrics, values, color=colors_bar, edgecolor='black', linewidth=1.5)
ax.set_ylabel('Yuzde (%)', fontsize=12, fontweight='bold')
ax.set_title('Ortalama Etkilesim Oranlari', fontsize=14, fontweight='bold', pad=20)
ax.set_ylim(0, max(values) * 1.3)

for bar, v in zip(bars, values):
    height = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2., height,
            f'%{v:.2f}',
            ha='center', va='bottom', fontweight='bold', fontsize=11)

plt.tight_layout()
plt.savefig('oranlar_grafik.png', dpi=300, bbox_inches='tight')
print("✅ Grafik kaydedildi: oranlar_grafik.png")
plt.close()

# Grafik 3: Top 5 Bar Chart
fig, ax = plt.subplots(figsize=(12, 6))
top_labels = [f"Video {i+1}" for i in range(5)]
top_engagement = [int(video['Etkilesim']) for video in analysis['top_5_videos']]
top_views = [int(video['Gosterim']) for video in analysis['top_5_videos']]

x = range(len(top_labels))
width = 0.35

bars1 = ax.bar([i - width/2 for i in x], top_views, width, label='Goruntuleme', color='#4472C4')
bars2 = ax.bar([i + width/2 for i in x], top_engagement, width, label='Etkilesim', color='#70AD47')

ax.set_xlabel('Videolar', fontsize=12, fontweight='bold')
ax.set_ylabel('Sayi', fontsize=12, fontweight='bold')
ax.set_title('En Iyi 5 Video - Goruntuleme vs Etkilesim', fontsize=14, fontweight='bold', pad=20)
ax.set_xticks(x)
ax.set_xticklabels(top_labels)
ax.legend(fontsize=11)
ax.grid(axis='y', alpha=0.3)

plt.tight_layout()
plt.savefig('top5_videos_grafik.png', dpi=300, bbox_inches='tight')
print("✅ Grafik kaydedildi: top5_videos_grafik.png")
plt.close()

print("\n" + "="*80)
print("✅ TÜM RAPORLAR BAŞARIYLA OLUŞTURULDU!")
print("="*80)
print("\n📁 Oluşturulan Dosyalar:")
print(f"  1. {excel_file} - Excel raporu (3 sayfa)")
print(f"  2. {pdf_filename} - PDF raporu")
print("  3. etkilesim_dagitimi.png - Pasta grafik")
print("  4. oranlar_grafik.png - Bar grafik")
print("  5. top5_videos_grafik.png - En iyi 5 video")
print("\n🎉 Analiz tamamlandi!")
print("="*80)
