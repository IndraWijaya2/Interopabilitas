import tkinter as tk
from tkinter import scrolledtext
import websocket
import threading
import time
import json

# --- Konfigurasi ---
SERVER_URL = "ws://localhost:8080"
CLIENT_NAME = "Python Client GUI"

class WebSocketChatApp:
    def __init__(self, master):
        self.master = master
        master.title(f"{CLIENT_NAME} - WebSocket Interop Test")
        master.geometry("500x400")
        
        # Inisialisasi WebSocket Client (akan dibuat di thread terpisah)
        self.ws = None
        
        # --- Komponen GUI ---
        
        # 1. Chat Display Area
        self.chat_area = scrolledtext.ScrolledText(master, state='disabled', wrap=tk.WORD)
        self.chat_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
        
        # 2. Input Frame
        self.input_frame = tk.Frame(master)
        self.input_frame.pack(padx=10, pady=(0, 10), fill=tk.X)
        
        # 3. Message Input Field
        self.message_entry = tk.Entry(self.input_frame)
        self.message_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=3)
        self.message_entry.bind("<Return>", self.send_message_event) # Bind Enter key
        
        # 4. Send Button
        self.send_button = tk.Button(self.input_frame, text="Kirim", command=self.send_message)
        self.send_button.pack(side=tk.RIGHT, padx=5)

        # 5. Status Label (Opsional)
        self.status_label = tk.Label(master, text="Menghubungkan...", bd=1, relief=tk.SUNKEN, anchor=tk.W)
        self.status_label.pack(fill=tk.X, padx=10, pady=(0, 5))

        # --- Inisialisasi Koneksi WebSocket ---
        self.connect_websocket()

    def connect_websocket(self):
        """Membuat dan menjalankan koneksi WebSocket di thread terpisah."""
        
        def run_ws():
            self.ws = websocket.WebSocketApp(
                SERVER_URL,
                on_open=self.on_open,
                on_message=self.on_message,
                on_error=self.on_error,
                on_close=self.on_close
            )
            # run_forever akan memblokir, jadi harus di thread terpisah
            self.ws.run_forever()

        # Buat thread dan jalankan
        self.ws_thread = threading.Thread(target=run_ws)
        self.ws_thread.daemon = True # Agar thread berhenti saat program utama berhenti
        self.ws_thread.start()

    def display_message(self, text):
        """Menambahkan pesan ke chat area GUI."""
        self.chat_area.config(state='normal')
        self.chat_area.insert(tk.END, text + "\n")
        self.chat_area.yview(tk.END) # Scroll ke bawah
        self.chat_area.config(state='disabled')

    def update_status(self, text, color='black'):
        """Memperbarui label status."""
        self.status_label.config(text=text, fg=color)

    def send_message_event(self, event):
        """Handler untuk event tombol Enter."""
        self.send_message()

    def send_message(self):
        """Mengambil teks dari input dan mengirimkannya ke server."""
        msg = self.message_entry.get()
        if msg and self.ws and self.ws.sock and self.ws.sock.connected:
            # Kirim pesan dengan identitas client
            self.ws.send(f"{CLIENT_NAME}: {msg}") 
            
            # Tampilkan pesan di client sendiri (Opsional, karena server akan broadcast)
            # self.display_message(f"[{time.strftime('%H:%M:%S')}] Saya: {msg}")

            self.message_entry.delete(0, tk.END) # Kosongkan input
        elif not (self.ws and self.ws.sock and self.ws.sock.connected):
             self.display_message("[INFO] Tidak terhubung ke server.")


    # --- WebSocket Callbacks ---

    def on_open(self, ws):
        self.master.after(0, lambda: self.update_status(f"Terhubung ke {SERVER_URL}", 'green'))
        self.master.after(0, lambda: self.display_message(f"--- Terhubung ke server WebSocket ---"))

    def on_message(self, ws, message):
        try:
            message_obj = json.loads(message)
            timestamp = message_obj.get('timestamp', time.strftime("%H:%M:%S"))
            data = message_obj.get('data', 'Pesan tidak terstruktur')
            
            display_text = f"[{timestamp}] {data}"
            
        except json.JSONDecodeError:
            display_text = f"[{time.strftime('%H:%M:%S')}] Pesan Mentah: {message}"

        # Penting: Semua pembaruan GUI harus dilakukan di main thread Tkinter
        self.master.after(0, lambda: self.display_message(display_text))

    def on_error(self, ws, error):
        self.master.after(0, lambda: self.update_status(f"Error: {error}", 'red'))
        self.master.after(0, lambda: self.display_message(f"*** Terjadi Kesalahan: {error} ***"))

    def on_close(self, ws, close_status_code, close_msg):
        self.master.after(0, lambda: self.update_status("Koneksi Ditutup", 'red'))
        self.master.after(0, lambda: self.display_message(f"--- Koneksi Ditutup ---"))


if __name__ == "__main__":
    # Inisialisasi main window Tkinter
    root = tk.Tk()
    app = WebSocketChatApp(root)
    
    # Jalankan loop utama GUI
    root.mainloop()