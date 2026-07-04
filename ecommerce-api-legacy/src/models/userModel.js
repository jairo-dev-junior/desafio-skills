const { database } = require("../db/database");

class UserModel {
  static findById(userId) {
    return database.findUser(userId);
  }
}

module.exports = { UserModel };
