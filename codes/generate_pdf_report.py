from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.colors import HexColor, white, black
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
from reportlab.lib.units import inch
from reportlab.lib import colors
import datetime

# Colors
GREEN = HexColor('#2ecc71')
DARK = HexColor('#1a1a2e')
RED = HexColor('#e74c3c')
ORANGE = HexColor('#f39c12')
BLUE = HexColor('#3498db')
LIGHT_GRAY = HexColor('#f8f9fa')
MID_GRAY = HexColor('#6c757d')

doc = SimpleDocTemplate(
    "/root/gophish/Phishing_Simulation_Report_Internee.pdf",
    pagesize=A4,
    rightMargin=50,
    leftMargin=50,
    topMargin=50,
    bottomMargin=50
)

styles = getSampleStyleSheet()
story = []

# Custom Styles
title_style = ParagraphStyle(
    'CustomTitle',
    parent=styles['Title'],
    fontSize=26,
    textColor=white,
    spaceAfter=6,
    fontName='Helvetica-Bold',
    alignment=1
)

subtitle_style = ParagraphStyle(
    'Subtitle',
    parent=styles['Normal'],
    fontSize=12,
    textColor=HexColor('#cccccc'),
    alignment=1,
    spaceAfter=4
)

section_style = ParagraphStyle(
    'Section',
    parent=styles['Heading1'],
    fontSize=14,
    textColor=white,
    fontName='Helvetica-Bold',
    spaceBefore=15,
    spaceAfter=8,
    backColor=DARK,
    borderPad=8,
    leftIndent=-10,
    rightIndent=-10,
)

body_style = ParagraphStyle(
    'Body',
    parent=styles['Normal'],
    fontSize=10,
    textColor=HexColor('#333333'),
    spaceAfter=6,
    leading=16
)

bold_style = ParagraphStyle(
    'Bold',
    parent=styles['Normal'],
    fontSize=10,
    textColor=DARK,
    fontName='Helvetica-Bold',
    spaceAfter=4
)

# ─── HEADER BLOCK ───
header_data = [[
    Paragraph("PHISHING SIMULATION REPORT", title_style),
]]
header_table = Table(header_data, colWidths=[500])
header_table.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,-1), DARK),
    ('ALIGN', (0,0), (-1,-1), 'CENTER'),
    ('TOPPADDING', (0,0), (-1,-1), 25),
    ('BOTTOMPADDING', (0,0), (-1,-1), 10),
    ('ROUNDEDCORNERS', [8,8,8,8]),
]))
story.append(header_table)
story.append(Spacer(1, 6))

# Sub header
sub_data = [[
    Paragraph("Security Awareness Training Campaign — Internee.pk", subtitle_style),
]]
sub_table = Table(sub_data, colWidths=[500])
sub_table.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,-1), HexColor('#16213e')),
    ('ALIGN', (0,0), (-1,-1), 'CENTER'),
    ('TOPPADDING', (0,0), (-1,-1), 8),
    ('BOTTOMPADDING', (0,0), (-1,-1), 8),
]))
story.append(sub_table)
story.append(Spacer(1, 20))

# ─── META INFO ───
meta = [
    ['Campaign:', 'Internee-Phishing-Awareness-2025'],
    ['Date:', datetime.datetime.now().strftime('%B %d, %Y')],
    ['Conducted by:', 'Talha Imran'],
    ['Tool Used:', 'GoPhish v0.12.1 + MailHog SMTP'],
    ['Target:', 'Internee.pk Employees (Simulated)'],
    ['Classification:', 'CONFIDENTIAL — Internal Use Only'],
]
meta_table = Table(meta, colWidths=[150, 340])
meta_table.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (0,-1), LIGHT_GRAY),
    ('FONTNAME', (0,0), (0,-1), 'Helvetica-Bold'),
    ('FONTSIZE', (0,0), (-1,-1), 10),
    ('TEXTCOLOR', (0,0), (0,-1), DARK),
    ('TEXTCOLOR', (1,0), (1,-1), HexColor('#333333')),
    ('GRID', (0,0), (-1,-1), 0.5, HexColor('#dddddd')),
    ('ROWBACKGROUNDS', (0,0), (-1,-1), [white, LIGHT_GRAY]),
    ('TOPPADDING', (0,0), (-1,-1), 8),
    ('BOTTOMPADDING', (0,0), (-1,-1), 8),
    ('LEFTPADDING', (0,0), (-1,-1), 12),
]))
story.append(meta_table)
story.append(Spacer(1, 20))

# ─── SECTION 1: OBJECTIVE ───
story.append(Table([[Paragraph(" 1. OBJECTIVE", ParagraphStyle('s', parent=styles['Normal'],
    fontSize=13, textColor=white, fontName='Helvetica-Bold', leftIndent=5))]], 
    colWidths=[500], style=[('BACKGROUND',(0,0),(-1,-1),DARK),
    ('TOPPADDING',(0,0),(-1,-1),10),('BOTTOMPADDING',(0,0),(-1,-1),10)]))
story.append(Spacer(1, 10))

story.append(Paragraph(
    "To educate Internee.pk employees about phishing threats by conducting a controlled "
    "simulation using GoPhish. The campaign measured employee security awareness and "
    "identified vulnerabilities in human-layer defenses.",
    body_style
))
story.append(Spacer(1, 15))

# ─── SECTION 2: CAMPAIGN STATS ───
story.append(Table([[Paragraph(" 2. CAMPAIGN STATISTICS", ParagraphStyle('s', parent=styles['Normal'],
    fontSize=13, textColor=white, fontName='Helvetica-Bold', leftIndent=5))]], 
    colWidths=[500], style=[('BACKGROUND',(0,0),(-1,-1),DARK),
    ('TOPPADDING',(0,0),(-1,-1),10),('BOTTOMPADDING',(0,0),(-1,-1),10)]))
story.append(Spacer(1, 10))

# Stats cards
stats = [
    ['EMAILS SENT', 'EMAILS OPENED', 'LINKS CLICKED', 'CREDS SUBMITTED'],
    ['5', '4 (80%)', '3 (60%)', '1 (20%)'],
]
stats_table = Table(stats, colWidths=[120, 130, 130, 120])
stats_table.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), HexColor('#2c3e50')),
    ('TEXTCOLOR', (0,0), (-1,0), white),
    ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
    ('FONTSIZE', (0,0), (-1,0), 9),
    ('ALIGN', (0,0), (-1,-1), 'CENTER'),
    ('BACKGROUND', (0,1), (0,1), HexColor('#3498db')),
    ('BACKGROUND', (1,1), (1,1), ORANGE),
    ('BACKGROUND', (2,1), (2,1), RED),
    ('BACKGROUND', (3,1), (3,1), HexColor('#8e44ad')),
    ('TEXTCOLOR', (0,1), (-1,1), white),
    ('FONTNAME', (0,1), (-1,1), 'Helvetica-Bold'),
    ('FONTSIZE', (0,1), (-1,1), 20),
    ('TOPPADDING', (0,0), (-1,-1), 12),
    ('BOTTOMPADDING', (0,0), (-1,-1), 12),
    ('GRID', (0,0), (-1,-1), 1, white),
]))
story.append(stats_table)
story.append(Spacer(1, 8))

# Risk badge
risk_data = [['OVERALL RISK LEVEL:   CRITICAL — Immediate Training Required']]
risk_table = Table(risk_data, colWidths=[500])
risk_table.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,-1), RED),
    ('TEXTCOLOR', (0,0), (-1,-1), white),
    ('FONTNAME', (0,0), (-1,-1), 'Helvetica-Bold'),
    ('FONTSIZE', (0,0), (-1,-1), 12),
    ('ALIGN', (0,0), (-1,-1), 'CENTER'),
    ('TOPPADDING', (0,0), (-1,-1), 10),
    ('BOTTOMPADDING', (0,0), (-1,-1), 10),
]))
story.append(risk_table)
story.append(Spacer(1, 20))

# ─── SECTION 3: INDIVIDUAL RESULTS ───
story.append(Table([[Paragraph(" 3. INDIVIDUAL RESULTS", ParagraphStyle('s', parent=styles['Normal'],
    fontSize=13, textColor=white, fontName='Helvetica-Bold', leftIndent=5))]], 
    colWidths=[500], style=[('BACKGROUND',(0,0),(-1,-1),DARK),
    ('TOPPADDING',(0,0),(-1,-1),10),('BOTTOMPADDING',(0,0),(-1,-1),10)]))
story.append(Spacer(1, 10))

results = [
    ['Name', 'Department', 'Opened', 'Clicked', 'Submitted'],
    ['Ahmed Khan',  'Development', 'YES', 'YES', 'YES'],
    ['Sara Ali',    'Management',  'YES', 'YES', 'NO'],
    ['Usman Raza',  'Design',      'YES', 'NO',  'NO'],
    ['Fatima Shah', 'HR',          'NO',  'NO',  'NO'],
    ['Bilal Ahmed', 'Intern',      'YES', 'YES', 'NO'],
]

results_table = Table(results, colWidths=[130, 120, 80, 80, 90])
results_table.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), HexColor('#2c3e50')),
    ('TEXTCOLOR', (0,0), (-1,0), white),
    ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
    ('FONTSIZE', (0,0), (-1,-1), 10),
    ('ALIGN', (0,0), (-1,-1), 'CENTER'),
    ('ALIGN', (0,0), (1,-1), 'LEFT'),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [white, LIGHT_GRAY]),
    ('GRID', (0,0), (-1,-1), 0.5, HexColor('#cccccc')),
    ('TOPPADDING', (0,0), (-1,-1), 9),
    ('BOTTOMPADDING', (0,0), (-1,-1), 9),
    ('LEFTPADDING', (0,0), (-1,-1), 10),
    # Color YES cells
    ('TEXTCOLOR', (2,1), (2,1), ORANGE),  # Ahmed opened
    ('TEXTCOLOR', (3,1), (3,1), RED),      # Ahmed clicked
    ('TEXTCOLOR', (4,1), (4,1), RED),      # Ahmed submitted
    ('FONTNAME', (2,1), (4,1), 'Helvetica-Bold'),
    ('TEXTCOLOR', (2,2), (2,2), ORANGE),
    ('TEXTCOLOR', (3,2), (3,2), RED),
    ('FONTNAME', (2,2), (3,2), 'Helvetica-Bold'),
    ('TEXTCOLOR', (2,3), (2,3), ORANGE),
    ('FONTNAME', (2,3), (2,3), 'Helvetica-Bold'),
    ('TEXTCOLOR', (2,5), (2,5), ORANGE),
    ('TEXTCOLOR', (3,5), (3,5), RED),
    ('FONTNAME', (2,5), (3,5), 'Helvetica-Bold'),
    ('TEXTCOLOR', (4,4), (4,4), GREEN),  # Fatima safe
    ('TEXTCOLOR', (3,4), (3,4), GREEN),
    ('TEXTCOLOR', (2,4), (2,4), GREEN),
]))
story.append(results_table)
story.append(Spacer(1, 20))

# ─── SECTION 4: RED FLAGS ───
story.append(Table([[Paragraph(" 4. PHISHING RED FLAGS USED", ParagraphStyle('s', parent=styles['Normal'],
    fontSize=13, textColor=white, fontName='Helvetica-Bold', leftIndent=5))]], 
    colWidths=[500], style=[('BACKGROUND',(0,0),(-1,-1),DARK),
    ('TOPPADDING',(0,0),(-1,-1),10),('BOTTOMPADDING',(0,0),(-1,-1),10)]))
story.append(Spacer(1, 10))

flags = [
    "Urgent language — '[URGENT] Immediate Action Required' in subject line",
    "Sender domain mismatch — email from internee-training.com not internee.pk",
    "Fear tactics — threatening account suspension within 24 hours",
    "Generic greeting combined with urgency to bypass critical thinking",
    "Suspicious login page URL — not the official internee.pk domain",
    "Request for credentials via email link — classic credential harvesting",
]
for i, flag in enumerate(flags, 1):
    story.append(Paragraph(f"  {i}.  {flag}", body_style))
story.append(Spacer(1, 20))

# ─── SECTION 5: RECOMMENDATIONS ───
story.append(Table([[Paragraph(" 5. RECOMMENDATIONS", ParagraphStyle('s', parent=styles['Normal'],
    fontSize=13, textColor=white, fontName='Helvetica-Bold', leftIndent=5))]], 
    colWidths=[500], style=[('BACKGROUND',(0,0),(-1,-1),DARK),
    ('TOPPADDING',(0,0),(-1,-1),10),('BOTTOMPADDING',(0,0),(-1,-1),10)]))
story.append(Spacer(1, 10))

recs = [
    ['#', 'Recommendation', 'Priority'],
    ['1', 'Conduct monthly phishing awareness training for all staff', 'CRITICAL'],
    ['2', 'Implement SPF, DKIM, DMARC email authentication', 'HIGH'],
    ['3', 'Enable MFA on all employee accounts immediately', 'CRITICAL'],
    ['4', 'Deploy enterprise email filtering solution', 'HIGH'],
    ['5', 'Create clear phishing incident reporting procedures', 'MEDIUM'],
    ['6', 'Reward employees who correctly identify phishing', 'MEDIUM'],
]
recs_table = Table(recs, colWidths=[30, 360, 110])
recs_table.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), HexColor('#2c3e50')),
    ('TEXTCOLOR', (0,0), (-1,0), white),
    ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
    ('FONTSIZE', (0,0), (-1,-1), 10),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [white, LIGHT_GRAY]),
    ('GRID', (0,0), (-1,-1), 0.5, HexColor('#cccccc')),
    ('ALIGN', (0,0), (0,-1), 'CENTER'),
    ('ALIGN', (2,0), (2,-1), 'CENTER'),
    ('TOPPADDING', (0,0), (-1,-1), 8),
    ('BOTTOMPADDING', (0,0), (-1,-1), 8),
    ('LEFTPADDING', (0,0), (-1,-1), 10),
    ('TEXTCOLOR', (2,1), (2,1), RED),
    ('TEXTCOLOR', (2,2), (2,2), ORANGE),
    ('TEXTCOLOR', (2,3), (2,3), RED),
    ('TEXTCOLOR', (2,4), (2,4), ORANGE),
    ('TEXTCOLOR', (2,5), (2,5), BLUE),
    ('TEXTCOLOR', (2,6), (2,6), BLUE),
    ('FONTNAME', (2,1), (2,-1), 'Helvetica-Bold'),
]))
story.append(recs_table)
story.append(Spacer(1, 20))

# ─── SECTION 6: CONCLUSION ───
story.append(Table([[Paragraph(" 6. CONCLUSION", ParagraphStyle('s', parent=styles['Normal'],
    fontSize=13, textColor=white, fontName='Helvetica-Bold', leftIndent=5))]], 
    colWidths=[500], style=[('BACKGROUND',(0,0),(-1,-1),DARK),
    ('TOPPADDING',(0,0),(-1,-1),10),('BOTTOMPADDING',(0,0),(-1,-1),10)]))
story.append(Spacer(1, 10))

story.append(Paragraph(
    "The phishing simulation revealed a 60% click rate and 20% credential submission rate, "
    "indicating significant vulnerability to social engineering attacks. Three out of five "
    "simulated employees clicked the malicious link, and one submitted credentials to the "
    "fake login page. Immediate security awareness training is strongly recommended. "
    "The HR and Design departments showed partial resistance, while Development and Intern "
    "roles require focused training sessions.",
    body_style
))
story.append(Spacer(1, 20))

# ─── FOOTER ───
footer_data = [[
    Paragraph(
        f"Internee.pk Cybersecurity Internship  |  Talha Imran  |  "
        f"Generated: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M')}  |  CONFIDENTIAL",
        ParagraphStyle('footer', parent=styles['Normal'],
            fontSize=9, textColor=white, alignment=1)
    )
]]
footer_table = Table(footer_data, colWidths=[500])
footer_table.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,-1), DARK),
    ('TOPPADDING', (0,0), (-1,-1), 12),
    ('BOTTOMPADDING', (0,0), (-1,-1), 12),
]))
story.append(footer_table)

# BUILD
doc.build(story)
print("[+] PDF generated successfully!")
print("[+] Location: /root/gophish/Phishing_Simulation_Report_Internee.pdf")
