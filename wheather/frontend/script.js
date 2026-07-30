const API_URL = "http://localhost:8000";

// Handle Login
async function login() {
    const u = document.getElementById("username").value;
    const p = document.getElementById("password").value;
    
    if(!u || !p) return alert("Fill all fields");

    const res = await fetch(`${API_URL}/auth/login`, {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({username: u, password: p})
    });

    if(res.ok) {
        const data = await res.json();
        localStorage.setItem("token", data.access_token);
        window.location.href = "dashboard.html";
    } else {
        alert("Login failed. Check credentials.");
    }
}

// Handle Signup
async function signup() {
    const u = document.getElementById("username").value;
    const p = document.getElementById("password").value;

    if(!u || !p) return alert("Fill all fields");

    const res = await fetch(`${API_URL}/auth/signup`, {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({username: u, password: p})
    });

    if(res.ok) {
        alert("Registration complete. You can now login.");
        window.location.href = "login.html";
    } else {
        const err = await res.json();
        alert(err.detail || "Signup failed");
    }
}

// Logout
function logout() {
    localStorage.removeItem("token");
    window.location.href = "login.html";
}

// Fetch Narrative
async function generateNarrative() {
    const loc = document.getElementById("loc").value;
    const token = localStorage.getItem("token");

    if(!token) return window.location.href = "login.html";
    if(!loc) return alert("Please enter a location");

    document.getElementById("results").style.display = "flex";
    document.getElementById("narrative-out").innerText = "Analyzing telemetry...";

    try {
        const payload = {
            location_name: loc || "Unknown"
        };

        const res = await fetch(`${API_URL}/api/generate-narrative`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "Authorization": `Bearer ${token}`
            },
            body: JSON.stringify(payload)
        });

        if(res.status === 401) {
            alert("Session expired");
            return logout();
        }

        const data = await res.json();
        
        // Update anti-gravity cards
        document.getElementById("val-temp").innerText = data.analysis.avg_temperature + "°C";
        document.getElementById("val-precip").innerText = data.analysis.total_precipitation + "mm";
        document.getElementById("val-humid").innerText = data.analysis.avg_humidity + "%";
        document.getElementById("val-aqi").innerText = data.analysis.aqi_status;
        
        const risk = data.analysis.risk_level;
        const riskEl = document.getElementById("val-risk");
        const riskCard = document.getElementById("risk-card");
        riskEl.innerText = risk;
        
        // Dynamic Risk colors
        if(risk === "High") {
            riskCard.style.borderColor = "#ff453a";
            riskEl.style.color = "#ff453a";
        } else if (risk === "Moderate") {
            riskCard.style.borderColor = "#ffd60a";
            riskEl.style.color = "#ffd60a";
        } else {
            riskCard.style.borderColor = "#32d74b";
            riskEl.style.color = "#32d74b";
        }

        // Narrative
        document.getElementById("narrative-out").innerText = data.narrative;
        
        // Alerts
        const alertBox = document.getElementById("alert-box");
        if(risk === "High") {
            alertBox.style.display = "block";
            alertBox.innerText = "WARNING: " + (data.analysis.smart_warning || "Critical environmental hazards detected.");
        } else {
            alertBox.style.display = "none";
        }

    } catch (e) {
        console.error(e);
        document.getElementById("narrative-out").innerText = "Connection to telemetry failed.";
    }
}

// On Dashboard Load Check Auth
if(window.location.pathname.includes("dashboard.html")) {
    if(!localStorage.getItem("token")) {
        window.location.href = "login.html";
    } else {
        // Setup Debounced Auto-Fetch for Location
        const locInput = document.getElementById("loc");
        if (locInput) {
            let typingTimer;
            const doneTypingInterval = 1000; // 1 second

            // Only fetch on Enter key or Submit button click to prevent LLM spam

            locInput.addEventListener('keydown', (e) => {
                if (e.key === 'Enter') {
                    e.preventDefault();
                    clearTimeout(typingTimer);
                    if (locInput.value.trim().length > 0) {
                        generateNarrative();
                    }
                }
            });
        }
    }
}

// Geolocation
function useCurrentLocation() {
    if (navigator.geolocation) {
        document.getElementById("loc").value = "Detecting...";
        navigator.geolocation.getCurrentPosition(async (position) => {
            const lat = position.coords.latitude;
            const lon = position.coords.longitude;
            
            try {
                const res = await fetch(`https://api.bigdatacloud.net/data/reverse-geocode-client?latitude=${lat}&longitude=${lon}&localityLanguage=en`);
                const data = await res.json();
                const locName = data.city || data.locality || data.principalSubdivision || "Current Location";
                document.getElementById("loc").value = locName;
                generateNarrative(); // Auto-fetch results
            } catch(e) {
                console.error("Reverse geocoding failed", e);
                document.getElementById("loc").value = "Current Location";
                generateNarrative(); // Auto-fetch results
            }
        }, () => {
            alert("Geolocation permission denied or failed.");
            document.getElementById("loc").value = "";
        });
    } else {
        alert("Geolocation is not supported by this browser.");
    }
}
