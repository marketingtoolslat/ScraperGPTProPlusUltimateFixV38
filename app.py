
from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse
from playwright.sync_api import sync_playwright

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
def home():
    return '''
    <html>
        <body>
            <h2>Scraper Facebook Ads Library (Playwright)</h2>
            <form action='/scrape' method='post'>
                <input name='url' type='text' placeholder='URL de Facebook Ads Library' style='width:400px' required />
                <input type='submit' value='Scrapear!'/>
            </form>
        </body>
    </html>
    '''

@app.post("/scrape", response_class=HTMLResponse)
def scrape(url: str = Form(...)):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(url, timeout=60000)
        page.wait_for_timeout(5000)
        title = page.title()
        browser.close()
    return f"<h3>Scraping completado</h3><b>Título:</b> {title}<br><a href='/'>Volver</a>"
