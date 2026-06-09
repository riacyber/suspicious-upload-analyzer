from flask import Flask, request
import hashlib

app = Flask(__name__)

@app.route('/')
def home():
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Suspicious Upload Analyzer</title>
    </head>
    <body style="font-family: Arial; max-width: 700px; margin: 40px auto;">

        <h1>🛡️ Suspicious Upload Analyzer</h1>

        <p>Upload a file for a basic security analysis.</p>

        <form method="POST" action="/upload" enctype="multipart/form-data">

            <input type="file" name="file" required><br><br>

            <input type="submit" value="Analyze File">

        </form>

    </body>
    </html>
    '''

@app.route('/upload', methods=['POST'])
def upload():

    uploaded_file = request.files['file']

    file_contents = uploaded_file.read()

    file_size = len(file_contents)

    file_hash = hashlib.sha256(file_contents).hexdigest()

    uploaded_file.seek(0)

    filename = uploaded_file.filename

    mime_type = uploaded_file.content_type

    dangerous_extensions = ['.exe', '.bat', '.scr', '.msi']

    verdict = "✅ Likely Safe"

    reasons = []

    risk_score = 0

    for ext in dangerous_extensions:

        if filename.endswith(ext):

            verdict = "❌ Dangerous File"

            risk_score += 50

            reasons.append(f"Dangerous extension detected: {ext}")

    if filename.count('.') > 1:

        reasons.append("Double extension detected")

        risk_score += 20

        if verdict != "❌ Dangerous File":

            verdict = "⚠️ Suspicious File"

    if filename.endswith(".jpg") or filename.endswith(".jpeg"):

        if not mime_type.startswith("image/"):

            reasons.append("File extension does not match MIME type")

            risk_score += 30

            if verdict == "✅ Likely Safe":

                verdict = "⚠️ Suspicious File"
    
    if not reasons:
            reasons.append("No suspicious indicators detected.")

    if risk_score >= 50:
        risk_level = "🔴 High Risk"

    elif risk_score >= 20:
        risk_level = "🟡 Medium Risk"

    else:
        risk_level = "🟢 Low Risk"   

    return f"""
    <h2>{verdict}</h2>

    <p><strong>Filename:</strong> {filename}</p>

    <p><strong>SHA-256 Hash:</strong> {file_hash}</p>

    <p><strong>File Size:</strong> {file_size} bytes</p>

    <p><strong>Risk Assessment:</strong> {risk_level} ({risk_score} points)</p>

    <p><strong>MIME Type:</strong> {mime_type}</p>

    <p><strong>Analysis Results:</strong></p>

    <ul>
        {''.join(f"<li>{reason}</li>" for reason in reasons)}
    </ul>
    """

if __name__ == '__main__':
    app.run(debug=True)