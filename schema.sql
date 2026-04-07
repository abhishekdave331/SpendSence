-- SpendSence Database Schema
-- Run these commands in your AlloyDB / PostgreSQL instance

-- 1. Create Transactions Table
CREATE TABLE IF NOT EXISTS transactions (
    id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL,
    amount DECIMAL(10, 2) NOT NULL,
    merchant VARCHAR(255) NOT NULL,
    date DATE NOT NULL,
    category VARCHAR(100)
);

-- 2. Create Subscriptions Table
CREATE TABLE IF NOT EXISTS subscriptions (
    id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL,
    service VARCHAR(255) NOT NULL,
    monthly_cost DECIMAL(10, 2) NOT NULL,
    last_used DATE
);

-- 3. Create Usage Logs Table
CREATE TABLE IF NOT EXISTS usage_logs (
    id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL,
    service VARCHAR(255) NOT NULL,
    usage_frequency VARCHAR(50) -- e.g., 'daily', 'monthly', 'unused'
);

-- Seed Data for user_id = 1 (Optional for testing)
INSERT INTO transactions (user_id, amount, merchant, date, category) VALUES
(1, 15.99, 'Netflix', '2023-10-01', 'Entertainment'),
(1, 15.99, 'Netflix', '2023-09-01', 'Entertainment'),
(1, 120.50, 'Amazon Web Services', '2023-10-15', 'Cloud'),
(1, 50.00, 'Gym', '2023-10-05', 'Health');

INSERT INTO subscriptions (user_id, service, monthly_cost, last_used) VALUES
(1, 'Netflix', 15.99, '2023-10-20'),
(1, 'Gym', 50.00, '2023-08-15'),
(1, 'Spotify', 9.99, '2023-10-25');
