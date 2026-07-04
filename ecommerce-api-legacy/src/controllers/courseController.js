const { CourseModel } = require("../models/courseModel");

function listCourses(req, res, next) {
  try {
    res.json({ data: CourseModel.listAll() });
  } catch (error) {
    next(error);
  }
}

module.exports = { listCourses };
