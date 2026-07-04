const state = {
  courses: [
    { id: 1, title: "Arquitetura MVC", price: 199.9, seats: 20 },
    { id: 2, title: "APIs Seguras", price: 249.9, seats: 15 },
    { id: 3, title: "Refatoracao Legacy", price: 299.9, seats: 10 }
  ],
  users: [
    { id: 1, name: "Carla Souza", email: "carla@example.com" },
    { id: 2, name: "Diego Alves", email: "diego@example.com" }
  ],
  enrollments: [],
  payments: []
};

function clone(value) {
  return JSON.parse(JSON.stringify(value));
}

const database = {
  listCourses() {
    return clone(state.courses);
  },

  findCourse(courseId) {
    return clone(state.courses.find((course) => course.id === courseId));
  },

  updateCourse(course) {
    const index = state.courses.findIndex((item) => item.id === course.id);
    state.courses[index] = { ...course };
  },

  findUser(userId) {
    return clone(state.users.find((user) => user.id === userId));
  },

  createPayment(payment) {
    const created = { id: state.payments.length + 1, ...payment };
    state.payments.push(created);
    return clone(created);
  },

  createEnrollment(enrollment) {
    const created = { id: state.enrollments.length + 1, ...enrollment };
    state.enrollments.push(created);
    return clone(created);
  },

  listEnrollments() {
    return clone(state.enrollments);
  }
};

module.exports = { database };
