#!/usr/bin/env python3
"""
🔐 NetScaler SSL Inspector
--------------------------
Author       : Rithish K
Version      : 2.0
created On   : October 2025
Description  :
    A CLI tool to authenticate with a Citrix NetScaler device using the Nitro API,
    fetch SSL certificate key details (`ns_ssl_certkey`), display them in a rich table,
    and optionally export them to CSV for further analysis.

    This helps administrators quickly verify certificate details and check for
    upcoming expirations to maintain secure SSL/TLS configurations.
"""

import os
import requests
import getpass
import urllib3
import csv
from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt

console = Console()

# NOTE: For testing you may disable SSL verification; set VERIFY_SSL env var to "true" to enable verification.
VERIFY_SSL = os.getenv("VERIFY_SSL", "false").lower() == "true"

if not VERIFY_SSL:
    urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# Best practice: put base URL in environment variable
# Example: export NETSCALER_BASE_URL="https://nmascar.alldata.net"
NETSCALER_BASE = os.getenv("NETSCALER_BASE_URL", "#Enter your device URL")

def login(username, password):
    login_url = f"{NETSCALER_BASE}/nitro/v2/config/login"
    payload = {"login": {"username": username, "password": password}}
    headers = {"Content-Type": "application/json"}
    resp = requests.post(login_url, json=payload, headers=headers, verify=VERIFY_SSL)
    resp.raise_for_status()
    return resp.json()


#Use your netscaler URL
def fetch_certkeys(sessionid):
    certkey_url = f"{NETSCALER_URL}"
    cert_headers = {
        "Content-Type": "application/json",
        "Cookie": f"NITRO_AUTH_TOKEN={sessionid}"
    }
    resp = requests.get(certkey_url, headers=cert_headers, verify=VERIFY_SSL)
    resp.raise_for_status()
    return resp.json()

def save_to_csv(cert, outpath="cert_details.csv"):
    # Flatten cert dict a bit for CSV
    with open(outpath, "a", newline="") as f:
        writer = csv.writer(f)
        # If file was empty, write header
        if f.tell() == 0:
            writer.writerow(list(cert.keys()))
        writer.writerow([str(cert.get(k, "")) for k in cert.keys()])

def main():
    console.print("[bold cyan]🔐 NetScaler SSL Inspector[/bold cyan]")
    username = os.getenv("NETSCALER_USERNAME") or input("Enter username: ")
    password = os.getenv("NETSCALER_PASSWORD") or getpass.getpass("Enter password: ")

    try:
        login_resp = login(username, password)
    except requests.exceptions.HTTPError as e:
        console.print(f"[red]Login HTTP error:[/red] {e}")
        return
    except requests.exceptions.RequestException as e:
        console.print(f"[yellow]Connection error:[/yellow] {e}")
        return

    # Extract session id
    sessionid = login_resp.get("sessionid")
    if not sessionid and "login" in login_resp:
        sessionid = login_resp["login"][0].get("sessionid")

    if not sessionid:
        console.print("[red]Login failed: no session id in response[/red]")
        console.print(f"{login_resp}")
        return

    console.print("[bold green]✅ Login successful[/bold green]")

    try:
        certs_resp = fetch_certkeys(sessionid)
    except requests.exceptions.RequestException as e:
        console.print(f"[yellow]Failed to fetch certkeys:[/yellow] {e}")
        return

    if "ns_ssl_certkey" not in certs_resp:
        console.print("[yellow]No ns_ssl_certkey objects found.[/yellow]")
        return

    cert_name = Prompt.ask("Enter the certificate file name (exact match)")
    found = False

    for cert in certs_resp["ns_ssl_certkey"]:
        if cert.get("certificate_file_name") == cert_name:
            found = True
            table = Table(title=f"SSL Certificate Details: [magenta]{cert_name}[/magenta]")
            table.add_column("Field", style="bold yellow")
            table.add_column("Value", style="white")

            for k, v in cert.items():
                table.add_row(str(k), str(v))

            console.print(table)

            # Save to CSV (append)
            save_to_csv(cert)

            # Expiry warning (if available)
            try:
                days_to_expiry = int(cert.get("days_to_expiry", "-1"))
                if days_to_expiry >= 0 and days_to_expiry < 30:
                    console.print(f"[red]⚠️ Certificate expires in {days_to_expiry} days![/red]")
            except ValueError:
                pass

    if not found:
        console.print(f"[red]❌ Certificate '{cert_name}' not found.[/red]")

if __name__ == "__main__":
    main()

