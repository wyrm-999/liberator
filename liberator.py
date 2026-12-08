import customtkinter as ctk
import subprocess
import tkinter.messagebox as messagebox
import webbrowser
import requests

# ==========================================
# ТВОЯ ССЫЛКА НА ВК
VK_LINK = "https://vk.ru/id877638624"
# ==========================================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

def is_admin():
    try:
        import ctypes
        return ctypes.windll.shell32.IsUserAnAdmin() != 0
    except:
        return False

def get_active_interfaces():
    try:
        cmd = 'powershell -Command "Get-NetAdapter | Where-Object {$_.Status -eq \'Up\'} | Select-Object -ExpandProperty Name"'
        result = subprocess.run(cmd, capture_output=True, text=True, shell=True)
        interfaces = result.stdout.strip().split('\n')
        return [i.strip() for i in interfaces if i.strip()]
    except:
        return []

def get_current_dns():
    try:
        interfaces = get_active_interfaces()
        if not interfaces:
            return "Нет активных подключений"
        
        interface = interfaces[0]
        cmd = f'netsh interface ip show dns name="{interface}"'
        result = subprocess.run(cmd, capture_output=True, text=True, encoding='cp866', shell=True)
        
        if "8.8.8.8" in result.stdout:
            return "Google DNS (8.8.8.8)"
        elif "Автоматически" in result.stdout or "DHCP" in result.stdout:
            return "Автоматически (DHCP)"
        elif "1.1.1.1" in result.stdout:
            return "Cloudflare (1.1.1.1)"
        else:
            return "Другой DNS"
    except:
        return "Ошибка проверки"

def check_internet():
    try:
        requests.get("https://google.com", timeout=3)
        return True
    except:
        return False

def set_dns(dns_servers):
    try:
        interfaces = get_active_interfaces()
        if not interfaces:
            messagebox.showerror("Ошибка", "Не найдено активных сетевых подключений!\nПроверьте интернет.")
            return False

        for interface in interfaces:
            subprocess.run(f'netsh interface ip set dns name="{interface}" static {dns_servers[0]}', capture_output=True, shell=True)
            subprocess.run(f'netsh interface ip add dns name="{interface}" {dns_servers[1]} index=2', capture_output=True, shell=True)
        
        subprocess.run("ipconfig /flushdns", capture_output=True, shell=True)
        return True
    except:
        return False

def reset_dns():
    try:
        interfaces = get_active_interfaces()
        if not interfaces:
            return False

        for interface in interfaces:
            subprocess.run(f'netsh interface ip set dns name="{interface}" dhcp', capture_output=True, shell=True)
        
        subprocess.run("ipconfig /flushdns", capture_output=True, shell=True)
        return True
    except:
        return False

def update_status():
    current = get_current_dns()
    status_label.configure(text=f"Текущий DNS: {current}")
    
    if "Google" in current:
        toggle_btn.configure(text="ВЫКЛЮЧИТЬ DNS", fg_color="#d9534f", hover_color="#c9302c")
    else:
        toggle_btn.configure(text="ВКЛЮЧИТЬ DNS (Google)", fg_color="#2b88d8", hover_color="#1c6ab0")

def toggle_dns(state):
    if not is_admin():
        messagebox.showerror("Ошибка доступа", "Запустите от имени Администратора!")
        return
    
    if not check_internet():
        messagebox.showwarning("Внимание", "Похоже, у вас нет интернета. Смена DNS может не сработать.")

    if state:
        success = set_dns(["8.8.8.8", "8.8.4.4"])
        if success:
            messagebox.showinfo("Успех", "DNS изменен на Google (8.8.8.8).\nПопробуйте открыть заблокированный сайт!")
    else:
        success = reset_dns()
        if success:
            messagebox.showinfo("Успех", "DNS возвращен в авто-режим.")
    
    update_status()

def open_vk():
    webbrowser.open(VK_LINK)

# --- Интерфейс ---
app = ctk.CTk()
app.title("Digital Liberator (Maximum Edition)")
app.geometry("450x420")
app.resizable(False, False)

title_label = ctk.CTkLabel(app, text="Digital Liberator", font=("Segoe UI", 26, "bold"), text_color="#2b88d8")
title_label.pack(pady=(25, 5))

sub_label = ctk.CTkLabel(app, text="Максимальная свобода в сети", font=("Segoe UI", 12), text_color="gray")
sub_label.pack(pady=(0, 20))

status_label = ctk.CTkLabel(app, text="Проверка статуса...", font=("Segoe UI", 14))
status_label.pack(pady=10)

toggle_btn = ctk.CTkButton(app, text="...", width=280, height=50, font=("Segoe UI", 16, "bold"), command=lambda: toggle_dns(toggle_btn.cget("text").startswith("ВКЛЮЧИТЬ")))
toggle_btn.pack(pady=15)

refresh_btn = ctk.CTkButton(app, text="🔄 Обновить статус", width=280, height=30, font=("Segoe UI", 12), fg_color="#333333", hover_color="#444444", command=update_status)
refresh_btn.pack(pady=5)

vk_btn = ctk.CTkButton(app, text="💬 Связаться с автором (ВК)", width=280, height=35, font=("Segoe UI", 14), fg_color="#4a76a8", hover_color="#3b5f8a", command=open_vk)
vk_btn.pack(pady=15)

info_label = ctk.CTkLabel(app, text="⚠️ Требуются права Администратора!", font=("Segoe UI", 10), text_color="#ff9999")
info_label.pack(side="bottom", pady=10)

app.after(100, update_status)

app.mainloop()