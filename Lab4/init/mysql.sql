-- Lab 4 seed: payroll schema with PII-flavored data.
CREATE TABLE IF NOT EXISTS payroll.employees (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(80) NOT NULL,
  ssn CHAR(11) NOT NULL,
  salary DECIMAL(10,2) NOT NULL
);
INSERT INTO payroll.employees (name, ssn, salary) VALUES
  ('Alice', '111-22-3333', 72000.00),
  ('Bob',   '444-55-6666', 54000.00),
  ('Carol', '777-88-9999', 98000.00);

CREATE TABLE IF NOT EXISTS payroll.audit_events (
  id INT AUTO_INCREMENT PRIMARY KEY,
  actor VARCHAR(80),
  action VARCHAR(200),
  at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
