CREATE DATABASE IF NOT EXISTS db_keuangan;
USE db_keuangan;

-- 1. Tabel users
CREATE TABLE IF NOT EXISTS users (
    id_user INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- 2. Tabel categories (tanpa kolom type, sesuai revisi)
CREATE TABLE IF NOT EXISTS categories (
    id_category INT AUTO_INCREMENT PRIMARY KEY,
    id_user INT NOT NULL,
    category_name VARCHAR(50) NOT NULL,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (id_user) REFERENCES users(id_user) ON DELETE CASCADE
);

-- 3. Tabel goals
CREATE TABLE IF NOT EXISTS goals (
    id_goal INT AUTO_INCREMENT PRIMARY KEY,
    id_user INT NOT NULL,
    goal_name VARCHAR(100) NOT NULL,
    target_amount DECIMAL(15, 2) NOT NULL,
    deadline DATE NULL,
    status ENUM('berjalan', 'tercapai', 'dibatalkan') NOT NULL DEFAULT 'berjalan',
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (id_user) REFERENCES users(id_user) ON DELETE CASCADE
);

-- 4. Tabel goals_savings
CREATE TABLE IF NOT EXISTS goals_savings (
    id_gs INT AUTO_INCREMENT PRIMARY KEY,
    id_goal INT NOT NULL,
    amount DECIMAL(15, 2) NOT NULL,
    saved_date DATETIME NOT NULL,
    notes TEXT NULL,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (id_goal) REFERENCES goals(id_goal) ON DELETE CASCADE
);

-- 5. Tabel transactions
CREATE TABLE IF NOT EXISTS transactions (
    id_transaction INT AUTO_INCREMENT PRIMARY KEY,
    id_user INT NOT NULL,
    id_category INT NOT NULL,
    transaction_name VARCHAR(100) NOT NULL,
    type ENUM('pemasukan', 'pengeluaran') NOT NULL,
    amount DECIMAL(15, 2) NOT NULL,
    transaction_date DATE NOT NULL,
    notes TEXT NULL,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (id_user) REFERENCES users(id_user) ON DELETE CASCADE,
    FOREIGN KEY (id_category) REFERENCES categories(id_category) ON DELETE RESTRICT
);

-- 6. Tabel budget_allocations
CREATE TABLE IF NOT EXISTS budget_allocations (
    id_allocation INT AUTO_INCREMENT PRIMARY KEY,
    id_user INT NOT NULL,
    id_category INT NOT NULL,
    period_month DATE NOT NULL,
    percentage DECIMAL(5, 2) NULL,
    allocation_amount DECIMAL(15, 2) NOT NULL,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (id_user) REFERENCES users(id_user) ON DELETE CASCADE,
    FOREIGN KEY (id_category) REFERENCES categories(id_category) ON DELETE CASCADE
);

-- Data contoh awal agar endpoint GET langsung berisi data saat dites
INSERT INTO users (username, email, password_hash) VALUES
('naysheila', 'naysheila@example.com', 'hash_rahasia_123');

INSERT INTO categories (id_user, category_name) VALUES
(1, 'Gaji'),
(1, 'Makanan'),
(1, 'Transportasi');

INSERT INTO goals (id_user, goal_name, target_amount, deadline, status) VALUES
(1, 'Dana Darurat', 5000000.00, '2027-06-30', 'berjalan');

INSERT INTO goals_savings (id_goal, amount, saved_date, notes) VALUES
(1, 500000.00, '2026-12-13 10:00:00', 'Setoran pertama');

INSERT INTO transactions (id_user, id_category, transaction_name, type, amount, transaction_date, notes) VALUES
(1, 1, 'Gaji Bulanan', 'pemasukan', 3000000.00, '2026-12-01', 'Gaji Desember'),
(1, 2, 'Makan Siang', 'pengeluaran', 25000.00, '2026-12-14', 'Nasi campur');

INSERT INTO budget_allocations (id_user, id_category, period_month, percentage, allocation_amount) VALUES
(1, 2, '2026-12-01', 30.00, 900000.00);