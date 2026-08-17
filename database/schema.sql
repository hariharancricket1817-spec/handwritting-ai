CREATE DATABASE IF NOT EXISTS handwriting_verification;

USE handwriting_verification;

CREATE TABLE IF NOT EXISTS students (
    student_id VARCHAR(20) PRIMARY KEY,
    student_name VARCHAR(100) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS reference_samples (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id VARCHAR(20),
    pdf_path VARCHAR(255),
    feature_path VARCHAR(255),
    uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY(student_id)
    REFERENCES students(student_id)
    ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS assignment_verification (
    id INT AUTO_INCREMENT PRIMARY KEY,

    student_id VARCHAR(20),

    assignment_pdf VARCHAR(255),

    similarity FLOAT,

    honest_score FLOAT,

    fraud_risk FLOAT,

    status VARCHAR(30),

    verified_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY(student_id)
    REFERENCES students(student_id)
    ON DELETE CASCADE
);