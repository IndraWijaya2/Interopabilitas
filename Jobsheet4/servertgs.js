const WebSocket = require('ws');
const wss = new WebSocket.Server({ port: 8080 });

// SOLUSI: Deklarasikan variabel clients sebagai Set untuk menyimpan koneksi
const clients = new Set();

wss.on('connection', (ws) => {
    console.log('Client terhubung');
    clients.add(ws); // Tambahkan client baru ke set

    // 1. Kirim pesan sambutan dengan timestamp
    const welcomeMessage = JSON.stringify({
        timestamp: new Date().toLocaleTimeString(),
        data: 'Selamat datang di WebSocket server!'
    });
    ws.send(welcomeMessage);

    // Menangani pesan dari client
    ws.on('message', (message) => {
        // Konversi Buffer ke String
        const msgString = message.toString();

        // 2. Buat objek pesan untuk broadcast
        const broadcastMessage = JSON.stringify({
            // Tambahkan nama client jika ada, di sini hanya menampilkan pesan
            timestamp: new Date().toLocaleTimeString(),
            data: msgString 
        });

        // 3. Lakukan Broadcast ke semua client yang terhubung
        clients.forEach(client => {
            if (client.readyState === WebSocket.OPEN) {
                // Kirim pesan ke semua client (termasuk pengirim)
                client.send(broadcastMessage); 
            }
        });

        console.log(`Pesan dari client (Client ${clients.size} ): ${msgString}`);
    });

    // Menangani jika koneksi ditutup
    ws.on('close', () => {
        console.log('Client terputus');
        clients.delete(ws); // Hapus client dari set
    });
});

console.log('WebSocket server berjalan di ws://localhost:8080');