import smtplib
sender="myatharijamuna@gmail.com"
receiver="myatharijamuna@gmail.com"
password="rkxm avot onil rezo"
msg='''Hello, this is a test email from Python.
Thanks & Regards,
Myatharijamuna'''
server=smtplib.SMTP('smtp.gmail.com',587)
server.starttls()
server.login(sender, password)
server.sendmail(sender, receiver, msg)
server.quit()
print("Email sent successfully!")