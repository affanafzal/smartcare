import tkinter as tk
from tkinter import ttk, messagebox

# ------------------------------------------------------------
# Smartphone Issues Repair & Suggestions Expert System
# AI project: Rule-based expert system using IF-THEN rules
# GUI: Tkinter (built into Python)
# ------------------------------------------------------------

APP_TITLE = "SmartCare | Smartphone Expert System"

# Knowledge base: issue -> diagnosis, severity, causes, solutions, prevention
KNOWLEDGE_BASE = {
    "Battery drains quickly": {
        "diagnosis": "Your smartphone battery is draining faster than expected.",
        "severity": "Medium",
        "causes": [
            "Many apps are running in the background",
            "High screen brightness or a high refresh rate",
            "Battery health may have degraded",
            "Location, Bluetooth, or mobile data is continuously active"
        ],
        "solutions": [
            "Open Settings > Battery and check which apps use the most power.",
            "Close or restrict unnecessary background apps.",
            "Reduce screen brightness and use Battery Saver mode.",
            "Turn off Location, Bluetooth, or hotspot when not needed.",
            "If the battery swells, heats abnormally, or drains after these steps, visit a qualified repair technician."
        ],
        "prevention": "Avoid extreme heat, use a reliable charger, and keep your phone software updated."
    },
    "Phone is not charging": {
        "diagnosis": "The phone may have a charger, cable, port, or battery-related charging issue.",
        "severity": "High",
        "causes": [
            "Faulty charging cable or adapter",
            "Dust or debris in the charging port",
            "Damaged charging port",
            "Battery or charging circuit fault"
        ],
        "solutions": [
            "Try a compatible, known-working cable and adapter.",
            "Check the outlet and inspect the port using a light.",
            "Do not insert metal objects or liquids into the charging port.",
            "Restart the phone and allow it to charge for 20–30 minutes.",
            "If the port is loose, the phone gets very hot, or charging still fails, seek professional repair."
        ],
        "prevention": "Connect and disconnect the cable gently; use certified or reputable charging accessories."
    },
    "Phone is overheating": {
        "diagnosis": "Your smartphone is operating at an unusually high temperature.",
        "severity": "High",
        "causes": [
            "Heavy gaming or intensive apps",
            "Charging while using demanding apps",
            "Direct sunlight or a hot environment",
            "Background processes or a possible hardware fault"
        ],
        "solutions": [
            "Stop intensive apps and disconnect the charger if it is safe to do so.",
            "Move the phone to a cool, shaded place and let it cool naturally.",
            "Remove the case temporarily if it traps heat.",
            "Restart the phone and install trusted system updates.",
            "Do not put the phone in a refrigerator or freezer.",
            "If overheating persists, the battery swells, or there is a burning smell, stop using it and contact a technician."
        ],
        "prevention": "Avoid direct sunlight, heavy use during charging, and untrusted chargers."
    },
    "Screen is frozen or unresponsive": {
        "diagnosis": "The touchscreen or operating system may be temporarily unresponsive.",
        "severity": "Medium",
        "causes": [
            "An app has crashed",
            "Insufficient storage or memory",
            "A software bug",
            "Screen damage or a touchscreen hardware fault"
        ],
        "solutions": [
            "Perform a force restart using the method recommended for your phone model.",
            "If the phone responds again, update the operating system and apps.",
            "Free up storage by removing unnecessary files or apps.",
            "If only one app freezes, update it or clear its cache.",
            "If the screen is cracked or remains unresponsive, visit a repair technician."
        ],
        "prevention": "Keep adequate storage free and install apps from trusted sources."
    },
    "Wi-Fi is not connecting": {
        "diagnosis": "The smartphone may be experiencing a Wi-Fi network or settings issue.",
        "severity": "Low",
        "causes": [
            "Router or internet service problem",
            "Incorrect saved network credentials",
            "Weak Wi-Fi signal",
            "Network settings or software issue"
        ],
        "solutions": [
            "Check whether other devices can connect to the same Wi-Fi.",
            "Turn Wi-Fi off and on, then restart the phone and router.",
            "Forget the network and reconnect using the correct password.",
            "Move closer to the router.",
            "If the issue affects all networks, consider resetting network settings (this removes saved Wi-Fi connections)."
        ],
        "prevention": "Keep router firmware and phone software updated; use a secure, stable network."
    },
    "Phone is slow": {
        "diagnosis": "The phone's performance may be reduced by storage, memory, or software load.",
        "severity": "Medium",
        "causes": [
            "Low available storage",
            "Too many background apps",
            "Outdated software",
            "A resource-heavy or problematic app"
        ],
        "solutions": [
            "Restart the phone.",
            "Delete or move unnecessary files and aim to keep some storage free.",
            "Uninstall apps you no longer use.",
            "Update the operating system and apps.",
            "Check whether the slowdown began after installing a particular app.",
            "Back up important data before considering a factory reset."
        ],
        "prevention": "Maintain free storage, use trusted apps, and restart the phone periodically."
    },
    "No sound from speaker": {
        "diagnosis": "The audio may be muted, routed elsewhere, blocked, or affected by a hardware fault.",
        "severity": "Medium",
        "causes": [
            "Volume is low or the phone is muted",
            "Audio is routed to Bluetooth headphones",
            "Speaker grille is obstructed",
            "App or speaker hardware problem"
        ],
        "solutions": [
            "Increase media volume and check silent or Do Not Disturb settings.",
            "Turn Bluetooth off to check audio routing.",
            "Test sound in another app and during a call.",
            "Gently clean the exterior speaker grille with a dry, soft brush; do not use liquids or sharp objects.",
            "If sound remains absent or distorted, seek professional inspection."
        ],
        "prevention": "Keep the speaker area clean and protect the phone from moisture and dust."
    },
    "Camera is not working": {
        "diagnosis": "The camera app, permissions, software, or camera hardware may be causing the problem.",
        "severity": "Medium",
        "causes": [
            "Camera app error",
            "Camera permission is disabled",
            "Another app is using the camera",
            "Software or camera module fault"
        ],
        "solutions": [
            "Close the camera app and reopen it.",
            "Restart the phone.",
            "Check camera permissions in Settings.",
            "Try the front and rear cameras and another camera app.",
            "Update the camera app and system software.",
            "If the camera shows a black screen after a drop or remains faulty, consult a technician."
        ],
        "prevention": "Protect camera lenses and avoid installing suspicious camera apps."
    },
    "Mobile data is not working": {
        "diagnosis": "The issue may involve mobile data settings, signal coverage, SIM, or carrier service.",
        "severity": "Low",
        "causes": [
            "Mobile data is switched off",
            "Weak network coverage or carrier outage",
            "Incorrect APN settings",
            "SIM card or account issue"
        ],
        "solutions": [
            "Enable Mobile Data and check Airplane Mode.",
            "Move to an area with better signal.",
            "Restart the phone.",
            "Check your data package and carrier service status.",
            "Verify APN settings with your mobile network provider.",
            "If the SIM is not detected, ask the carrier to inspect or replace it."
        ],
        "prevention": "Keep carrier settings updated and monitor your data package."
    },
    "Phone will not turn on": {
        "diagnosis": "The phone may have a depleted battery, software crash, or hardware/power fault.",
        "severity": "High",
        "causes": [
            "Battery is fully depleted",
            "Charging accessories or port are faulty",
            "Operating system has crashed",
            "Power button, battery, or internal hardware fault"
        ],
        "solutions": [
            "Connect it to a known-working compatible charger for 20–30 minutes.",
            "Check the cable, adapter, and power outlet.",
            "Try the model-specific force-restart procedure.",
            "If the phone was exposed to water, do not charge it; seek professional assistance.",
            "If it remains off, contact a qualified repair technician."
        ],
        "prevention": "Avoid physical damage and moisture; use reliable charging accessories."
    },
    "Other / unknown issue": {
        "diagnosis": "The system cannot identify the issue confidently from the selected category.",
        "severity": "Medium",
        "causes": [
            "The symptom may have multiple possible causes",
            "A specific model-related issue may be involved",
            "The problem may require hardware testing"
        ],
        "solutions": [
            "Restart the smartphone if it is safe to do so.",
            "Note when the issue started and what changed recently.",
            "Check for official software updates.",
            "Back up important data where possible.",
            "Contact the phone manufacturer's support or a qualified technician for a detailed diagnosis."
        ],
        "prevention": "Use a protective case, keep software updated, and install apps from trusted sources."
    }
}

# ------------------------- UI setup -------------------------

root = tk.Tk()
root.title(APP_TITLE)
root.geometry("1000x720")
root.minsize(850, 620)
root.configure(bg="#0b1220")

# Theme colors
BG = "#0b1220"
PANEL = "#111c30"
PANEL_LIGHT = "#172640"
ACCENT = "#5eead4"
ACCENT_DARK = "#14b8a6"
TEXT = "#e5eefb"
MUTED = "#9db0ca"
WARNING = "#fbbf24"
DANGER = "#fb7185"
GREEN = "#86efac"

style = ttk.Style()
try:
    style.theme_use("clam")
except tk.TclError:
    pass

style.configure("TCombobox",
                fieldbackground="#20324d",
                background="#20324d",
                foreground=TEXT,
                arrowcolor=ACCENT,
                padding=8)
style.map("TCombobox",
          fieldbackground=[("readonly", "#20324d")],
          foreground=[("readonly", TEXT)])

# Header
header = tk.Frame(root, bg=BG)
header.pack(fill="x", padx=26, pady=(22, 14))

logo = tk.Label(header, text="✦", font=("Segoe UI", 28, "bold"),
                fg=ACCENT, bg=BG)
logo.pack(side="left", padx=(0, 12))

heading_frame = tk.Frame(header, bg=BG)
heading_frame.pack(side="left", fill="x")

tk.Label(heading_frame, text="SmartCare",
         font=("Segoe UI", 25, "bold"), fg=TEXT, bg=BG).pack(anchor="w")
tk.Label(heading_frame, text="SMARTPHONE ISSUES • REPAIR & SUGGESTIONS EXPERT SYSTEM",
         font=("Segoe UI", 9, "bold"), fg=ACCENT, bg=BG).pack(anchor="w", pady=(2, 0))

status = tk.Label(header, text="●  SYSTEM ONLINE",
                  font=("Segoe UI", 9, "bold"), fg=GREEN, bg=BG)
status.pack(side="right", anchor="n", pady=8)

# Main area
main = tk.Frame(root, bg=BG)
main.pack(fill="both", expand=True, padx=26, pady=(0, 20))

left_panel = tk.Frame(main, bg=PANEL, width=300)
left_panel.pack(side="left", fill="y", padx=(0, 16))
left_panel.pack_propagate(False)

right_panel = tk.Frame(main, bg=PANEL)
right_panel.pack(side="left", fill="both", expand=True)

# Left panel contents
tk.Label(left_panel, text="DIAGNOSTIC INPUT",
         font=("Segoe UI", 11, "bold"), fg=ACCENT, bg=PANEL).pack(
             anchor="w", padx=20, pady=(22, 6))
tk.Label(left_panel, text="Select the main symptom your phone is experiencing.",
         font=("Segoe UI", 10), fg=MUTED, bg=PANEL,
         wraplength=250, justify="left").pack(anchor="w", padx=20, pady=(0, 18))

tk.Label(left_panel, text="SMARTPHONE ISSUE",
         font=("Segoe UI", 9, "bold"), fg=TEXT, bg=PANEL).pack(
             anchor="w", padx=20, pady=(0, 8))

issue_var = tk.StringVar(value="Battery drains quickly")
issue_combo = ttk.Combobox(
    left_panel,
    textvariable=issue_var,
    values=list(KNOWLEDGE_BASE.keys()),
    state="readonly",
    font=("Segoe UI", 10)
)
issue_combo.pack(fill="x", padx=20, ipady=4)

tk.Label(left_panel, text="HOW THE EXPERT SYSTEM WORKS",
         font=("Segoe UI", 9, "bold"), fg=TEXT, bg=PANEL).pack(
             anchor="w", padx=20, pady=(24, 8))

steps = [
    ("01", "Select a symptom"),
    ("02", "Match IF–THEN rules"),
    ("03", "Generate diagnosis"),
    ("04", "Display repair advice")
]
for number, label in steps:
    row = tk.Frame(left_panel, bg=PANEL)
    row.pack(fill="x", padx=20, pady=5)
    tk.Label(row, text=number, font=("Segoe UI", 9, "bold"),
             fg=ACCENT, bg=PANEL_LIGHT, width=4, pady=5).pack(side="left")
    tk.Label(row, text=label, font=("Segoe UI", 10),
             fg=TEXT, bg=PANEL).pack(side="left", padx=10)

tk.Label(left_panel, text="⚠ SAFETY NOTE",
         font=("Segoe UI", 9, "bold"), fg=WARNING, bg=PANEL).pack(
             anchor="w", padx=20, pady=(24, 7))
tk.Label(left_panel,
         text="This system provides basic guidance. Do not open a phone or handle a swollen/damaged battery yourself. Seek a qualified technician for hardware repairs.",
         font=("Segoe UI", 9), fg=MUTED, bg=PANEL,
         wraplength=250, justify="left").pack(anchor="w", padx=20)

# Buttons
button_frame = tk.Frame(left_panel, bg=PANEL)
button_frame.pack(side="bottom", fill="x", padx=20, pady=20)

def make_diagnosis():
    issue = issue_var.get()
    data = KNOWLEDGE_BASE.get(issue, KNOWLEDGE_BASE["Other / unknown issue"])

    diagnosis_label.config(text=data["diagnosis"])
    severity_label.config(text=f"SEVERITY: {data['severity']}")
    severity_color = {"Low": GREEN, "Medium": WARNING, "High": DANGER}.get(data["severity"], WARNING)
    severity_label.config(fg=severity_color)

    # Fill output sections
    causes_text.config(state="normal")
    causes_text.delete("1.0", "end")
    for cause in data["causes"]:
        causes_text.insert("end", f"•  {cause}\n")
    causes_text.config(state="disabled")

    solutions_text.config(state="normal")
    solutions_text.delete("1.0", "end")
    for index, solution in enumerate(data["solutions"], start=1):
        solutions_text.insert("end", f"{index}.  {solution}\n\n")
    solutions_text.config(state="disabled")

    prevention_label.config(text=data["prevention"])
    result_title.config(text=f"EXPERT DIAGNOSIS  /  {issue.upper()}")

def reset_form():
    issue_var.set("Battery drains quickly")
    make_diagnosis()

def show_about():
    messagebox.showinfo(
        "About SmartCare",
        "SmartCare Smartphone Issues Repair & Suggestions Expert System\n\n"
        "AI technique: Rule-based reasoning (IF–THEN rules)\n"
        "Knowledge representation: Knowledge base\n"
        "Interface: Python Tkinter\n\n"
        "Academic project demonstration. Suggestions are general and do not replace professional repair."
    )

diagnose_btn = tk.Button(
    button_frame, text="⚡  RUN DIAGNOSIS", command=make_diagnosis,
    bg=ACCENT_DARK, fg="#06131c", activebackground=ACCENT,
    activeforeground="#06131c", font=("Segoe UI", 10, "bold"),
    relief="flat", cursor="hand2", pady=11
)
diagnose_btn.pack(fill="x", pady=(0, 9))

reset_btn = tk.Button(
    button_frame, text="↻  RESET", command=reset_form,
    bg=PANEL_LIGHT, fg=TEXT, activebackground="#263b5b",
    activeforeground=TEXT, font=("Segoe UI", 10, "bold"),
    relief="flat", cursor="hand2", pady=9
)
reset_btn.pack(fill="x", pady=(0, 9))

about_btn = tk.Button(
    button_frame, text="ⓘ  ABOUT PROJECT", command=show_about,
    bg=PANEL, fg=MUTED, activebackground=PANEL_LIGHT,
    activeforeground=TEXT, font=("Segoe UI", 9),
    relief="flat", cursor="hand2", pady=6
)
about_btn.pack(fill="x")

# Right panel contents
result_header = tk.Frame(right_panel, bg=PANEL)
result_header.pack(fill="x", padx=22, pady=(22, 12))

result_title = tk.Label(result_header, text="EXPERT DIAGNOSIS",
                        font=("Segoe UI", 10, "bold"), fg=ACCENT, bg=PANEL)
result_title.pack(side="left", anchor="w")

severity_label = tk.Label(result_header, text="SEVERITY: MEDIUM",
                           font=("Segoe UI", 9, "bold"), fg=WARNING, bg=PANEL)
severity_label.pack(side="right", anchor="e")

diagnosis_card = tk.Frame(right_panel, bg=PANEL_LIGHT)
diagnosis_card.pack(fill="x", padx=22, pady=(0, 14))

tk.Label(diagnosis_card, text="AI ASSESSMENT",
         font=("Segoe UI", 8, "bold"), fg=ACCENT, bg=PANEL_LIGHT).pack(
             anchor="w", padx=15, pady=(12, 4))
diagnosis_label = tk.Label(diagnosis_card,
                           text="Select an issue and run diagnosis.",
                           font=("Segoe UI", 11, "bold"), fg=TEXT, bg=PANEL_LIGHT,
                           wraplength=590, justify="left", anchor="w")
diagnosis_label.pack(fill="x", padx=15, pady=(0, 14))

# Two sections for causes and recommendations
content = tk.Frame(right_panel, bg=PANEL)
content.pack(fill="both", expand=True, padx=22, pady=(0, 10))

causes_card = tk.Frame(content, bg=PANEL)
causes_card.pack(fill="x", pady=(0, 12))

tk.Label(causes_card, text="◈  POSSIBLE CAUSES",
         font=("Segoe UI", 10, "bold"), fg=TEXT, bg=PANEL).pack(anchor="w", pady=(0, 7))

causes_text = tk.Text(causes_card, height=6, wrap="word",
                      font=("Segoe UI", 9), bg="#0e192b", fg=MUTED,
                      relief="flat", bd=0, padx=12, pady=10,
                      insertbackground=TEXT)
causes_text.pack(fill="x")
causes_text.config(state="disabled")

solutions_card = tk.Frame(content, bg=PANEL)
solutions_card.pack(fill="both", expand=True, pady=(0, 10))

tk.Label(solutions_card, text="✓  REPAIR & SUGGESTIONS",
         font=("Segoe UI", 10, "bold"), fg=ACCENT, bg=PANEL).pack(anchor="w", pady=(0, 7))

solutions_text = tk.Text(solutions_card, height=10, wrap="word",
                         font=("Segoe UI", 9), bg="#0e192b", fg=TEXT,
                         relief="flat", bd=0, padx=12, pady=10,
                         insertbackground=TEXT)
solutions_text.pack(fill="both", expand=True)
solutions_text.config(state="disabled")

prevention_card = tk.Frame(right_panel, bg=PANEL_LIGHT)
prevention_card.pack(fill="x", padx=22, pady=(0, 22))

tk.Label(prevention_card, text="PREVENTIVE TIP",
         font=("Segoe UI", 8, "bold"), fg=ACCENT, bg=PANEL_LIGHT).pack(
             anchor="w", padx=13, pady=(9, 3))
prevention_label = tk.Label(prevention_card,
                            text="Tips will appear after diagnosis.",
                            font=("Segoe UI", 9), fg=MUTED, bg=PANEL_LIGHT,
                            wraplength=590, justify="left", anchor="w")
prevention_label.pack(fill="x", padx=13, pady=(0, 10))

# Footer
footer = tk.Label(root, text="SMARTCARE  •  RULE-BASED AI  •  EDUCATIONAL PROJECT",
                  font=("Segoe UI", 8, "bold"), fg="#60738f", bg=BG)
footer.pack(side="bottom", pady=(0, 10))

# Initial diagnosis
make_diagnosis()

root.mainloop()
