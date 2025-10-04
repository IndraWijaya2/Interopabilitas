const WebSocket = require('ws'); 
// Membuat server WebSocket pada port 8080 
const wss = new WebSocket.Server({ port: 8080 }); 
wss.on('connection', (ws) => { 
 console.log('Client terhubung'); 
 // Mengirim pesan ke client setelah terkoneksi 
 ws.send('Selamat datang di WebSocket server!'); 
 // Menangani pesan dari client 
 ws.on('message', (message) => { 
 console.log(`Pesan dari client: ${message}`); 
 // Kirim balik pesan ke client 
 ws.send(`Server menerima: ${message}`); 
 });
 // Menangani jika koneksi ditutup 
 ws.on('close', () => { 
 console.log('Client terputus'); 
 }); 
}); 
console.log('WebSocket server berjalan di ws://localhost:8080'); 
