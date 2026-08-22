const puppeteer = require("puppeteer");
const cheerio = require("cheerio");

async function scrapePoints() {
  const browser = await puppeteer.launch();
  const page = await browser.newPage();
  await page.goto("https://ourecycler.fr/point-tri-selectif.php#_b", {
    waitUntil: "networkidle2",
  });

  const content = await page.content();
  const $ = cheerio.load(content);

  const points = [];

  $(".leaflet-marker-icon").each((index, element) => {
    const lat = $(element).attr("data-lat");
    const lng = $(element).attr("data-lng");
    const name = $(element).attr("data-name"); // Change this according to the actual attribute used

    points.push({ name, lat, lng });
  });

  await browser.close();
  return points;
}

scrapePoints()
  .then((points) => {
    console.log(points);
  })
  .catch((err) => {
    console.error(err);
  });
