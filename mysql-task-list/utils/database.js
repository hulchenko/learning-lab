//connecting SEQUELIZE
const Sequelize = require('sequelize');
const DB_NAME = 'node-todo-mysql'; //schema name in mySQL
const USER_NAME = 'root';
const PASSWORD = 'DB_PASSWORD';

const sequelize = new Sequelize(DB_NAME, USER_NAME, PASSWORD, {
  host: 'localhost',
  dialect: 'mysql',
});

module.exports = sequelize;
