from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def home():
    return '''
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Dockerized Flask App</title>
        <style>
            body { font-family: Arial, sans-serif; text-align: center; padding: 60px; background: #f4f7f9; color: #333; }
            .card { background: white; padding: 40px; border-radius: 10px; box-shadow: 0 4px 12px rgba(0,0,0,0.1); max-width: 500px; margin: auto; }
            h1 { color: #0db7ed; }
        </style>
    </head>
    <body>
        <div class="card">
            <h1>Hello from Docker!</h1>
            <p>Your Python Flask web application is running smoothly inside a lightweight container.</p>
        </div>
    </body>
    </html>
    '''

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
