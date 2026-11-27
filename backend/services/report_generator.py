import os
from html import escape
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image as RLImage, HRFlowable
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

def _pdf_text(value):
    """Escape dynamic text and normalize unsupported Unicode punctuation."""
    normalized = str(value if value is not None else "").translate({
        0x2010: "-", 0x2011: "-", 0x2012: "-", 0x2013: "-", 0x2014: "-", 0x2212: "-"
    })
    return escape(normalized)

def generate_pdf_report(analysis_data, original_img_path, gradcam_img_path, output_pdf_path):
    """
    Generates a high-quality agronomic diagnostic PDF report,
    including comprehensive treatment guidelines, FRAC/IRAC resistance codes,
    safety intervals, scientific citations, and statutory pesticide safety disclaimers.
    """
    doc = SimpleDocTemplate(
        output_pdf_path,
        pagesize=letter,
        rightMargin=36,
        leftMargin=36,
        topMargin=36,
        bottomMargin=36
    )

    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=18,
        leading=22,
        textColor=colors.HexColor('#172333')
    )
    
    subtitle_style = ParagraphStyle(
        'DocSubTitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=12,
        textColor=colors.HexColor('#64748B')
    )

    section_style = ParagraphStyle(
        'SectionHeader',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=11,
        leading=15,
        textColor=colors.HexColor('#172333'),
        spaceBefore=8,
        spaceAfter=5
    )

    body_style = ParagraphStyle(
        'Body',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=12,
        textColor=colors.HexColor('#1E293B')
    )

    source_style = ParagraphStyle(
        'SourceStyle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8,
        leading=11,
        textColor=colors.HexColor('#0F172A')
    )

    disclaimer_style = ParagraphStyle(
        'Disclaimer',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=7.2,
        leading=10,
        textColor=colors.HexColor('#64748B')
    )

    story = []

    # 1. Header Banner
    story.append(Paragraph("LeafCare AI - Plant Pathology Decision-Support Report", title_style))
    story.append(Paragraph("An explainable plant-disease screening and educational decision-support system for tomato, potato, and bell pepper — not a laboratory diagnosis or automatic pesticide prescription.", subtitle_style))
    story.append(Spacer(1, 8))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor('#FF9D9D'), spaceAfter=12))

    # 2. Key Diagnostic Summary Table
    diag_summary = [
        [Paragraph("<b>Crop:</b>", body_style), Paragraph(_pdf_text(analysis_data.get('crop')), body_style),
         Paragraph("<b>Date of Analysis:</b>", body_style), Paragraph(_pdf_text(analysis_data.get('date', 'Current Session')), body_style)],
        [Paragraph("<b>Pathology/Disease:</b>", body_style), Paragraph(f"<b>{_pdf_text(analysis_data.get('disease'))}</b>", body_style),
         Paragraph("<b>Scientific Name:</b>", body_style), Paragraph(f"<i>{_pdf_text(analysis_data.get('scientific_name', 'N/A'))}</i>", body_style)],
        [Paragraph("<b>Model Confidence:</b>", body_style), Paragraph(_pdf_text(analysis_data.get('confidence')), body_style),
         Paragraph("<b>Assessed Severity:</b>", body_style), Paragraph(f"<font color='#D96024'><b>{_pdf_text(analysis_data.get('severity_level'))} ({_pdf_text(analysis_data.get('severity_pct'))}%)</b></font>", body_style)]
    ]
    
    summary_table = Table(diag_summary, colWidths=[130, 140, 130, 140])
    summary_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#FAF8F5')),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor('#E5E1D8')),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor('#EDE8E0')),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
    ]))
    story.append(summary_table)
    story.append(Spacer(1, 10))

    # 3. Visual Diagnosis & Explainability (Original + Grad-CAM)
    story.append(Paragraph("Diagnostic Visualizations", section_style))
    
    img_row = []
    if original_img_path and os.path.exists(original_img_path):
        img_row.append(RLImage(original_img_path, width=220, height=160))
    else:
        img_row.append(Paragraph("Original Leaf Image", body_style))

    if gradcam_img_path and os.path.exists(gradcam_img_path):
        img_row.append(RLImage(gradcam_img_path, width=220, height=160))
    else:
        img_row.append(Paragraph("Grad-CAM Map", body_style))

    img_table = Table([[img_row[0], img_row[1]], 
                       [Paragraph("<b>Figure 1:</b> Uploaded Specimen", body_style),
                        Paragraph("<b>Figure 2:</b> Grad-CAM Activation Heatmap", body_style)]],
                      colWidths=[270, 270])
    img_table.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
    ]))
    story.append(img_table)
    story.append(Spacer(1, 10))

    # 4. Severity & Lesion Metrics
    story.append(Paragraph("Severity & Foliar Damage Estimation", section_style))
    sev_desc = analysis_data.get('severity_description', 'Lesion surface estimation.')
    story.append(Paragraph(f"<b>Lesion Area:</b> {_pdf_text(analysis_data.get('severity_pct'))}% leaf area affected. <b>Status:</b> {_pdf_text(analysis_data.get('severity_level'))}. {_pdf_text(sev_desc)}", body_style))
    story.append(Paragraph("<i>Note: Experimental colour-based symptom-area estimate; not a validated disease severity measurement. Do not use solely to escalate pesticide toxicity.</i>", disclaimer_style))
    story.append(Spacer(1, 8))

    # 5. Treatment Protocol Table
    story.append(Paragraph("Integrated Pest Management (IPM) & Treatment Guidance", section_style))
    treatment_origin = analysis_data.get('treatment_origin', '')
    if treatment_origin:
        story.append(Paragraph(f"<b>Treatment status:</b> {_pdf_text(treatment_origin)}", body_style))
        story.append(Spacer(1, 3))
    story.append(Paragraph(
        "Cultural and preventive sanitation measures are primary. Chemical treatments are options requiring local label and registration verification.",
        body_style
    ))
    story.append(Spacer(1, 4))
    
    treatment_rows = [
        [Paragraph("<b>Recommended Solution:</b>", body_style), Paragraph(_pdf_text(analysis_data.get('solution')), body_style)],
        [Paragraph("<b>Application Method:</b>", body_style), Paragraph(_pdf_text(analysis_data.get('method')), body_style)],
        [Paragraph("<b>Prescribed Dosage:</b>", body_style), Paragraph(_pdf_text(analysis_data.get('dosage')), body_style)],
        [Paragraph("<b>Application Frequency:</b>", body_style), Paragraph(_pdf_text(analysis_data.get('frequency')), body_style)],
    ]
    if analysis_data.get('resistance_group'):
        treatment_rows.append([
            Paragraph("<b>Resistance Group:</b>", body_style),
            Paragraph(_pdf_text(analysis_data.get('resistance_group')), body_style)
        ])
    if analysis_data.get('pre_harvest_interval_days') is not None:
        treatment_rows.append([
            Paragraph("<b>Safety Intervals:</b>", body_style),
            Paragraph(f"Pre-Harvest Interval (PHI): {_pdf_text(analysis_data.get('pre_harvest_interval_days'))} days | Re-Entry Interval (REI): {_pdf_text(analysis_data.get('re_entry_interval_hours', 24))} hours", body_style)
        ])
    if analysis_data.get('registration_status'):
        treatment_rows.append([
            Paragraph("<b>Registration Status:</b>", body_style),
            Paragraph(_pdf_text(analysis_data.get('registration_status')), body_style)
        ])
    if analysis_data.get('supporting_source'):
        treatment_rows.append([
            Paragraph("<b>Supporting IPM Source:</b>", body_style),
            Paragraph(_pdf_text(analysis_data.get('supporting_source')), body_style)
        ])
    
    t_table = Table(treatment_rows, colWidths=[140, 400])
    t_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (0,-1), colors.HexColor('#F4F1EA')),
        ('BACKGROUND', (1,0), (1,-1), colors.HexColor('#FFFFFF')),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor('#E2DDD5')),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor('#EDE8E0')),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_table)
    story.append(Spacer(1, 8))

    # Cultural & Preventative Measures
    measures = analysis_data.get('measures', [])
    if measures:
        story.append(Paragraph("<b>Cultural, Sanitation &amp; Preventive Measures:</b>", body_style))
        for m in measures:
            story.append(Paragraph(f"- {_pdf_text(m)}", body_style))
        story.append(Spacer(1, 8))

    # 6. Scientific Sources & Institutional References
    story.append(Paragraph("Authoritative Sources & Institutional Citations", section_style))
    sources = analysis_data.get('sources', [])
    if sources:
        source_data = []
        for s in sources[:2]:
            name = s.get('name', 'Agricultural Advisory') if isinstance(s, dict) else str(s)
            url = s.get('url', '') if isinstance(s, dict) else ''
            source_type = s.get('type', 'Agricultural reference') if isinstance(s, dict) else 'Agricultural reference'
            avail = s.get('availability', '') if isinstance(s, dict) else ''
            avail_str = f" · Status: {avail}" if avail else ""
            source_data.append([
                Paragraph(f"<b>{_pdf_text(name)}</b><br/><font color='#64748B'>{_pdf_text(source_type)}{_pdf_text(avail_str)}</font>", source_style),
                Paragraph(f"<link href='{escape(str(url), quote=True)}' color='#2563EB'><u>{_pdf_text(url)}</u></link>", source_style)
            ])
        src_table = Table(source_data, colWidths=[240, 300])
        src_table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#F8FAFC')),
            ('BOX', (0,0), (-1,-1), 0.8, colors.HexColor('#E2E8F0')),
            ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor('#EDF2F7')),
            ('TOPPADDING', (0,0), (-1,-1), 4),
            ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ]))
        story.append(src_table)
    else:
        story.append(Paragraph("ICAR, CABI Crop Protection Compendium, FAO Plant Health Database.", body_style))
    story.append(Spacer(1, 8))

    # 7. Statutory Pesticide Safety & Regulatory Disclaimer
    story.append(Paragraph("Statutory Pesticide Safety & Regulatory Disclaimer", section_style))
    story.append(Paragraph(_pdf_text(analysis_data.get('disclaimer', '')), disclaimer_style))
    story.append(Spacer(1, 8))

    doc.build(story)
    return output_pdf_path
