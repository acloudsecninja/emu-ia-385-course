CREATE TABLE IF NOT EXISTS storefront.products (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(80) NOT NULL,
  price DECIMAL(10,2) NOT NULL
);
INSERT INTO storefront.products (name, price) VALUES
  ('laptop', 999.99), ('mouse', 24.99), ('keyboard', 59.99), ('monitor', 249.00);

CREATE TABLE IF NOT EXISTS storefront.users (
  id INT AUTO_INCREMENT PRIMARY KEY,
  username VARCHAR(40) NOT NULL,
  password VARCHAR(40) NOT NULL,      -- plaintext on purpose: part of the lesson
  email VARCHAR(80)
);
INSERT INTO storefront.users (username, password, email) VALUES
  ('admin', 'hunter2', 'admin@acme.test'),
  ('alice', 'wonderland1', 'alice@acme.test');

-- Flag table: students must prove they reached it via SQLi
CREATE TABLE IF NOT EXISTS storefront.secrets (
  flag VARCHAR(80)
);
INSERT INTO storefront.secrets VALUES ('FLAG{sql1_l4b_c0mpl3t3}');

CREATE USER IF NOT EXISTS 'svc_app'@'%' IDENTIFIED BY 'SvcApp!2026';
GRANT SELECT, INSERT ON storefront.* TO 'svc_app'@'%';
FLUSH PRIVILEGES;
