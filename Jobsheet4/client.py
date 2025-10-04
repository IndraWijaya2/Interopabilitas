import websocket
import threading
import time
import json

def on_message(ws, message):
    """Menangani pesan yang diterima dari server."""
    try:
        # Pesan dari server sekarang adalah JSON
        message_obj = json.loads(message)
        timestamp = message_obj.get('timestamp', time.strftime("%H:%M:%S"))
        data = message_obj.get('data', 'Pesan tidak terstruktur')
        print(f"[{timestamp}] Pesan dari Server: {data}")
    except json.JSONDecodeError:
        # Tangani pesan non-JSON 
        print(f"[{time.strftime('%H:%M:%S')}] Pesan Mentah: {message}")

def on_error(ws, error):
    """Menangani kesalahan koneksi."""
    print(f"Terjadi Kesalahan: {error}")

def on_close(ws, close_status_code, close_msg):
    """Menangani penutupan koneksi."""
    print("Koneksi WebSocket ditutup")

def on_open(ws):
    """Menangani koneksi yang berhasil."""
    print("Koneksi WebSocket berhasil dibuka. Ketik pesan (atau 'exit' untuk keluar):")

    def run(*args):
        # Fungsi untuk mengirim pesan dari input konsol
        while True:
            try:
                message = input()
                if message.lower() == 'exit':
                    ws.close()
                    break
                ws.send(message)
            except EOFError:
                ws.close()
                break
            except websocket.WebSocketConnectionClosedException:
                break

    # Jalankan thread input untuk mencegah pemblokiran thread utama
    threading.Thread(target=run).start()

if __name__ == "__main__":
    # websocket.enableTrace(True)
    
    # Buat instance WebSocketApp
    ws = websocket.WebSocketApp("ws://192.168.0.105:8080",
                                on_open=on_open,
                                on_message=on_message,
                                on_error=on_error,
                                on_close=on_close)

    # Jalankan koneksi di thread utama
    ws.run_forever()