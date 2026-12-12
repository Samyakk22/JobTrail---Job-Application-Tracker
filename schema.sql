CREATE DATABASE IF NOT EXISTS job_tracker;
USE job_tracker;

CREATE TABLE IF NOT EXISTS companies (
  id   INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS applications (
  id         INT AUTO_INCREMENT PRIMARY KEY,
  company_id INT NOT NULL,
  role       VARCHAR(120) NOT NULL,
  status     ENUM('Applied','Online Test','Interview','Offer','Rejected') NOT NULL DEFAULT 'Applied',
  location   VARCHAR(80),
  applied_on DATE NOT NULL,
  notes      TEXT,
  FOREIGN KEY (company_id) REFERENCES companies(id) ON DELETE CASCADE,
  INDEX idx_status (status)
);
