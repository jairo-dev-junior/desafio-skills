const crypto = require("crypto");

function loadSettings() {
  return {
    port: Number(process.env.PORT || 3000),
    jwtSecret: process.env.JWT_SECRET || crypto.randomBytes(32).toString("hex"),
    nodeEnv: process.env.NODE_ENV || "development"
  };
}

module.exports = { loadSettings };
