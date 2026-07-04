const { CheckoutModel } = require("../models/checkoutModel");

function checkout(req, res, next) {
  try {
    const { userId, courseId, coupon } = req.body || {};
    if (!Number.isInteger(userId) || !Number.isInteger(courseId)) {
      const error = new Error("userId and courseId must be integers");
      error.statusCode = 400;
      throw error;
    }

    const result = CheckoutModel.create({ userId, courseId, coupon });
    res.status(201).json({ data: result });
  } catch (error) {
    next(error);
  }
}

function listEnrollments(req, res, next) {
  try {
    res.json({ data: CheckoutModel.listEnrollments() });
  } catch (error) {
    next(error);
  }
}

module.exports = { checkout, listEnrollments };
