import os
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail

DEF_SENDER = 'support@datamixmaster.com'


def send_mail(to_emails: str, subject: str, content: str, from_email=DEF_SENDER):
    message = Mail(
        from_email=from_email,
        to_emails=to_emails,
        subject=subject,
        html_content=content)
    try:
        sg = SendGridAPIClient(os.environ.get('SENDGRID_API_KEY'))
        response = sg.send(message)
        # for debugging:
        # print(response.status_code)
        # print(response.body)
        # print(response.headers)
    except Exception as e:
        print(str(e))


def main():
    send_mail(to_emails='gcallah@mac.com', subject='Test Send',
              content='Test content.')


if __name__ == '__main__':
    main()
