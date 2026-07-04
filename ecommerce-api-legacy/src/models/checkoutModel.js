const { database } = require("../db/database");
const { CourseModel } = require("./courseModel");
const { UserModel } = require("./userModel");

class CheckoutModel {
  static create({ userId, courseId, coupon }) {
    const user = UserModel.findById(userId);
    const course = CourseModel.findById(courseId);

    if (!user) {
      const error = new Error("user not found");
      error.statusCode = 404;
      throw error;
    }
    if (!course) {
      const error = new Error("course not found");
      error.statusCode = 404;
      throw error;
    }

    const discount = coupon === "POS10" ? 0.1 : 0;
    const total = Number((course.price * (1 - discount)).toFixed(2));
    const reservedCourse = CourseModel.reserveSeat(courseId);

    const payment = database.createPayment({
      userId,
      courseId,
      amount: total,
      status: "approved"
    });
    const enrollment = database.createEnrollment({
      userId,
      courseId,
      paymentId: payment.id,
      status: "active"
    });

    return {
      enrollment,
      payment,
      course: {
        id: reservedCourse.id,
        title: reservedCourse.title,
        seats: reservedCourse.seats
      }
    };
  }

  static listEnrollments() {
    return database.listEnrollments();
  }
}

module.exports = { CheckoutModel };
