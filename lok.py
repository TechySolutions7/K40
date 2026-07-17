from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>7Alpha Learning</title>

    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <style>
        *{
            margin:0;
            padding:0;
            box-sizing:border-box;
        }

        body{
            font-family:Arial,sans-serif;
            height:100vh;
            display:flex;
            justify-content:center;
            align-items:center;
            background:#f5f5f5;
        }

        .btn{
            background:#1e88e5;
            color:white;
            text-decoration:none;
            padding:20px 40px;
            border-radius:12px;
            font-size:24px;
            font-weight:bold;
            transition:0.3s;
        }

        .btn:hover{
            transform:scale(1.05);
        }
    </style>
</head>
<body>

<a class="btn"
   href="https://sevenalpha.streamlit.app/"
   target="_blank">
   Open 7Alpha Learning
</a>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

if __name__ == "__main__":
    app.run(debug=True)
