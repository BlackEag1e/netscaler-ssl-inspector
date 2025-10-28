# 🔐 NetScaler SSL Inspector

A command-line tool to authenticate with a **Citrix NetScaler** device via the **Nitro API**, fetch **SSL certificate key details** (`ns_ssl_certkey`), and display them in a rich terminal interface.  
This tool helps network administrators **audit SSL certificates**, check **expiry dates**, and export results to a **CSV file** for compliance tracking.

---

## 📘 Overview

**NetScaler SSL Inspector** simplifies the process of logging into a NetScaler appliance, retrieving SSL certificate information, and identifying certificates that are nearing expiry.

It uses the **Rich** library for beautiful console output and stores results in `cert_details.csv` for further analysis.

---

## 🧑‍💻 Author & Info

| Field | Details |
|-------|----------|
| **Author** | Rithish K |
| **Version** | 1.0.0 |
| **License** | MIT |
| **Language** | Python 3 |
| **Type** | CLI Tool |
| **Category** | Network Automation / SSL Monitoring |
---

## ⚙️ Installation

### 1. Clone the Repository and open 
git clone https://github.com/BlackEag1e/netscaler-ssl-inspector.git
cd netscaler-ssl-inspector

###To install all dependencies:

pip install -r requirements.txt


###2️⃣ Set Environment Variables

Set your NetScaler credentials and base URL (optional — you can enter them interactively too):

###On Linux/macOS: 

export NETSCALER_BASE_URL="https://<your-netscaler-domain>"
export NETSCALER_USERNAME="your_username"
export NETSCALER_PASSWORD="your_password"
export VERIFY_SSL="true"  # Optional: set to "false" to ignore SSL warnings

###3️⃣ Run the Script
python netscaler_ssl_inspector.py


###Sample Output
$ python3 netscaler_inspector.py

🔐 NetScaler SSL Inspector
Enter username: admin
Enter password:

✅ Login successful
Enter the certificate file name (exact match): myserver.crt

┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃        SSL Certificate Details: myserver.crt         ┃
┡━━━━━━━━━━━━━━━━━━━━━━━┯━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┩
│ Field                │ Value                        │
│-----------------------│------------------------------│
│ certificate_file_name │ myserver.crt                 │
│ certkeypair_name      │ myserver_cert                │
│ device_name           │ ns1.example.net              │
│ days_to_expiry        │ 22                           │
│ ssl_certificate       │ /nsconfig/ssl/myserver.crt   │
└───────────────────────┴──────────────────────────────┘

⚠️ Certificate expires in 22 days!




💡 Future Enhancements

Add option to fetch all certificates expiring within X days

Add email alerting for expiring SSL certs

Integrate with Grafana / Prometheus for monitoring

Add Dockerfile for easier deployment


🖋️ Author’s Note

Built by Rithish K, a passionate network and Devops enthusiast
Focused on automation, monitoring, and secure infrastructure.

