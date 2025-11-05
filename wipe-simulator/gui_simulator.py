import tkinter as tk
from tkinter import ttk
from ttkthemes import ThemedTk
import requests
import time
import random
import string
import threading
import subprocess # This is the only import we need for system details

API_ENDPOINT = "http://localhost:5000/api/certificates"

# --- Our Website's Color Palette ---
COLOR_PRIMARY_BG = "#0f172a"
COLOR_CARD_BG = "#1a1a2e"
# ...

# --- NEW & FINAL function to get hardware details using PowerShell ---
def get_system_details():
    """Gets system details using modern PowerShell commands."""
    try:
        # PowerShell commands to get the required information
        model_cmd = "Get-CimInstance -ClassName Win32_ComputerSystem | Select-Object Manufacturer, Model | Format-List"
        serial_cmd = "Get-CimInstance -ClassName Win32_BIOS | Select-Object SerialNumber | Format-List"

        # Execute commands and capture the output
        model_output = subprocess.check_output(["powershell", "-Command", model_cmd], text=True, stderr=subprocess.DEVNULL)
        serial_output = subprocess.check_output(["powershell", "-Command", serial_cmd], text=True, stderr=subprocess.DEVNULL)

        # Parse the 'Key : Value' output from PowerShell
        details = {}
        for line in (model_output + serial_output).strip().split('\n'):
            if ':' in line:
                key, value = line.split(':', 1)
                details[key.strip()] = value.strip()
        
        manufacturer = details.get("Manufacturer", "")
        model = details.get("Model", "N/A")
        serial = details.get("SerialNumber", "N/A")

        return {
            "deviceSerial": serial,
            "deviceModel": f"{manufacturer} {model}".strip()
        }
    except Exception as e:
        print(f"Error getting system details via PowerShell: {e}")
        return {
            "deviceSerial": "N/A (PowerShell Error)",
            "deviceModel": "Error Reading Details"
        }

# The rest of the file remains the same as the last fully working version...

def run_simulation(window, status_var, result_frame, result_var, progress_bar, button, detected_info):
    button.config(state=tk.DISABLED)
    result_frame.grid_remove() 
    status_var.set("Wiping in progress...")
    window.update_idletasks()

    for i in range(101):
        time.sleep(0.03)
        progress_bar['value'] = i
        window.update_idletasks()
    
    status_var.set("Wipe complete! Logging to server...")
    window.update_idletasks()

    cert_id = f"SIH-AMR-{''.join(random.choices(string.digits, k=4))}"
    
    device_info = {
        "certificateId": cert_id,
        "deviceSerial": detected_info.get("deviceSerial"),
        "deviceModel": detected_info.get("deviceModel"),
        "wipeMethod": "NIST 800-88 Purge (Simulated)"
    }
    
    try:
        requests.post(API_ENDPOINT, json=device_info)
        
        status_var.set("✅ Process Complete!")
        result_var.set(cert_id)
        result_frame.configure(style="Success.TFrame")
        result_frame.grid(row=5, column=0, pady=(15, 0), sticky="ew")

    except requests.exceptions.RequestException:
        status_var.set("❌ Error: Could not connect to the server.")
        result_var.set("Please ensure the Node.js server is running.")
        result_frame.configure(style="Error.TFrame")
        result_frame.grid(row=5, column=0, pady=(15, 0), sticky="ew")
    
    button.config(state=tk.NORMAL)

def main():
    window = ThemedTk(theme="arc")
    window.title("SurakshaErase")
    window.geometry("450x350")
    window.resizable(False, False)
    
    style = ttk.Style()
    style.configure("TFrame")
    style.configure("TLabel", font=("Segoe UI", 10))
    style.configure("Header.TLabel", font=("Segoe UI", 16, "bold"))
    style.configure("Accent.TButton", font=("Segoe UI", 10, "bold"))
    style.configure("TProgressbar")
    style.configure("Success.TFrame", background="#16c79a")
    style.configure("Error.TFrame", background="#e94560")
    style.configure("Result.TLabel", background=style.lookup("Success.TFrame", "background"), foreground="white", font=("Segoe UI Semibold", 9))
    style.configure("ResultID.TEntry", fieldbackground="#1a1a2e", foreground="#e2e8f0", borderwidth=0)

    main_frame = ttk.Frame(window, padding="20")
    main_frame.pack(fill=tk.BOTH, expand=True)
    main_frame.grid_columnconfigure(0, weight=1)

    detected_info = get_system_details()
    
    ttk.Label(main_frame, text="🛡️ SurakshaErase", style="Header.TLabel").grid(row=0, column=0, pady=(0, 5))
    
    detected_info_text = f"Device Detected: {detected_info.get('deviceModel', 'N/A')}"
    ttk.Label(main_frame, text=detected_info_text, font=("Segoe UI", 9, "italic")).grid(row=1, column=0, pady=(0, 10))

    status_var = tk.StringVar(value="Click to begin the secure wipe process.")
    ttk.Label(main_frame, textvariable=status_var).grid(row=2, column=0)

    progress_bar = ttk.Progressbar(main_frame, orient="horizontal", length=300, mode="determinate")
    progress_bar.grid(row=3, column=0, pady=10)

    result_frame = ttk.Frame(main_frame, padding=10)
    result_frame.grid_columnconfigure(0, weight=1)
    ttk.Label(result_frame, text="COPY YOUR CERTIFICATE ID:", style="Result.TLabel").grid(row=0, column=0, sticky="w")
    result_var = tk.StringVar()
    result_entry = ttk.Entry(result_frame, textvariable=result_var, font=("Segoe UI", 12, "bold"), justify="center", state="readonly", style="ResultID.TEntry")
    result_entry.grid(row=1, column=0, pady=(5,0), sticky="ew")

    start_button = ttk.Button(main_frame, text="Start Secure Wipe", style="Accent.TButton",
                              command=lambda: threading.Thread(target=run_simulation, 
                                                               args=(window, status_var, result_frame, result_var, progress_bar, start_button, detected_info), 
                                                               daemon=True).start())
    start_button.grid(row=4, column=0, ipady=8, sticky="ew")
    
    window.mainloop()

if __name__ == "__main__":
    main()