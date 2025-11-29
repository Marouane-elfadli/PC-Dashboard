async function fetchData() {
    try {
        const response = await fetch('/api/config');
        const config = await response.json();

        const statusRes = await fetch('/api/status');
        const status = await statusRes.json();

        // Update text
        document.getElementById('cpu').querySelector('p').innerText = `${config.cpu_percent}% @ ${config.cpu_freq} MHz`;
        document.getElementById('ram').querySelector('p').innerText = `${config.ram_used} / ${config.ram_total} GB`;
        document.getElementById('storage').querySelector('p').innerText = `${config.storage_used} / ${config.storage_total} GB`;
        document.getElementById('status').querySelector('p').innerText = status.status;

        // Update bars
        document.getElementById('cpu-bar').style.width = `${config.cpu_percent}%`;
        document.getElementById('ram-bar').style.width = `${(config.ram_used/config.ram_total*100).toFixed(1)}%`;
        document.getElementById('storage-bar').style.width = `${(config.storage_used/config.storage_total*100).toFixed(1)}%`;

    } catch(err) {
        console.log("Erreur fetch:", err);
        document.getElementById('status').querySelector('p').innerText = "OFF";
    }
}

// Update toutes les 3 secondes
fetchData();
setInterval(fetchData, 3000);
