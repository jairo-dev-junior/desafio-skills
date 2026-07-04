const { database } = require("../db/database");

class CourseModel {
  static listAll() {
    return database.listCourses();
  }

  static findById(courseId) {
    return database.findCourse(courseId);
  }

  static reserveSeat(courseId) {
    const course = database.findCourse(courseId);
    if (!course) {
      return null;
    }
    if (course.seats <= 0) {
      const error = new Error("course has no available seats");
      error.statusCode = 409;
      throw error;
    }
    const updated = { ...course, seats: course.seats - 1 };
    database.updateCourse(updated);
    return updated;
  }
}

module.exports = { CourseModel };
