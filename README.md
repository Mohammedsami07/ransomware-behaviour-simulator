# ⚠️ Ransomware Behaviour Simulator (Educational)

**By Mohammed Sami Amanullah**
MSc Cybersecurity Risk Management, University of Galway, Ireland

---

> **DISCLAIMER:** This is a SIMULATION ONLY. No files are encrypted,
> modified or deleted. For cybersecurity education and research ONLY.

---

## 📌 What This Project Does
Simulates the complete lifecycle of a ransomware attack across 6 phases,
logs all actions, maps to MITRE ATT&CK framework, and generates
a full PDF analysis report — all without harming any files.

## 🔄 6 Attack Phases Simulated
1. **Reconnaissance** — File system scanning for high-value targets
2. **C2 Communication** — Command & Control channel simulation
3. **Encryption** — AES-256 file encryption simulation (NO actual encryption)
4. **Persistence** — Registry, scheduled tasks, shadow copy deletion
5. **Ransom Note** — Realistic ransom note generation
6. **Detection Indicators** — Blue team IOCs and defensive measures

## 📊 Sample Results
- Total Actions Logged: 42
- Files that WOULD have been encrypted: 257
- MITRE ATT&CK Techniques Mapped: 5
- Auto-generates PDF + JSON analysis report

## 🎯 Why It Matters
- Ransomware attacks cost businesses $20 billion+ annually
- Understanding attack behaviour is essential for defence
- Maps to MITRE ATT&CK: T1486, T1490, T1547, T1071, T1083
- Relevant for SOC Analyst, Incident Response, and Threat Intel roles

## 🛠️ Tech Stack
- Python 3.x
- reportlab (PDF report generation)
- colorama (terminal UI)
- Framework: MITRE ATT&CK

## 🚀 How to Run
1. Clone this repo
2. Install requirements:
   pip install colorama reportlab
3. Run: python ransomware_simulator.py

## 📚 Skills Demonstrated
- Malware behaviour analysis
- MITRE ATT&CK framework mapping
- Incident Response awareness
- Threat Intelligence
- Blue team detection indicators