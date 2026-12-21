"""
Flask web dashboard for Crypto Income Monitor.
Provides wallet monitoring, reports, and notifications.
"""

from flask import Flask, render_template_string, jsonify
from crypto_agent import read_addresses, analyze_wallet, generate_report
from scheduler import run_monitor

app = Flask(__name__)


def get_all_results():
    """Get analysis results for all wallets."""
    addresses = read_addresses("ADDRESSES.txt")
    results = []
    for address in addresses:
        network_info = {"network": "ethereum"}
        result = analyze_wallet(address, network_info.get("network", "ethereum"))
        results.append(result)
    return results


def get_summary():
    """Get summary statistics."""
    addresses = read_addresses("ADDRESSES.txt")
    if not addresses:
        return {"total_wallets": 0, "total_opportunities": 0}

    results = []
    for address in addresses:
        network_info = {"network": "ethereum"}
        result = analyze_wallet(address, network_info.get("network", "ethereum"))
        results.append(result)

    total_opportunities = sum(len(r.get("opportunities", [])) for r in results)
    return {
        "total_wallets": len(results),
        "total_opportunities": total_opportunities,
        "wallets_with_opportunities": sum(
            1 for r in results if r.get("opportunities")
        ),
    }


@app.route("/")
def index():
    """Main dashboard page."""
    summary = get_summary()
    return render_template_string("""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Crypto Income Monitor - Dashboard</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 20px; background: #f5f5f5; }
        .container { max-width: 900px; margin: 0 auto; background: white; padding: 20px; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }
        h1 { color: #2c3e50; }
        .stats { display: flex; gap: 20px; margin: 15px 0; }
        .stat-card { background: #ecf0f1; padding: 15px; border-radius: 6px; flex: 1; text-align: center; }
        .stat-value { font-size: 28px; font-weight: bold; color: #27ae60; }
        .stat-label { color: #7f8c8d; font-size: 14px; }
        table { width: 100%; border-collapse: collapse; margin-top: 15px; }
        th, td { padding: 10px; text-align: left; border-bottom: 1px solid #ddd; }
        th { background: #34495e; color: white; }
        tr:hover { background: #f8f9fa; }
        .btn { background: #3498db; color: white; padding: 6px 12px; border: none; border-radius: 4px; cursor: pointer; font-size: 14px; }
        .btn:hover { background: #2980b9; }
    </style>
</head>
<body>
    <div class="container">
        <h1>🚀 Crypto Income Monitor</h1>
        <p>Automated monitoring of cryptocurrency income opportunities</p>

        <div class="stats">
            <div class="stat-card">
                <div class="stat-value">{{ summary.total_wallets }}</div>
                <div class="stat-label">Wallets</div>
            </div>
            <div class="stat-card">
                <div class="stat-value">{{ summary.total_opportunities }}</div>
                <div class="stat-label">Opportunities</div>
            </div>
            <div class="stat-card">
                <div class="stat-value">{{ summary.wallets_with_opportunities }}</div>
                <div class="stat-label">With Opportunities</div>
            </div>
        </div>

        <h2>Wallet Status</h2>
        <table>
            <thead>
                <tr>
                    <th>Wallet Address</th>
                    <th>Network</th>
                    <th>Opportunities</th>
                    <th>Status</th>
                </tr>
            </thead>
            <tbody>
                {% for wallet in wallets %}
                <tr>
                    <td><code>{{ wallet.address }}</code></td>
                    <td>{{ wallet.network }}</td>
                    <td>{{ wallet.opportunities|length }}</td>
                    <td>
                        {% if wallet.opportunities %}
                            <span style="color: #27ae60; font-weight: bold;">✅ Active</span>
                        {% else %}
                            <span style="color: #95a5a6;">⏭️ No opportunities</span>
                        {% endif %}
                    </td>
                </tr>
                {% endfor %}
            </tbody>
        </table>

        <h2>Recent Opportunities</h2>
        <div id="opportunities">
            {% if opportunities %}
                <ul style="padding-left: 20px;">
                {% for opp in opportunities %}
                    <li><strong>{{ opp.type }}</strong>: {{ opp.protocol }} - {{ opp.description }}<br>
                        <a href="{{ opp.url }}">View</a></li>
                {% endfor %}
                </ul>
            {% else %}
                <p>No opportunities found at this time.</p>
            {% endif %}
        </div>

        <h2>Actions</h2>
        <p><strong>Run manual analysis:</strong> <a href="/run" class="btn">Run Now</a></p>
        <p><strong>View full report:</strong> <a href="/report" class="btn">Download Report</a></p>
    </div>
</body>
</html>
""", summary=summary, wallets=[], opportunities=[])


@app.route("/wallets")
def wallets():
    """API endpoint for wallet data."""
    results = get_all_results()
    return jsonify(results)


@app.route("/summary")
def summary():
    """API endpoint for summary statistics."""
    return jsonify(get_summary())


@app.route("/report")
def report():
    """Generate and display the analysis report."""
    results = get_all_results()
    report_text = generate_report(results)
    return render_template_string("""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Crypto Income Report</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 20px; background: #f5f5f5; }
        .container { max-width: 900px; margin: 0 auto; background: white; padding: 20px; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }
        h1 { color: #2c3e50; }
        .report { white-space: pre-wrap; line-height: 1.6; }
    </style>
</head>
<body>
    <div class="container">
        <h1>Crypto Income Monitor - Analysis Report</h1>
        <pre class="report">{{ report }}</pre>
        <p style="margin-top: 20px;"><a href="/" class="btn">Back to Dashboard</a></p>
    </div>
</body>
</html>
""", report=report_text)


@app.route("/run")
def run():
    """Run the monitor and return results."""
    results = run_monitor(load_config())
    return jsonify(results)


def load_config():
    """Load configuration (minimal version)."""
    import json
    try:
        with open("config.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
