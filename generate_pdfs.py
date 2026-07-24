import os
import datetime
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable, Image, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.pdfgen import canvas

# ── Configuraciones de Ruta ──────────────────────────────────
ws_dir = r"C:\Users\Lenovo\Documents\primavera brain"
project_dir = os.path.join(ws_dir, "cotizacion_ccpresidente_bautizo_anito")
artifact_dir = r"C:\Users\Lenovo\.gemini\antigravity\brain\cb64a7a0-463f-4199-bab2-d387c2e39088"
logo_path = os.path.join(ws_dir, "assets", "images", "primaveralogo.jpg")

# ── Canvas Corporativo Primavera ─────────────────────────────
class BrandedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        total = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self._draw_brand(total)
            super().showPage()
        super().save()

    def _draw_brand(self, total):
        self.saveState()
        # Top pink banner
        self.setFillColor(colors.HexColor('#F65C7A'))
        self.rect(36, 756, 540, 14, fill=True, stroke=False)
        self.setFillColor(colors.white)
        self.setFont("Helvetica-Bold", 7.5)
        self.drawString(46, 760, "PRIMAVERA EVENTS GROUP  |  EL ARTE DE SERVIR")
        
        # Gold bottom line
        self.setStrokeColor(colors.HexColor('#C9A96E'))
        self.setLineWidth(1)
        self.line(36, 54, 576, 54)
        
        # Footer text
        self.setFont("Helvetica", 7.5)
        self.setFillColor(colors.HexColor('#6D6D6D'))
        self.drawString(36, 40, "contacto@primaveraeventsgroup.com  |  +52 777 458 7923  |  Cuernavaca, Morelos")
        self.drawRightString(576, 40, f"Página {self._pageNumber} de {total}")
        self.restoreState()

# ── Estilos de Documento ──────────────────────────────────────
def get_styles():
    base = getSampleStyleSheet()
    PINK  = colors.HexColor('#F65C7A')
    GOLD  = colors.HexColor('#C9A96E')
    DARK  = colors.HexColor('#1F1F1F')
    GRAY  = colors.HexColor('#6D6D6D')
    LGRAY = colors.HexColor('#F8F6F4')

    title = ParagraphStyle('title', parent=base['Normal'],
        fontName='Helvetica-Bold', fontSize=18, leading=22,
        textColor=PINK, spaceAfter=2)
    subtitle = ParagraphStyle('subtitle', parent=base['Normal'],
        fontName='Helvetica-Bold', fontSize=9.5, leading=11,
        textColor=GOLD, spaceAfter=4)
    heading = ParagraphStyle('heading', parent=base['Normal'],
        fontName='Helvetica-Bold', fontSize=12, leading=15,
        textColor=DARK, spaceBefore=10, spaceAfter=6)
    body = ParagraphStyle('body', parent=base['Normal'],
        fontName='Helvetica', fontSize=9, leading=12.5, textColor=DARK)
    body_bold = ParagraphStyle('body_bold', parent=body, fontName='Helvetica-Bold')
    meta = ParagraphStyle('meta', parent=base['Normal'],
        fontName='Helvetica', fontSize=8, leading=11, textColor=GRAY)
    th = ParagraphStyle('th', parent=base['Normal'],
        fontName='Helvetica-Bold', fontSize=8.5, leading=10, textColor=colors.white)
    td = ParagraphStyle('td', parent=base['Normal'],
        fontName='Helvetica', fontSize=8.5, leading=11.5, textColor=DARK)
    td_bold = ParagraphStyle('td_bold', parent=td, fontName='Helvetica-Bold')
    phrase = ParagraphStyle('phrase', parent=base['Normal'],
        fontName='Helvetica-Oblique', fontSize=9.5, leading=13,
        textColor=PINK, alignment=1, spaceBefore=8)
    sig = ParagraphStyle('sig', parent=body, alignment=1)

    return dict(title=title, subtitle=subtitle, heading=heading,
                body=body, body_bold=body_bold, meta=meta, th=th,
                td=td, td_bold=td_bold, phrase=phrase, sig=sig,
                PINK=PINK, GOLD=GOLD, DARK=DARK, GRAY=GRAY, LGRAY=LGRAY)

# ── Creador de Encabezado ─────────────────────────────────────
def build_header(story, s, format_type):
    titles_col = [
        Paragraph("COTIZACIÓN DE SERVICIOS", s['title']),
        Paragraph("PRIMAVERA EVENTS GROUP  —  EL ARTE DE SERVIR", s['subtitle']),
    ]
    if os.path.exists(logo_path):
        logo_img = Image(logo_path, width=65, height=65)
        ht = Table([[logo_img, titles_col]], colWidths=[75, 465])
        ht.setStyle(TableStyle([
            ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
            ('LEFTPADDING',  (0,0), (-1,-1), 0),
            ('RIGHTPADDING', (0,0), (-1,-1), 0),
            ('TOPPADDING',   (0,0), (-1,-1), 0),
            ('BOTTOMPADDING',(0,0), (-1,-1), 8),
        ]))
        story.append(ht)
    else:
        story += titles_col
        story.append(Spacer(1, 10))

    today = datetime.date.today()
    valid = today + datetime.timedelta(days=15)
    
    meta_l = [
        Paragraph("<b>Dirigido a:</b> Richard Hernández &amp; Jessica Sandoval", s['body']),
        Paragraph("<b>Evento:</b> Bautizo y Primer Año (Unificado)", s['body']),
        Paragraph("<b>Ubicación:</b> Centro de Convenciones Presidente (Av. Defensa Nacional #8, Cuernavaca)", s['body']),
        Paragraph(f"<b>Presentación:</b> {format_type}", s['body_bold']),
    ]

    meta_r = [
        Paragraph(f"<b>Fecha de Emisión:</b> {today.strftime('%d / %m / %Y')}", s['body']),
        Paragraph(f"<b>Validez de Cotización:</b> {valid.strftime('%d / %m / %Y')} (15 días)", s['body']),
        Paragraph("<b>Coordinadores:</b> Richard Hernández &amp; Jessy Sandoval", s['body']),
        Paragraph("<b>Capacidad:</b> 200 Px (Tornamesa 100 Px)", s['body_bold']),
    ]
    
    rows = [[meta_l[i] if i < len(meta_l) else Paragraph("", s['body']),
             meta_r[i] if i < len(meta_r) else Paragraph("", s['body'])]
            for i in range(max(len(meta_l), len(meta_r)))]
            
    mt = Table(rows, colWidths=[275, 265])
    mt.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('TOPPADDING',    (0,0), (-1,-1), 3),
        ('LEFTPADDING',   (0,0), (-1,-1), 0),
        ('RIGHTPADDING',  (0,0), (-1,-1), 0),
    ]))
    story.append(mt)
    story.append(Spacer(1, 8))

# ── Creador de Tabla de Conceptos (Versión 1: Desglosada) ──────
def build_items_table(story, s, rows):
    headers = [
        Paragraph("Concepto",                      s['th']),
        Paragraph("Descripción y Especificaciones", s['th']),
        Paragraph("Cantidad",                       s['th']),
        Paragraph("P. Unit.",                       s['th']),
        Paragraph("Total",                          s['th']),
    ]
    data = [headers]
    fill_colors = [colors.white, colors.HexColor('#FFF5F6')]
    
    for i, r in enumerate(rows):
        data.append([
            Paragraph(f"<b>{r['concepto']}</b>", s['td']),
            Paragraph(r['descripcion'],           s['td']),
            Paragraph(str(r['cant']),              s['td']),
            Paragraph(f"${r['unit']:,.2f}",        s['td']),
            Paragraph(f"${r['total']:,.2f}",       s['td']),
        ])
        
    tbl = Table(data, colWidths=[105, 235, 60, 65, 75])
    row_colors = []
    for i in range(1, len(data)):
        bg = fill_colors[(i-1) % 2]
        row_colors.append(('BACKGROUND', (0,i), (-1,i), bg))
        
    tbl.setStyle(TableStyle([
        ('BACKGROUND',   (0,0), (-1,0), s['PINK']),
        ('VALIGN',       (0,0), (-1,-1), 'TOP'),
        ('GRID',         (0,0), (-1,-1), 0.4, colors.HexColor('#E5E5E5')),
        ('BOTTOMPADDING',(0,0), (-1,-1), 6),
        ('TOPPADDING',   (0,0), (-1,-1), 6),
        ('ALIGN',        (2,0), (-1,-1), 'CENTER'),
        ('ALIGN',        (3,0), (4,-1), 'RIGHT'),
    ] + row_colors))
    story.append(tbl)

# ── Creador de Redacción Comercial (Versión 2: Paquete) ────────
def build_package_desc(story, s):
    desc_style = ParagraphStyle('desc', parent=s['body'], fontSize=9, leading=13.5, spaceAfter=2)
    
    package_elements = [
        ("Servicio Operativo y de Barra", "Cuerpo de 10 meseros profesionales uniformados y 2 personas dedicadas a barra profesional, encargados del montaje de mesas, atención continua durante 5 horas y desmontaje del evento."),
        ("Montaje y Lencería", "Vestido elegante de 20 mesas con mantelería de tela fina en tono beige de gala y caminos de mesa decorativos en tono rosa palo coordinados."),
        ("Loza Completa", "Montaje básico por cada uno de los 200 invitados, el cual incluye plato ancho, cubertería fina (tenedor y cuchillo de acero inoxidable), vaso cubero de vidrio y servilleta de tela de gala."),
        ("Alimentos (Tornamesa)", "Servicio de tornafiesta al cierre del evento consistente en 100 porciones calientes de chilaquiles tradicionales preparados con crema, queso y cebolla servidos en chafing dishes.")
    ]
    
    for title, text in package_elements:
        p_title = Paragraph(f"<b>• {title}</b>", s['body_bold'])
        p_text = Paragraph(text, desc_style)
        
        # Tarjeta visual con fondo rosa claro
        tbl = Table([[p_title], [p_text]], colWidths=[540])
        tbl.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#FFF5F6')),
            ('VALIGN', (0,0), (-1,-1), 'TOP'),
            ('LEFTPADDING', (0,0), (-1,-1), 12),
            ('RIGHTPADDING', (0,0), (-1,-1), 12),
            ('TOPPADDING', (0,0), (-1,-1), 6),
            ('BOTTOMPADDING', (0,0), (-1,-1), 6),
            ('BOX', (0,0), (-1,-1), 0.5, colors.HexColor('#EFE7E1')),
        ]))
        story.append(tbl)
        story.append(Spacer(1, 6))

# ── Totales y Condiciones ─────────────────────────────────────
def build_totals_and_sig(story, s, total_val):
    iva = total_val * 0.16
    
    conds = (
        "<b>Condiciones y Notas Comerciales:</b><br/>"
        "• 50% de anticipo para formalizar la reservación de la fecha.<br/>"
        "• 50% restante a liquidar un día antes de la realización del evento.<br/>"
        "• Precios netos · IVA del 16% aplica sólo en caso de requerir factura oficial.<br/>"
        "• Cotización garantizada y válida por un periodo de 15 días a partir de su emisión."
    )
    
    totals_right = Table([
        [Paragraph("<b>Subtotal:</b>", s['td']), Paragraph(f"<b>${total_val:,.2f} MXN</b>", s['td'])],
        [Paragraph("<font color='#6D6D6D'>I.V.A. (16%):</font>", s['td']), Paragraph(f"<font color='#6D6D6D'>${iva:,.2f} MXN</font>", s['td'])],
        [Paragraph("<b>Inversión Neto:</b>", s['td_bold']), Paragraph(f"<b>${total_val:,.2f} MXN</b>", s['td_bold'])],
    ], colWidths=[90, 110])
    
    totals_right.setStyle(TableStyle([
        ('ALIGN', (1,0), (1,-1), 'RIGHT'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('TOPPADDING',    (0,0), (-1,-1), 4),
        ('LINEBELOW', (0,0), (-1,1), 0.5, colors.HexColor('#E5E5E5')),
    ]))
    
    tot_outer = Table([[Paragraph(conds, s['meta']), totals_right]], colWidths=[330, 210])
    tot_outer.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('LEFTPADDING',  (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
        ('TOPPADDING',    (0,0), (-1,-1), 5),
    ]))
    story.append(tot_outer)
    story.append(Spacer(1, 24))

    # Signatures
    sig_data = [[
        Paragraph("_______________________________<br/><b>Richard Hernández</b><br/><font color='#6D6D6D'>Director Creativo &amp; Planner</font>", s['sig']),
        Paragraph("_______________________________<br/><b>Jessy Sandoval</b><br/><font color='#6D6D6D'>Founder &amp; Lead Planner</font>", s['sig']),
    ]]
    sig_tbl = Table(sig_data, colWidths=[270, 270])
    sig_tbl.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('TOPPADDING', (0,0), (-1,-1), 8)
    ]))
    story.append(sig_tbl)
    story.append(Spacer(1, 12))
    
    story.append(Paragraph("«Hacemos de tu celebración un recuerdo eterno. El arte de servir, hecho realidad.»", s['phrase']))

# ── Generador General de PDFs ─────────────────────────────────
def build_pdf_document(filename, version_mode, total_val):
    # Definir rutas
    ws_path = os.path.join(project_dir, filename)
    art_path = os.path.join(artifact_dir, filename)
    
    for path in [ws_path, art_path]:
        doc = SimpleDocTemplate(path, pagesize=letter,
            leftMargin=36, rightMargin=36, topMargin=55, bottomMargin=68)
        s = get_styles()
        story = []
        
        if version_mode == "desglosada":
            build_header(story, s, "Versión Desglosada (Individual por Rubro)")
            story.append(Spacer(1, 4))
            story.append(Paragraph("Detalle de Servicios Cotizados", s['heading']))
            story.append(HRFlowable(width="100%", thickness=1, color=s['GOLD'], spaceAfter=8))
            build_items_table(story, s, items_desglose)
            story.append(Spacer(1, 6))
            build_totals_and_sig(story, s, total_val)
            
        elif version_mode == "paquete":
            build_header(story, s, "Versión en Paquete (Inversión Unificada)")
            story.append(Spacer(1, 4))
            story.append(Paragraph("Especificaciones del Paquete Todo Incluido", s['heading']))
            story.append(HRFlowable(width="100%", thickness=1, color=s['GOLD'], spaceAfter=8))
            build_package_desc(story, s)
            story.append(Spacer(1, 6))
            build_totals_and_sig(story, s, total_val)
            
        elif version_mode == "consolidada":
            # Página 1: Versión Desglosada
            build_header(story, s, "Versión Desglosada (Individual por Rubro)")
            story.append(Spacer(1, 4))
            story.append(Paragraph("Detalle de Servicios Cotizados", s['heading']))
            story.append(HRFlowable(width="100%", thickness=1, color=s['GOLD'], spaceAfter=8))
            build_items_table(story, s, items_desglose)
            story.append(Spacer(1, 6))
            build_totals_and_sig(story, s, total_val)
            
            # Salto de página
            story.append(PageBreak())
            
            # Página 2: Versión en Paquete
            build_header(story, s, "Versión en Paquete (Inversión Unificada)")
            story.append(Spacer(1, 4))
            story.append(Paragraph("Especificaciones del Paquete Todo Incluido", s['heading']))
            story.append(HRFlowable(width="100%", thickness=1, color=s['GOLD'], spaceAfter=8))
            build_package_desc(story, s)
            story.append(Spacer(1, 6))
            build_totals_and_sig(story, s, total_val)
            
        doc.build(story, canvasmaker=BrandedCanvas)
    print(f"Archivo compilado en local y artefactos: {filename}")

# ── Datos de la Cotización Unificada ─────────────────────────
items_desglose = [
    {
        "concepto": "Meseros",
        "cant": "10 personas",
        "unit": 500.0,
        "total": 5000.0,
        "descripcion": "Personal de meseros uniformados y capacitados para el servicio y atención de los comensales (5 horas)."
    },
    {
        "concepto": "Personal de Barra",
        "cant": "2 personas",
        "unit": 500.0,
        "total": 1000.0,
        "descripcion": "Barmans profesionales encargados de la preparación y despacho ágil de mezcladores y bebidas."
    },
    {
        "concepto": "Vajilla / Losa Básica",
        "cant": "200 juegos",
        "unit": 15.0,
        "total": 3000.0,
        "descripcion": "Montaje básico elegante por invitado (tenedor, cuchillo, plato ancho, vaso cubero, servilleta de tela)."
    },
    {
        "concepto": "Manteles Beige",
        "cant": "20 pzas",
        "unit": 70.0,
        "total": 1400.0,
        "descripcion": "Manteles de tela fina en tono beige de gala a la medida de la mesa."
    },
    {
        "concepto": "Caminos Rosa Palo",
        "cant": "20 pzas",
        "unit": 25.0,
        "total": 500.0,
        "descripcion": "Caminos de mesa decorativos en tela suave tono rosa palo."
    },
    {
        "concepto": "Alimentos (Tornamesa)",
        "cant": "100 porciones",
        "unit": 39.0,
        "total": 3900.0,
        "descripcion": "Porciones calientes de chilaquiles tradicionales preparados con crema, queso y cebolla."
    }
]

# ── Ejecución de la Compilación ──────────────────────────────
if __name__ == '__main__':
    # Crear carpetas si no existen
    for d in [project_dir, artifact_dir]:
        if not os.path.exists(d):
            os.makedirs(d)
            
    build_pdf_document("cotizacion_desglosada.pdf", "desglosada", 14800.0)
    build_pdf_document("cotizacion_paquete.pdf", "paquete", 14800.0)
    build_pdf_document("cotizacion_consolidada.pdf", "consolidada", 14800.0)
    print("PDFs actualizados correctamente para 100 personas de tornafiesta. Total: $14,800.00.")
