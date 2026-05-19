// Incident Commander - Dashboard JavaScript

// API Base URL
const API_BASE = "";

// Fetch incidents from API
async function fetchIncidents(params = {}) {
    const query = new URLSearchParams(params).toString();
    const url = `${API_BASE}/api/incidents${query ? "?" + query : ""}`;
    
    try {
        const response = await fetch(url);
        const data = await response.json();
        return data;
    } catch (error) {
        console.error("Failed to fetch incidents:", error);
        return { incidents: [], total: 0 };
    }
}

// Fetch agent status
async function fetchAgentStatus() {
    try {
        const response = await fetch(`${API_BASE}/api/agents/status`);
        return await response.json();
    } catch (error) {
        console.error("Failed to fetch agent status:", error);
        return { agents: [] };
    }
}

// Fetch stats
async function fetchStats() {
    try {
        const response = await fetch(`${API_BASE}/api/incidents/stats/overview`);
        return await response.json();
    } catch (error) {
        console.error("Failed to fetch stats:", error);
        return {};
    }
}

// Format timestamp
function formatTime(timestamp) {
    if (!timestamp) return "N/A";
    const date = new Date(timestamp);
    return date.toLocaleTimeString();
}

// Format duration
function formatDuration(startTime) {
    if (!startTime) return "N/A";
    const start = new Date(startTime);
    const now = new Date();
    const diff = Math.floor((now - start) / 1000 / 60);
    
    if (diff < 60) return `${diff}m`;
    return `${Math.floor(diff / 60)}h ${diff % 60}m`;
}

// Severity colors
const severityColors = {
    P0: "#ef4444",
    P1: "#f97316",
    P2: "#f59e0b",
    P3: "#84cc16",
    P4: "#6b7280",
};

// Status colors
const statusColors = {
    detecting: "#3b82f6",
    triaging: "#f59e0b",
    investigating: "#ef4444",
    remediating: "#8b5cf6",
    postmortem: "#06b6d4",
    resolved: "#10b981",
};

// Initialize dashboard
document.addEventListener("DOMContentLoaded", () => {
    console.log("Incident Commander Dashboard loaded");
    
    // Auto-refresh data every 30 seconds
    setInterval(async () => {
        const stats = await fetchStats();
        updateStats(stats);
    }, 30000);
});

// Update stats display
function updateStats(stats) {
    const elements = document.querySelectorAll("[data-stat]");
    elements.forEach((el) => {
        const key = el.dataset.stat;
        if (stats[key] !== undefined) {
            el.textContent = stats[key];
        }
    });
}

// Create incident (modal or form)
async function createIncident(data) {
    try {
        const response = await fetch(`${API_BASE}/api/incidents`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify(data),
        });
        return await response.json();
    } catch (error) {
        console.error("Failed to create incident:", error);
        throw error;
    }
}
