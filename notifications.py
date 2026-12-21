"""
Email notifications for crypto income opportunities.
Handles sending email alerts about new income opportunities.
"""

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from typing import List, Dict


def send_email(
    to_address: str,
    subject: str,
    body: str,
    smtp_server: str = "smtp.gmail.com",
    smtp_port: int = 587,
    sender_email: str = "",
    sender_password: str = "",
) -> bool:
    """Send an email notification.

    Args:
        to_address: Recipient email address
        subject: Email subject line
        body: Email body content
        smtp_server: SMTP server hostname
        smtp_port: SMTP server port
        sender_email: Sender's email address
        sender_password: Sender's SMTP password (or app-specific password)

    Returns:
        True if sent successfully, False otherwise
    """
    try:
        msg = MIMEMultipart()
        msg["From"] = sender_email
        msg["To"] = to_address
        msg["Subject"] = subject
        msg.attach(MIMEText(body, "plain"))

        with smtplib.SMTP(smtp_server, smtp_port) as server:
            server.starttls()
            server.login(sender_email, sender_password)
            server.sendmail(sender_email, to_address, msg.as_string())

        return True
    except Exception as e:
        print(f"Failed to send email: {e}")
        return False


def format_opportunity_report(results: List[Dict]) -> str:
    """Format analysis results into a readable email body.

    Args:
        results: List of wallet analysis results from crypto_agent

    Returns:
        Formatted email body string
    """
    lines = [
        "Crypto Income Monitor - Weekly Opportunity Report",
        "=" * 50,
        "",
    ]

    total_opportunities = 0
    for result in results:
        lines.append(f"Wallet: {result['address']}")
        lines.append(f"Network: {result['network']}")
        lines.append(f"Timestamp: {result['timestamp']}")
        opportunities = result.get("opportunities", [])
        if opportunities:
            lines.append(f"Opportunities found: {len(opportunities)}")
            for opp in opportunities:
                lines.append(
                    f"  - [{opp['type']}] {opp['protocol']}: {opp['description']}"
                )
                lines.append(f"    URL: {opp['url']}")
            total_opportunities += len(opportunities)
        else:
            lines.append("No opportunities detected.")
        lines.append("")

    lines.extend([
        "=" * 50,
        f"Total wallets analyzed: {len(results)}",
        f"Total opportunities: {total_opportunities}",
        "=" * 50,
    ])

    return "\n".join(lines)
