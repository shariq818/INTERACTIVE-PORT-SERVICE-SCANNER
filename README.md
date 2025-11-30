![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)
![Version](https://img.shields.io/badge/Version-1.0-black)
![Category](https://img.shields.io/badge/Category-Network%20Tools-yellow)

Interactive Port & Service Scanner v1.0

Interactive Port & Service Scanner v1.0 is a user-friendly network reconnaissance tool that allows you to scan any target host and port range interactively. It checks which ports are open and attempts to identify the running service. Perfect for beginners learning network security and professionals needing a quick diagnostic tool.
Features
	•	Fully interactive input prompts
	•	Scan any target IP / domain
	•	Choose start port and end port
	•	Fast socket-based port scanning
	•	Attempts service identification using banners
	•	Clean, readable CLI output
	•	Works on Windows, Mac, and Linux

  Usage

Run the script:
python interactive_port_scanner.py

You will be prompted:
Enter target host (IP or domain):
Enter start port:
Enter end port:
Example:
Enter target host: scanme.nmap.org
Enter start port: 20
Enter end port: 100

Output Example:
[OPEN] 22/tcp  — ssh
[OPEN] 80/tcp  — http
[CLOSED] 21/tcp
[CLOSED] 25/tcp
All results are saved to:
scan_results.txt
Why This Project Matters

This project demonstrates:
	•	Real-world network scanning logic
	•	Clean Python socket programming
	•	Proper user interaction
	•	Professional output logging
	•	Security fundamentals relevant to junior cybersecurity roles

A strong practical project for your GitHub portfolio.


License

Released under the MIT License — free to use, edit, and distribute.
