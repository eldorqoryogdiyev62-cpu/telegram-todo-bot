from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <html>
        <head>
            <title>My Telegram Bot</title>
            <style>
                body {
                    background: #0f172a;
                    color: white;
                    font-family: Arial;
                    text-align: center;
                    padding-top: 100px;
                }

                h1 {
                    font-size: 50px;
                }

                p {
                    font-size: 22px;
                }

                button {
                    background: #38bdf8;
                    border: none;
                    padding: 15px 30px;
                    border-radius: 10px;
                    font-size: 20px;
                    cursor: pointer;
                }

                button:hover {
                    background: #0ea5e9;
                }
            </style>
        </head>

        <body>
            <h1>🚀 Telegram TODO Bot</h1>
            <p>Python + Flask Website</p>

            <button>
                Telegram Bot
            </button>
        </body>
    </html>
    """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
