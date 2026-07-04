const { createApp } = require("./app");
const { loadSettings } = require("./config/settings");

const settings = loadSettings();
const app = createApp(settings);

app.listen(settings.port, () => {
  console.log(`ecommerce-api-legacy listening on ${settings.port}`);
});
