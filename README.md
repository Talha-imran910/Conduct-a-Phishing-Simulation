# Phishing Simulation & Security Awareness Project

## Project Overview
This project involves the design, execution, and analysis of a controlled phishing simulation conducted to educate the internal team at Internee.pk. By utilizing open-source tools, this project demonstrates practical skills in threat simulation, vulnerability assessment, and security reporting.

## Objective
The primary goal is to assess the human layer of security defenses by simulating a real-world phishing attack. The simulation aims to identify employees susceptible to social engineering and to provide data-driven recommendations for improving organizational security posture.

## Technical Stack
*   **Simulation Engine:** GoPhish v0.12.1
*   **Mail Transfer Agent (SMTP):** MailHog (for local testing and environment isolation)
*   **Report Generation:** Python (utilizing `reportlab` for PDF report synthesis)
*   **Environment Management:** Kali Linux, Python Virtual Environments (`venv`)

## Simulation Methodology
1.  **Deployment:** Installed GoPhish binary and configured local SMTP relay using MailHog.
2.  **Campaign Configuration:** Created a targeted phishing email template emphasizing urgency and a deceptive login landing page.
3.  **Execution:** Ran a controlled campaign against an internal test group.
4.  **Data Analysis:** Captured user metrics including click-through rates and credential submission.

## Key Findings (Simulation Data)
*   **Total Emails Sent:** 5
*   **Phishing Success Rate:** 60%
*   **Credentials Submitted:** 1 (20% of target group)
*   **Risk Assessment:** CRITICAL — Immediate educational and technical intervention required.

## Recommendations
To mitigate the identified risks, the following security controls are proposed:
*   **Technical Controls:** Implementation of SPF, DKIM, and DMARC protocols to prevent domain spoofing.
*   **Access Management:** Mandatory deployment of Multi-Factor Authentication (MFA) across all corporate accounts.
*   **Educational Initiatives:** Implementation of monthly, interactive phishing awareness training sessions.
*   **Incident Response:** Establishment of a clear, user-friendly protocol for employees to report suspicious emails.

## Project Author
**Ahmed Imran**  
Cybersecurity Intern, Internee.pk

---
*Generated: 2026-06-23*
