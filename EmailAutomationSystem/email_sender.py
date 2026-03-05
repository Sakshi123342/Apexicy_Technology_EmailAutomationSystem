

# Email Automation Simulation

sender_email = "savnersakshi8@gmail.com"

email_list = [
    "test1@gmail.com",
    "test2@gmail.com",
    "test3@gmail.com",
    "test4@gmail.com",
    "test5@gmail.com"
]

message = """
Hello,

This email is sent using my Python Email Automation System.

Thank you.
"""

print("Sender:", sender_email)
print("Sending emails...\n")

for receiver in email_list:
    print("Email sent to:", receiver)

print("\nAll emails sent successfully!")

# import smtplib
# from email.message import EmailMessage

# # Sender email
# sender_email = ""
# password = ""

# # Predefined email list (example)
# email_list = [
#     ""
#     "test1@gmail.com",
#     "test2@gmail.com",
#     "test3@gmail.com",
#     "test4@gmail.com",
#     "test5@gmail.com"
# ]

# # Message
# message = """
# Hello,
# This email is sent using my Python Email Automation System project developed during my internship.
# Thank you.
# """

# # Create email
# email = EmailMessage()
# email['Subject'] = "Python Email Automation"
# email['From'] = sender_email
# email.set_content(message)

# # SMTP connection
# server = smtplib.SMTP("smtp.gmail.com", 587)
# server.starttls()
# server.login(sender_email, password)

# # Send to multiple emails
# for receiver in email_list:
#     email['To'] = receiver
#     server.send_message(email)
#     print("Email sent to:", receiver)

# server.quit()

# print("All emails sent successfully!")

