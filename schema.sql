CREATE DATABASE IF NOT EXISTS expense_tracker;
USE expense_tracker;
CREATE TABLE IF NOT EXISTS expenses (
 id INT AUTO_INCREMENT PRIMARY KEY,
 amount DECIMAL(10,2) NOT NULL,
 category VARCHAR(100) NOT NULL,
 description VARCHAR(255),
 expense_date DATE NOT NULL
);
