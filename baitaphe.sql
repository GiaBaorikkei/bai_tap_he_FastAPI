CREATE DATABASE IF NOT EXISTS bai_tap_he;
USE bai_tap_he;

CREATE TABLE students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_code VARCHAR(20) NOT NULL UNIQUE,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    phone VARCHAR(20) NOT NULL,
    age INT NOT NULL,
    is_active BOOLEAN DEFAULT TRUE
);

INSERT INTO students
(student_code, full_name, email, password, phone, age, is_active)
VALUES
('SV001', 'Nguyen Van An', 'an@gmail.com', '123456', '0987654321', 20, TRUE),
('SV002', 'Tran Thi Binh', 'binh@gmail.com', '123456', '0987654322', 21, TRUE),
('SV003', 'Le Van Cuong', 'cuong@gmail.com', '123456', '0987654323', 22, FALSE),
('SV004', 'Pham Thi Dung', 'dung@gmail.com', '123456', '0987654324', 19, TRUE),
('SV005', 'Hoang Van Nam', 'nam@gmail.com', '123456', '0987654325', 23, TRUE);