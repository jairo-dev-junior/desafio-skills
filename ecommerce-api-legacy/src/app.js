const express = require("express");
const { loadSettings } = require("./config/settings");
const { errorHandler } = require("./middlewares/errorHandler");
const { router } = require("./views/routes");

function createApp(settings = loadSettings()) {
  const app = express();
  app.locals.settings = settings;
  app.use(express.json());
  app.use(router);
  app.use(errorHandler);
  return app;
}

module.exports = { createApp };
