import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Configuracion: Reemplazar con credenciales reales o usar App Passwords de Google
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
SENDER_EMAIL = "tu_email_origen@gmail.com"
SENDER_PASSWORD = "tu_app_password"

TARGET_EMAIL = "matiluque@gmail.com"

def send_email_alert(lead_title, lead_price, lead_url, phone, image_url=None):
    try:
        msg = MIMEMultipart()
        msg['From'] = SENDER_EMAIL
        msg['To'] = TARGET_EMAIL
        msg['Subject'] = f"🚨 Nueva Oportunidad: {lead_title} (USD {lead_price})"

        image_html = f'<div style="margin-bottom: 20px;"><img src="{image_url}" alt="Propiedad" style="max-width: 100%; border-radius: 8px;"></div>' if image_url else ''

        html_body = f"""
        <html>
            <body style="font-family: Arial, sans-serif; color: #333;">
                <h2>🔔 RealScanner Alert - Dueño Directo</h2>
                {image_html}
                <p><strong>Propiedad:</strong> {lead_title}</p>
                <p><strong>Precio:</strong> USD {lead_price} 💰</p>
                <p><strong>Teléfono Info:</strong> {phone}</p>
                <p><strong>URL Original:</strong> <a href="{lead_url}">Ver publicación</a></p>
                <br>
                <p>Revisa el Dashboard local para copiar las plantillas y contactar.</p>
            </body>
        </html>
        """
        
        msg.attach(MIMEText(html_body, 'html'))

        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.send_message(msg)
        server.quit()
        
        print(f"[+] Email alert sent successfully to {TARGET_EMAIL}")
    except Exception as e:
        print(f"[-] Failed to send email alert: {e}")

if __name__ == "__main__":
    # Test alert
    print("Testing email setup...")
    # send_email_alert("Test Depto 3 Amb", "45000", "http://google.com", "5491100000000")
