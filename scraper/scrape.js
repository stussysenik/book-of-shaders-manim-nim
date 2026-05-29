const puppeteer = require('puppeteer');
const fs = require('fs');

async function scrape() {
    const browser = await puppeteer.launch();
    const page = await browser.newPage();
    await page.goto('https://thebookofshaders.com/01/');
    
    const content = await page.evaluate(() => {
        return Array.from(document.querySelectorAll('p, h2, h3')).map(el => ({
            tag: el.tagName.toLowerCase(),
            text: el.innerText
        }));
    });

    fs.writeFileSync('../content/scraped_chapter01.json', JSON.stringify(content, null, 2));
    await browser.close();
    console.log('Scraping complete.');
}

scrape();
