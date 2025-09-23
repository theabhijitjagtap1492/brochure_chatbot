def create_pdf(content, pdf_file, image_file=None):
    from reportlab.lib.pagesizes import A4
    from reportlab.pdfgen import canvas

    c = canvas.Canvas(pdf_file, pagesize=A4)
    width, height = A4

    # Add Title
    c.setFont("Helvetica-Bold", 20)
    c.drawString(50, height - 50, content["tagline"])

    # Add Description
    c.setFont("Helvetica", 12)
    c.drawString(50, height - 100, content["description"])

    # Add Services
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, height - 150, "Services:")
    c.setFont("Helvetica", 12)
    y = height - 170
    for service in content["services"]:
        c.drawString(70, y, f"- {service}")
        y -= 20

    # Add AI image if available
    if image_file:
        try:
            c.drawImage(image_file, 300, 200, width=200, height=200)  # Adjust placement/size
        except Exception as e:
            print("Error adding image:", e)

    c.save()

