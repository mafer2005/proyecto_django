from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib import colors
from django.http import HttpResponse
from io import BytesIO

def generar_pdf_reporte(ventas):

    buffer = BytesIO()
    p = canvas.Canvas(buffer, pagesize=letter)
    p.setTitle("Reporte de Ventas")

    
    p.setFont("Helvetica-Bold", 18)#letar y tam
    p.drawCentredString(300, 760, "REPORTE DE VENTAS")

    #linea
    p.setLineWidth(1)
    p.line(50, 755, 550, 755)

    # enacabezados
    y = 730
    p.setFont("Helvetica-Bold", 11)
    p.drawString(50, y, "ID")
    p.drawString(120, y, "FECHA")
    p.drawString(220, y, "CLIENTE")
    p.drawString(370, y, "TOTAL")
    p.drawString(460, y, "PRODUCTOS")

    y -= 15#bajar
    p.line(50, y, 550, y)
    y -= 15

    p.setFont("Helvetica", 10)

    for venta in ventas:
        # Cliente
        det = venta.detalleventa_set.first()
        cliente = "-" #si no hay
        if det and det.idCliente:
            cliente = det.idCliente.nombre

        # datos
        p.drawString(50, y, str(venta.idVenta))
        p.drawString(120, y, venta.fecha)
        p.drawString(220, y, cliente)
        p.drawString(370, y, f"${venta.total}")
        
        
        d0 = venta.detalleventa_set.first()
        if d0:
            p.drawString(460, y, d0.nombreProducto)

        y -= 20

        
        if y < 80:#llega abjo
            p.showPage()
            p.setFont("Helvetica-Bold", 18)
            p.drawCentredString(300, 760, "REPORTE DE VENTAS")
            p.setFont("Helvetica", 10)
            y = 730

    p.showPage()
    p.save()
    buffer.seek(0)#inicio

    response = HttpResponse(buffer, content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="reporte_ventas.pdf"'
    return response
