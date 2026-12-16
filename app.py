from flask import Flask, render_template_string

app = Flask(__name__)

PAGE = """
<!doctype html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>AirWatch - Sample Website</title>
    <style>
        * { box-sizing: border-box; }
        body {
            margin: 0;
            font-family: Arial, sans-serif;
            background: #f3f6fb;
            color: #1f2937;
        }
        header {
            background: #123b5d;
            color: white;
            padding: 24px;
        }
        header h1 { margin: 0 0 6px; }
        main { max-width: 950px; margin: 32px auto; padding: 0 18px; }
        .intro, .card {
            background: white;
            border-radius: 14px;
            padding: 22px;
            box-shadow: 0 4px 16px rgba(20, 40, 70, .08);
        }
        .cards {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(190px, 1fr));
            gap: 16px;
            margin-top: 18px;
        }
        .value { font-size: 30px; font-weight: bold; color: #087e8b; }
        .note { color: #5b6472; line-height: 1.5; }
        footer { text-align: center; padding: 28px; color: #667085; }
    </style>
</head>
<body>
    <header>
        <h1>AirWatch</h1>
        <div>Sample Air Quality Monitoring Website</div>
    </header>
    <main>
        <section class="intro">
            <h2>Welcome to AirWatch</h2>
            <p class="note">
                This is a starter Flask website. The values below are sample
                placeholders, not live measurements or health advice.
            </p>
        </section>
        <section class="cards" aria-label="Sample dashboard values">
            <article class="card">
                <h3>Air Quality Index</h3>
                <div class="value">--</div>
                <p class="note">Connect your observations.csv data here.</p>
            </article>
            <article class="card">
                <h3>Neighborhoods</h3>
                <div class="value">--</div>
                <p class="note">Load neighborhood names from your dataset.</p>
            </article>
            <article class="card">
                <h3>Hotspots</h3>
                <div class="value">--</div>
                <p class="note">Connect your hotspot_detection.py module here.</p>
            </article>
        </section>
    </main>
    <footer>AirWatch sample project · Built with Python and Flask</footer>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(PAGE)

if __name__ == "__main__":
    # Debug mode is useful for local development only.
    app.run(host="127.0.0.1", port=5000, debug=True)
