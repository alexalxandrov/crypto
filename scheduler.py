"""
Scheduler for the Crypto Income Monitor.
Runs the monitor at scheduled intervals and sends notifications.
"""

import json
import time
from datetime import datetime, timedelta
from typing import List, Dict

from crypto_agent import read_addresses, analyze_wallet, generate_report
from notifications import send_email, format_opportunity_report


def load_config(config_path: str = "config.json") -> dict:
    """Load configuration from JSON file.

    Returns:
        Configuration dictionary with keys: email_to, smtp_server, smtp_port,
        sender_email, sender_password, schedule_hours
    """
    try:
        with open(config_path, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Config file {config_path} not found. Using defaults.")
        return {
            "email_to": "",
            "smtp_server": "smtp.gmail.com",
            "smtp_port": 587,
            "sender_email": "",
            "sender_password": "",
            "schedule_hours": 24,
        }


def run_monitor(config: dict) -> List[Dict]:
    """Run the crypto income monitor and return results.

    Args:
        config: Configuration dictionary

    Returns:
        List of analysis results for each wallet
    """
    addresses = read_addresses("ADDRESSES.txt")
    if not addresses:
        print("No addresses found in ADDRESSES.txt")
        return []

    results = []
    for address in addresses:
        print(f"Analyzing: {address}")
        network_info = {"network": "ethereum"}  # Default network
        result = analyze_wallet(address, network_info.get("network", "ethereum"))
        results.append(result)

    return results


def send_notification(results: List[Dict], config: dict) -> bool:
    """Send email notification if configured.

    Args:
        results: Analysis results to include in the report
        config: Configuration dictionary

    Returns:
        True if sent successfully, False otherwise
    """
    email_to = config.get("email_to", "")
    if not email_to:
        print("No email recipient configured. Skipping notification.")
        return False

    sender_email = config.get("sender_email", "")
    sender_password = config.get("sender_password", "")
    smtp_server = config.get("smtp_server", "smtp.gmail.com")
    smtp_port = config.get("smtp_port", 587)

    if not sender_email or not sender_password:
        print("Sender credentials not configured. Skipping notification.")
        return False

    body = format_opportunity_report(results)
    subject = f"Crypto Income Monitor - {datetime.now().strftime('%Y-%m-%d %H:%M')}"

    success = send_email(
        to_address=email_to,
        subject=subject,
        body=body,
        smtp_server=smtp_server,
        sender_email=sender_email,
        sender_password=sender_password,
    )

    if success:
        print(f"Notification sent to {email_to}")
    else:
        print("Failed to send notification")

    return success


def run_scheduler(config: dict, interval_hours: int = None) -> None:
    """Run the monitor on a schedule.

    Args:
        config: Configuration dictionary
        interval_hours: Override schedule interval in hours (from config if not provided)
    """
    schedule_hours = interval_hours or config.get("schedule_hours", 24)
    print(f"Scheduler started. Checking every {schedule_hours} hours.")
    print(f"Monitoring {len(read_addresses('ADDRESSES.txt'))} wallet(s).")

    while True:
        try:
            results = run_monitor(config)
            if results:
                send_notification(results, config)
                # Save report
                report = generate_report(results)
                with open("crypto_analysis_report.txt", "w") as f:
                    f.write(report)
                print(f"Report saved to crypto_analysis_report.txt")
        except Exception as e:
            print(f"Error during monitor run: {e}")

        # Sleep until next check
        sleep_time = schedule_hours * 3600
        print(f"Sleeping for {sleep_time} seconds...")
        time.sleep(sleep_time)


def main():
    """Main entry point for the scheduler."""
    config = load_config()
    print("Crypto Income Monitor - Scheduler Mode")
    print("=" * 50)
    print(f"Email to: {config.get('email_to', 'not set')}")
    print(f"Schedule: every {config.get('schedule_hours', 24)} hours")
    print("Press Ctrl+C to stop.")

    try:
        run_scheduler(config)
    except KeyboardInterrupt:
        print("\nScheduler stopped.")


if __name__ == "__main__":
    main()
