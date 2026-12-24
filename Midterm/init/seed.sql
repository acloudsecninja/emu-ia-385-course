-- MIDTERM seed - insecure on purpose
CREATE TABLE IF NOT EXISTS webapp.products (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(80), price DECIMAL(10,2));
INSERT INTO webapp.products (name, price) VALUES
  ('exam', 100.00), ('grade', 200.00);

CREATE TABLE IF NOT EXISTS webapp.users (
  id INT AUTO_INCREMENT PRIMARY KEY,
  username VARCHAR(40), password VARCHAR(40), email VARCHAR(80));
INSERT INTO webapp.users (username, password, email) VALUES
  ('admin', 'admin123', 'admin@midterm.test'),
  ('student', 'student1', 's@midterm.test');

CREATE TABLE IF NOT EXISTS webapp.secrets (flag VARCHAR(80));
INSERT INTO webapp.secrets VALUES ('FLAG{m1dt3rm_4ud1t}');

-- ISSUE: anonymous-like wildcard user with a trivial password
CREATE USER IF NOT EXISTS 'backup'@'%' IDENTIFIED BY '1234';
GRANT ALL PRIVILEGES ON *.* TO 'backup'@'%' WITH GRANT OPTION;

-- ISSUE: leftover test user
CREATE USER IF NOT EXISTS 'test'@'%' IDENTIFIED BY 'test';
GRANT ALL PRIVILEGES ON *.* TO 'test'@'%';

FLUSH PRIVILEGES;
