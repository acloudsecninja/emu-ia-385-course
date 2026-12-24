-- Lab 2 seed: a small schema plus INTENTIONALLY BAD accounts to discover.
CREATE TABLE IF NOT EXISTS shopdb.products (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(80) NOT NULL,
  price DECIMAL(10,2) NOT NULL
);
INSERT INTO shopdb.products (name, price) VALUES
  ('widget', 9.99), ('gadget', 19.99), ('sprocket', 4.50);

-- BAD: over-privileged application account on every schema.
CREATE USER IF NOT EXISTS 'appuser'@'%' IDENTIFIED BY 'app123';
GRANT ALL PRIVILEGES ON *.* TO 'appuser'@'%' WITH GRANT OPTION;

-- BAD: a "temporary" user with a trivial password.
CREATE USER IF NOT EXISTS 'temp'@'%' IDENTIFIED BY 'temp';

-- BAD: reporting user that can read everything.
CREATE USER IF NOT EXISTS 'report'@'%' IDENTIFIED BY 'report';
GRANT SELECT ON *.* TO 'report'@'%';

FLUSH PRIVILEGES;
