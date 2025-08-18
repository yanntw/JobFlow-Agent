# app/main.py
from fastapi import FastAPI, Response
from fastapi.responses import HTMLResponse

app = FastAPI(title="JobFlow Agent", version="0.1.0")

@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <html>
      <head><title>JobFlow Agent</title></head>
      <body style="font-family: sans-serif; padding: 2rem;">
        <h1>JobFlow Agent API</h1>
        <p>✅ Server is running.</p>
        <ul>
          <li>Health check: <a href="/health">/health</a></li>
          <li>API docs: <a href="/docs">/docs</a></li>
        </ul>
      </body>
    </html>
    """

@app.get("/health")
def health():
    return {"status": "ok", "service": "JobFlow Agent API"}

# Optional: avoid a 404 for /favicon.ico
@app.get("/favicon.ico")
def favicon():
    return Response(status_code=204)  # no icon for now

