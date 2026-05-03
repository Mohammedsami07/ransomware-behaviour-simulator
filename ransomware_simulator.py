# ================================================
# Ransomware Behaviour Simulator (Educational)
# By: Mohammed Sami Amanullah
# MSc Cybersecurity Risk Management, Univ of Galway
# ================================================
# ⚠️  DISCLAIMER: This is a SIMULATION ONLY.
# No files are encrypted, deleted or harmed.
# For educational and cybersecurity research purposes.
# ================================================

import os
import time
import datetime
import json
import random
import hashlib
from colorama import Fore, init
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet
init(autoreset=True)

# ================================================
# SIMULATION LOG — records all "actions"
# ================================================
simulation_log = []

def log_action(phase, action, target, status, details=""):
    entry = {
        "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "phase": phase,
        "action": action,
        "target": target,
        "status": status,
        "details": details
    }
    simulation_log.append(entry)
    return entry

def print_banner():
    print(Fore.RED + "=" * 65)
    print(Fore.RED + "   ⚠️  RANSOMWARE BEHAVIOUR SIMULATOR (EDUCATIONAL ONLY)")
    print(Fore.YELLOW + "   By Mohammed Sami Amanullah")
    print(Fore.YELLOW + "   MSc Cybersecurity Risk Management, Univ of Galway")
    print(Fore.RED + "=" * 65)
    print(Fore.YELLOW + """
   DISCLAIMER: This tool SIMULATES ransomware behaviour only.
   NO files are encrypted, modified or deleted.
   For cybersecurity education and threat research ONLY.
""")
    print(Fore.RED + "=" * 65 + "\n")

def phase1_reconnaissance():
    print(Fore.CYAN + "\n  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print(Fore.CYAN + "  PHASE 1: RECONNAISSANCE")
    print(Fore.CYAN + "  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print(Fore.WHITE + "  [SIMULATED] Scanning system for high-value targets...\n")
    time.sleep(0.5)

    # Simulate finding file types
    target_extensions = [
        ".docx", ".xlsx", ".pdf", ".jpg", ".png",
        ".mp4", ".zip", ".sql", ".py", ".txt"
    ]

    simulated_files = []
    for ext in target_extensions:
        count = random.randint(5, 50)
        size = random.randint(1, 500)
        simulated_files.append({
            "extension": ext,
            "count": count,
            "total_size_mb": size
        })
        log_action("Reconnaissance", "File Scan", ext,
                  "SIMULATED",
                  f"Found {count} files ({size} MB)")
        print(Fore.YELLOW + f"  [SIM] Found {count} {ext} files — {size} MB")
        time.sleep(0.1)

    total_files = sum(f["count"] for f in simulated_files)
    total_size = sum(f["total_size_mb"] for f in simulated_files)

    print(Fore.RED + f"\n  [SIM] Total targets identified: {total_files} files ({total_size} MB)")

    log_action("Reconnaissance", "System Scan", "Full System",
              "SIMULATED",
              f"Total: {total_files} files, {total_size} MB")

    return simulated_files

def phase2_c2_communication():
    print(Fore.CYAN + "\n  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print(Fore.CYAN + "  PHASE 2: COMMAND & CONTROL (C2) COMMUNICATION")
    print(Fore.CYAN + "  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print(Fore.WHITE + "  [SIMULATED] Establishing C2 channel...\n")
    time.sleep(0.5)

    # Simulate C2 actions
    c2_actions = [
        ("DNS Lookup", "malicious-c2-server.onion", "Resolving C2 domain via TOR"),
        ("Key Request", "192.168.x.x (SIMULATED)", "Requesting encryption key from C2"),
        ("Key Received", "AES-256 Key (SIMULATED)", "Symmetric key received for encryption"),
        ("Beacon", "C2 Server (SIMULATED)", "Sending system fingerprint to attacker"),
        ("Confirmation", "C2 Server (SIMULATED)", "C2 confirmed — attack authorised"),
    ]

    encryption_key = hashlib.sha256(
        b"SIMULATED_KEY_DO_NOT_USE"
    ).hexdigest()[:32]

    for action, target, detail in c2_actions:
        print(Fore.YELLOW + f"  [SIM] {action}: {target}")
        print(Fore.WHITE + f"        → {detail}")
        log_action("C2 Communication", action, target, "SIMULATED", detail)
        time.sleep(0.2)

    print(Fore.RED + f"\n  [SIM] Simulated encryption key: {encryption_key}")
    print(Fore.WHITE + "  (In real ransomware this key is sent to attacker's server)")

    log_action("C2 Communication", "Key Generation", "Encryption Module",
              "SIMULATED", f"Key hash: {encryption_key}")

    return encryption_key

def phase3_encryption_simulation(simulated_files):
    print(Fore.CYAN + "\n  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print(Fore.CYAN + "  PHASE 3: ENCRYPTION SIMULATION")
    print(Fore.CYAN + "  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print(Fore.WHITE + "  [SIMULATED] Simulating file encryption process...\n")
    time.sleep(0.5)

    encrypted_count = 0
    for file_type in simulated_files:
        ext = file_type["extension"]
        count = file_type["count"]
        print(Fore.YELLOW +
              f"  [SIM] Would encrypt {count} {ext} files → renamed to {ext}.locked")
        log_action("Encryption", "File Encryption",
                  f"{count} {ext} files",
                  "SIMULATED — NO ACTUAL ENCRYPTION",
                  f"Would rename to {ext}.locked")
        encrypted_count += count
        time.sleep(0.1)

    print(Fore.RED + f"\n  [SIM] Total files that WOULD be encrypted: {encrypted_count}")
    print(Fore.WHITE + "  In real ransomware: AES-256 encryption + RSA key wrapping")

    log_action("Encryption", "Encryption Complete",
              f"{encrypted_count} files",
              "SIMULATED",
              "AES-256 + RSA would be used in real attack")

    return encrypted_count

def phase4_persistence():
    print(Fore.CYAN + "\n  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print(Fore.CYAN + "  PHASE 4: PERSISTENCE MECHANISMS")
    print(Fore.CYAN + "  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print(Fore.WHITE + "  [SIMULATED] Simulating persistence techniques...\n")
    time.sleep(0.5)

    persistence_techniques = [
        ("Registry Run Key", "HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\Run",
         "Would add malware to startup"),
        ("Scheduled Task", "Windows Task Scheduler",
         "Would create task to run every 30 mins"),
        ("Shadow Copy Deletion", "vssadmin delete shadows /all /quiet",
         "Would delete volume shadow copies to prevent recovery"),
        ("Backup Deletion", "wbadmin delete catalog -quiet",
         "Would delete Windows backup catalog"),
        ("Firewall Rule", "netsh advfirewall",
         "Would add firewall exception for C2 communication"),
    ]

    for technique, target, detail in persistence_techniques:
        print(Fore.YELLOW + f"  [SIM] {technique}")
        print(Fore.WHITE + f"        Target : {target}")
        print(Fore.WHITE + f"        Effect : {detail}\n")
        log_action("Persistence", technique, target, "SIMULATED", detail)
        time.sleep(0.2)

def phase5_ransom_note():
    print(Fore.CYAN + "\n  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print(Fore.CYAN + "  PHASE 5: RANSOM NOTE GENERATION")
    print(Fore.CYAN + "  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n")
    time.sleep(0.3)

    ransom_note = """
    ══════════════════════════════════════════
         ⚠️  YOUR FILES HAVE BEEN ENCRYPTED ⚠️
    ══════════════════════════════════════════
    [SIMULATED RANSOM NOTE - FOR EDUCATION ONLY]

    All your important files have been encrypted
    with military-grade AES-256 encryption.

    To recover your files:
    1. Purchase 0.5 Bitcoin (~$20,000)
    2. Send to wallet: 1A2B3C4D... (SIMULATED)
    3. Email proof to: attacker@darkweb.onion

    You have 72 hours before the key is deleted.

    DO NOT contact police or cybersecurity firms.
    DO NOT attempt to decrypt files yourself.

    ══════════════════════════════════════════
    [THIS IS A SIMULATION - NO FILES HARMED]
    ══════════════════════════════════════════
    """

    print(Fore.RED + ransom_note)

    with open("SIMULATED_RANSOM_NOTE.txt", "w", encoding="utf-8") as f:
        f.write("⚠️ SIMULATION ONLY - FOR CYBERSECURITY EDUCATION\n\n")
        f.write(ransom_note)

    log_action("Ransom Note", "Note Creation",
              "SIMULATED_RANSOM_NOTE.txt",
              "SIMULATED",
              "Ransom note would appear on all drives")

    print(Fore.GREEN + "  ✅ Simulated ransom note saved to SIMULATED_RANSOM_NOTE.txt")

def phase6_detection_indicators():
    print(Fore.CYAN + "\n  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print(Fore.CYAN + "  PHASE 6: DETECTION INDICATORS (Blue Team)")
    print(Fore.CYAN + "  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print(Fore.WHITE + "\n  How to DETECT this attack:\n")
    time.sleep(0.3)

    indicators = [
        ("🔴 Network", "Unusual outbound DNS requests to .onion domains"),
        ("🔴 Network", "Large data transfer to unknown external IP"),
        ("🔴 Endpoint", "Mass file rename events in short time period"),
        ("🔴 Endpoint", "vssadmin or wbadmin commands executed"),
        ("🔴 Endpoint", "New Registry Run keys created"),
        ("🟡 Network", "Encrypted traffic to unusual ports"),
        ("🟡 Endpoint", "Scheduled tasks created by non-admin users"),
        ("🟡 Endpoint", "High CPU/disk usage across many processes"),
    ]

    for severity, indicator in indicators:
        print(Fore.YELLOW + f"  {severity}: {indicator}")
        log_action("Detection", "IOC", indicator, "DEFENSIVE",
                  "Blue team detection indicator")
        time.sleep(0.1)

    print(Fore.WHITE + "\n  MITRE ATT&CK Techniques Simulated:")
    mitre = [
        "T1486 — Data Encrypted for Impact",
        "T1490 — Inhibit System Recovery",
        "T1547 — Boot/Logon Autostart Execution",
        "T1071 — Application Layer Protocol (C2)",
        "T1083 — File and Directory Discovery",
    ]
    for technique in mitre:
        print(Fore.CYAN + f"  • {technique}")

def save_reports():
    print(Fore.CYAN + "\n  Saving simulation reports...")

    # JSON log
    report = {
        "simulation_title": "Ransomware Behaviour Simulation",
        "analyst": "Mohammed Sami Amanullah",
        "purpose": "Educational — MSc Cybersecurity Risk Management",
        "generated_at": datetime.datetime.now().isoformat(),
        "disclaimer": "SIMULATION ONLY. No files were encrypted or harmed.",
        "total_actions_logged": len(simulation_log),
        "simulation_log": simulation_log
    }
    with open("simulation_report.json", "w") as f:
        json.dump(report, f, indent=2)
    print(Fore.GREEN + "  ✅ JSON log saved as simulation_report.json")

    # PDF report
    doc = SimpleDocTemplate("simulation_report.pdf", pagesize=A4)
    styles = getSampleStyleSheet()
    story = []

    story.append(Paragraph("⚠️ Ransomware Behaviour Simulation Report", styles["Title"]))
    story.append(Spacer(1, 12))

    info = f"""
    <b>Analyst:</b> Mohammed Sami Amanullah<br/>
    <b>Purpose:</b> Educational — MSc Cybersecurity Risk Management<br/>
    <b>Date:</b> {datetime.datetime.now().strftime('%d %B %Y')}<br/>
    <b>Disclaimer:</b> SIMULATION ONLY. No files were encrypted or harmed.<br/>
    <b>Framework:</b> MITRE ATT&CK
    """
    story.append(Paragraph(info, styles["Normal"]))
    story.append(Spacer(1, 20))

    story.append(Paragraph("Simulation Activity Log", styles["Heading2"]))
    story.append(Spacer(1, 10))

    table_data = [["Timestamp", "Phase", "Action", "Target", "Status"]]
    for entry in simulation_log[:25]:
        table_data.append([
            entry["timestamp"],
            entry["phase"][:15],
            entry["action"][:20],
            entry["target"][:25],
            entry["status"][:15]
        ])

    table = Table(table_data, colWidths=[85, 80, 90, 110, 110])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#8B0000")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 7),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#FFF0F0")]),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("PADDING", (0, 0), (-1, -1), 4),
    ]))
    story.append(table)

    footer = """<br/><i>⚠️ This report documents a controlled simulation for
    cybersecurity education. MITRE ATT&CK Framework reference included.
    No systems were harmed during this simulation.</i>"""
    story.append(Paragraph(footer, styles["Normal"]))
    doc.build(story)
    print(Fore.GREEN + "  ✅ PDF report saved as simulation_report.pdf")

def main():
    print_banner()
    print(Fore.WHITE + "  Starting ransomware behaviour simulation...\n")
    time.sleep(1)

    simulated_files = phase1_reconnaissance()
    encryption_key = phase2_c2_communication()
    encrypted_count = phase3_encryption_simulation(simulated_files)
    phase4_persistence()
    phase5_ransom_note()
    phase6_detection_indicators()
    save_reports()

    print(Fore.CYAN + "\n" + "=" * 65)
    print(Fore.GREEN + "  ✅ SIMULATION COMPLETE!")
    print(Fore.WHITE + f"  Total Actions Logged: {len(simulation_log)}")
    print(Fore.WHITE + f"  Files that WOULD have been encrypted: {encrypted_count}")
    print(Fore.YELLOW + "  Check simulation_report.pdf for full analysis")
    print(Fore.RED + "  ⚠️  REMINDER: This was a SIMULATION — no files harmed!")
    print(Fore.CYAN + "=" * 65 + "\n")

if __name__ == "__main__":
    main()