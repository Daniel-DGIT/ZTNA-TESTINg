from flask import Flask, render_template_string, request, send_file
import io

app = Flask(__name__)

BASE_HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Daniel's Private Application</title>
    <style>
        body {
            font-family: "Segoe UI", Arial, sans-serif;
            margin: 40px;
            background-color: #f6f6f6;
            color: #333;
        }
        header {
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        header a.title {
            text-decoration: none;
            color: #000;
        }
        nav a {
            margin-left: 20px;
            text-decoration: none;
            font-weight: 600;
            color: #5a2d82;
        }
        nav a:hover {
            text-decoration: underline;
        }
        .container {
            background: white;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 6px 20px rgba(0,0,0,0.06);
            margin-top: 30px;
        }
        h3 {
            margin-top: 0;
            color: #4b2566;
        }
        .cards {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
            gap: 20px;
            margin-top: 20px;
        }
        .card {
            border: 1px solid #ddd;
            border-radius: 8px;
            padding: 20px;
            background-color: #fff;
            cursor: pointer;
            transition: box-shadow 0.2s ease, transform 0.2s ease;
        }
        .card:hover {
            box-shadow: 0 8px 24px rgba(0,0,0,0.08);
            transform: translateY(-3px);
        }
        .card h4 {
            margin: 0 0 10px 0;
            color: #4b2566;
        }
        table {
            border-collapse: collapse;
            width: 100%;
            margin-top: 20px;
            font-size: 14px;
        }
        th {
            background-color: #f0e9f7;
            color: #4b2566;
        }
        th, td {
            border: 1px solid #ddd;
            padding: 10px;
            text-align: left;
        }
        a.download {
            display: inline-block;
            margin-top: 10px;
            margin-bottom: 10px;
            font-weight: bold;
            color: #5a2d82;
            text-decoration: none;
        }
        a.download:hover {
            text-decoration: underline;
        }
        button {
            margin-top: 10px;
            padding: 8px 14px;
            background-color: #5a2d82;
            color: white;
            border: none;
            border-radius: 4px;
            cursor: pointer;
        }
        button:hover {
            background-color: #472263;
        }
    </style>
</head>
<body>

<header>
    <a href="/" class="title"><h2>Daniel's Private Application</h2></a>
    <nav>
        <a href="/">Sensitive Data</a>
        <a href="/upload">Upload Data</a>
    </nav>
</header>

<div class="container">
{{ content | safe }}
</div>

</body>
</html>
"""

@app.route("/")
def home():
    content = """
    <h3>Sensitive Data</h3>
    <p>Select a category below to view and test sensitive data controls.</p>

    <div class="cards">
        <div class="card" onclick="location.href='/pci'">
            <h4>PCI DSS</h4>
            <p>Payment card data for DLP download and inspection tests.</p>
        </div>

        <div class="card" onclick="location.href='/pii'">
            <h4>Personal Identifiable Information</h4>
            <p>PII records for testing Netskope DLP policies.</p>
        </div>
    </div>
    """
    return render_template_string(BASE_HTML, content=content)

@app.route("/pci")
def pci():
    content = """
    <h3>PCI DSS Records</h3>
    <p>Credit card data used for DLP policy testing.</p>

    <a class="download" href="/download/pci">Download PCI Records</a>

    <table>
        <tr><th>Name</th><th>Card Number</th><th>Type</th><th>Expiry</th></tr>
        <tr><td>Jeremy Pratt</td><td>4539 0256 0897 3200</td><td>Visa</td><td>03/26</td></tr>
        <tr><td>Olivia FitzRoy</td><td>5583 4521 7866 0840</td><td>MasterCard</td><td>11/25</td></tr>
        <tr><td>Aidan Bronner</td><td>4916 5542 0203 9830</td><td>Visa</td><td>08/26</td></tr>
        <tr><td>Jett Lay</td><td>5293 2474 0058 8170</td><td>MasterCard</td><td>02/27</td></tr>
        <tr><td>Jonathan Lilly</td><td>4929 8547 5967 0190</td><td>Visa</td><td>10/26</td></tr>
        <tr><td>Timothy Provan</td><td>4916 3377 4423 9220</td><td>Visa</td><td>10/25</td></tr>
        <tr><td>Beau Ida</td><td>4532 2935 6152 3070</td><td>Visa</td><td>08/26</td></tr>
        <tr><td>Naomi Kent</td><td>5354 6719 2298 6143</td><td>MasterCard</td><td>09/25</td></tr>
        <tr><td>Lucas Morel</td><td>4024 0071 3412 9981</td><td>Visa</td><td>04/27</td></tr>
        <tr><td>Emma Stone</td><td>5199 1203 4871 6509</td><td>MasterCard</td><td>01/26</td></tr>
    </table>
    """
    return render_template_string(BASE_HTML, content=content)

@app.route("/pii")
def pii():
    content = """
    <h3>PII Records</h3>
    <p>Personally identifiable information for DLP inspection.</p>

    <a class="download" href="/download/pii">Download PII Records</a>

    <table>
        <tr><th>Name</th><th>Email</th><th>Phone</th><th>Country</th></tr>
        <tr><td>Daniel Smith</td><td>daniel.smith@example.com</td><td>+2348012345678</td><td>Nigeria</td></tr>
        <tr><td>Sarah Johnson</td><td>sarah.j@example.com</td><td>+447911123456</td><td>UK</td></tr>
        <tr><td>Michael Brown</td><td>m.brown@example.com</td><td>+14155552671</td><td>USA</td></tr>
        <tr><td>Amina Bello</td><td>amina.bello@example.com</td><td>+2348098765432</td><td>Nigeria</td></tr>
        <tr><td>Jean Dupont</td><td>jean.dupont@example.fr</td><td>+33612345678</td><td>France</td></tr>
        <tr><td>Fatima Zahra</td><td>fatima.z@example.ma</td><td>+212612345678</td><td>Morocco</td></tr>
        <tr><td>Carlos Mendez</td><td>c.mendez@example.mx</td><td>+5215512345678</td><td>Mexico</td></tr>
        <tr><td>Anna Müller</td><td>anna.mueller@example.de</td><td>+4915112345678</td><td>Germany</td></tr>
        <tr><td>Li Wei</td><td>li.wei@example.cn</td><td>+8613812345678</td><td>China</td></tr>
        <tr><td>Sofia Rossi</td><td>sofia.rossi@example.it</td><td>+393331234567</td><td>Italy</td></tr>
    </table>
    """
    return render_template_string(BASE_HTML, content=content)

@app.route("/upload", methods=["GET", "POST"])
def upload():
    content = """
    <h3>Upload Data</h3>
    <p>Use this page to demonstrate upload blocking via Netskope DLP.</p>

    <form method="POST" enctype="multipart/form-data">
        <input type="file" name="file"><br>
        <button type="submit">Upload</button>
    </form>
    """
    if request.method == "POST":
        content += "<p><strong>File upload attempted.</strong></p>"

    return render_template_string(BASE_HTML, content=content)

@app.route("/download/pci")
def download_pci():
    csv_data = """Name,Card Number,Card Type,Expiry
Jeremy Pratt,4539 0256 0897 3200,Visa,03/26
Olivia FitzRoy,5583 4521 7866 0840,MasterCard,11/25
Aidan Bronner,4916 5542 0203 9830,Visa,08/26
Jett Lay,5293 2474 0058 8170,MasterCard,02/27
Jonathan Lilly,4929 8547 5967 0190,Visa,10/26
Timothy Provan,4916 3377 4423 9220,Visa,10/25
Beau Ida,4532 2935 6152 3070,Visa,08/26
Naomi Kent,5354 6719 2298 6143,MasterCard,09/25
Lucas Morel,4024 0071 3412 9981,Visa,04/27
Emma Stone,5199 1203 4871 6509,MasterCard,01/26
"""
    return send_file(
        io.BytesIO(csv_data.encode("utf-8")),
        as_attachment=True,
        download_name="pci_records.csv",
        mimetype="text/csv"
    )
@app.route("/download/pii")
def download_pii():
    csv_data = """Name,Email,Phone,Country
Daniel Smith,daniel.smith@example.com,+2348012345678,Nigeria
Sarah Johnson,sarah.j@example.com,+447911123456,UK
Michael Brown,m.brown@example.com,+14155552671,USA
Amina Bello,amina.bello@example.com,+2348098765432,Nigeria
Jean Dupont,jean.dupont@example.fr,+33612345678,France
Fatima Zahra,fatima.z@example.ma,+212612345678,Morocco
Carlos Mendez,c.mendez@example.mx,+5215512345678,Mexico
Anna Müller,anna.mueller@example.de,+4915112345678,Germany
Li Wei,li.wei@example.cn,+8613812345678,China
Sofia Rossi,sofia.rossi@example.it,+393331234567,Italy
"""
    return send_file(
        io.BytesIO(csv_data.encode("utf-8")),
        as_attachment=True,
        download_name="pii_records.csv",
        mimetype="text/csv"
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
