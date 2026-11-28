import smtplib
from email.message import EmailMessage

NAME, PASSWORD = "nerdworkingfox@gmail.com", "wmbmtvujecbsgays"

def sendverification(verifycode, recipient):
    msg = EmailMessage()
    msg["Subject"] = "Código de Verificación"
    msg["From"] = NAME
    msg["To"] = recipient
    msg.set_content("Su código de verificación es: " + verifycode)
    __sendmail(recipient, msg)

def __sendmail(recipient, message):
    s = smtplib.SMTP('smtp.gmail.com', 587)
    s.starttls()
    s.login(NAME, PASSWORD)
    s.send_message(message)
    s.quit()