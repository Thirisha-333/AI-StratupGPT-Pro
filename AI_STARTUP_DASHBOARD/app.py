import sqlite3
import random
import matplotlib.pyplot as plt
import os
from flask import Flask, render_template, request, send_file
from reportlab.pdfgen import canvas

app = Flask(__name__)


# ---------------- DATABASE ----------------

def create_db():

    conn = sqlite3.connect("startup.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS startups (

        id INTEGER PRIMARY KEY AUTOINCREMENT,
        industry TEXT,
        idea TEXT,
        success INTEGER,
        health INTEGER,
        revenue INTEGER,
        score REAL

    )
    """)

    conn.commit()
    conn.close()


create_db()


# ---------------- HOME ----------------

@app.route("/")
def home():
    return render_template("index.html")


# ---------------- GENERATE ----------------

@app.route("/generate", methods=["POST"])
def generate():

    industry = request.form["industry"]
    interest = request.form["interest"]
    budget = int(request.form["budget"])
    team = int(request.form["team"])

    startup_types = [
        "Analytics Platform",
        "Marketplace",
        "Recommendation Engine",
        "Automation System",
        "AI Assistant"
    ]

    gaps = [
        "No rural market coverage",
        "No personalization available",
        "Poor customer support",
        "Lack of AI integration"
    ]

    opportunities = [
        "Rural Market",
        "Freelancers",
        "Students",
        "Small Businesses"
    ]

    failures = [
        "Low Customer Growth",
        "Technology Failure",
        "Funding Issues",
        "Strong Competition"
    ]

    idea = f"AI-driven {industry} {random.choice(startup_types)}"

    success = random.randint(40, 95)
    health = random.randint(70, 100)
    revenue = random.randint(5, 100)

    gap = random.choice(gaps)
    failure = random.choice(failures)
    hidden = random.choice(opportunities)

    collision = random.randint(10, 90)

    # AI Recommendations

    recommendations = []

    if success < 60:
        recommendations.append(
            "Increase Marketing Budget"
        )

    if team < 5:
        recommendations.append(
            "Expand Team Size"
        )

    if budget < 500000:
        recommendations.append(
            "Seek Additional Funding"
        )

    if collision > 70:
        recommendations.append(
            "Differentiate Product Features"
        )

    if len(recommendations) == 0:
        recommendations.append(
            "Startup Strategy Looks Strong"
        )

    strength = "Scalable Solution"
    weakness = "Brand Awareness Issues"
    opportunity = "Growing Market Demand"
    threat = "Strong Competitors"

    year1 = revenue
    year3 = revenue * 3
    year5 = revenue * 5

    overall_score = round(
        (success + health + revenue) / 3,
        2
    )

    if overall_score >= 85:
        grade = "🔥 HIGH POTENTIAL"
    elif overall_score >= 70:
        grade = "✅ GOOD STARTUP"
    else:
        grade = "⚠ NEEDS IMPROVEMENT"

    # Save to Database

    conn = sqlite3.connect("startup.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO startups
    (
        industry,
        idea,
        success,
        health,
        revenue,
        score
    )
    VALUES (?, ?, ?, ?, ?, ?)
    """,
    (
        industry,
        idea,
        success,
        health,
        revenue,
        overall_score
    ))

    conn.commit()
    conn.close()

    # Create Pie Chart

    labels = ["Success", "Risk"]
    sizes = [success, 100 - success]

    plt.figure(figsize=(4, 4))

    plt.pie(
        sizes,
        labels=labels,
        autopct="%1.1f%%"
    )

    plt.savefig("static/chart.png")

    plt.close()

    return render_template(
        "result.html",
        idea=idea,
        success=success,
        health=health,
        revenue=revenue,
        gap=gap,
        strength=strength,
        weakness=weakness,
        opportunity=opportunity,
        threat=threat,
        failure=failure,
        hidden=hidden,
        collision=collision,
        year1=year1,
        year3=year3,
        year5=year5,
        overall_score=overall_score,
        grade=grade,
        recommendations=recommendations
    )

# ---------------- PDF DOWNLOAD ----------------

@app.route("/download_pdf")
def download_pdf():

    conn = sqlite3.connect("startup.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM startups ORDER BY id DESC LIMIT 1"
    )

    row = cursor.fetchone()

    conn.close()

    pdf_file = "startup_report.pdf"

    c = canvas.Canvas(pdf_file)

    y = 800

    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, y, "STARTUPGPT REPORT")

    y -= 40

    c.setFont("Helvetica", 12)

    c.drawString(50, y, f"Industry : {row[1]}")
    y -= 25

    c.drawString(50, y, f"Startup Idea : {row[2]}")
    y -= 25

    c.drawString(50, y, f"Success Probability : {row[3]}%")
    y -= 25

    c.drawString(50, y, f"Health Score : {row[4]}")
    y -= 25

    c.drawString(50, y, f"Revenue Forecast : {row[5]} Lakhs")
    y -= 25

    c.drawString(50, y, f"Overall Score : {row[6]}")
    y -= 40

    c.drawString(50, y, "Generated by StartupGPT Dashboard")

    c.save()

    return send_file(
        pdf_file,
        as_attachment=True
    )


# ---------------- REPORTS ----------------

@app.route("/reports")
def reports():

    conn = sqlite3.connect("startup.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM startups ORDER BY id DESC"
    )

    data = cursor.fetchall()

    conn.close()

    return render_template(
        "reports.html",
        data=data
    )


# ---------------- RUN ----------------

if __name__ == "__main__":
    app.run(debug=True)