const express = require("express");
const { checkout, listEnrollments } = require("../controllers/checkoutController");
const { listCourses } = require("../controllers/courseController");

const router = express.Router();

router.get("/health", (req, res) => {
  res.json({ status: "ok", service: "ecommerce-api-legacy" });
});
router.get("/courses", listCourses);
router.post("/checkout", checkout);
router.get("/enrollments", listEnrollments);

module.exports = { router };
