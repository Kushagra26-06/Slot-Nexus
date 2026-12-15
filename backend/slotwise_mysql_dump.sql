-- SlotWise MySQL Workbench Export
CREATE DATABASE IF NOT EXISTS slotwise_db;
USE slotwise_db;

-- Table: users (2 rows)
DROP TABLE IF EXISTS `users`;
CREATE TABLE `users` (
  `id` INT PRIMARY KEY,
  `email` VARCHAR(255),
  `username` VARCHAR(100),
  `full_name` VARCHAR(200),
  `hashed_password` VARCHAR(255),
  `phone` VARCHAR(20),
  `role` VARCHAR(5),
  `is_active` TINYINT(1),
  `created_at` DATETIME,
  `updated_at` DATETIME
);
INSERT INTO `users` (`id`, `email`, `username`, `full_name`, `hashed_password`, `phone`, `role`, `is_active`, `created_at`, `updated_at`) VALUES (1, 'kushagrasangtani26j@gmail.com', 'kush', 'Kushagra ', '$2b$12$m3CznqQO5a/FAhrlr9x3uejbba0IRe3f.hZa4T2CnZ2mbSEq3bT/G', '9039147354', 'USER', 1, '2026-12-14 20:43:44', NULL);
INSERT INTO `users` (`id`, `email`, `username`, `full_name`, `hashed_password`, `phone`, `role`, `is_active`, `created_at`, `updated_at`) VALUES (2, 'admin@slotwise.com', 'admin', 'SlotWise Admin', '$2b$12$LTcXgwfUTeJYE5eQsI.Qfuj/ZFc0Sj4aOLiKoEFfQSfR3w5s4ajMe', '0000000000', 'ADMIN', 1, '2026-12-15 14:27:34', NULL);

-- Table: vehicles (0 rows)
DROP TABLE IF EXISTS `vehicles`;
CREATE TABLE `vehicles` (
  `id` INT PRIMARY KEY,
  `user_id` INT,
  `license_plate` VARCHAR(20),
  `vehicle_type` VARCHAR(50),
  `make` VARCHAR(100),
  `model` VARCHAR(100),
  `color` VARCHAR(50),
  `created_at` DATETIME,
  `updated_at` DATETIME
);

-- Table: parking_slots (20 rows)
DROP TABLE IF EXISTS `parking_slots`;
CREATE TABLE `parking_slots` (
  `id` INT PRIMARY KEY,
  `slot_number` VARCHAR(20),
  `floor` INT,
  `zone` VARCHAR(50),
  `slot_type` VARCHAR(8),
  `status` VARCHAR(11),
  `hourly_rate` DOUBLE,
  `is_covered` TINYINT(1),
  `is_ev_charging` TINYINT(1),
  `created_at` DATETIME,
  `updated_at` DATETIME
);
INSERT INTO `parking_slots` (`id`, `slot_number`, `floor`, `zone`, `slot_type`, `status`, `hourly_rate`, `is_covered`, `is_ev_charging`, `created_at`, `updated_at`) VALUES (1, 'A1', 1, 'A', 'STANDARD', 'AVAILABLE', 5.0, 0, 0, '2026-12-14 20:04:03', NULL);
INSERT INTO `parking_slots` (`id`, `slot_number`, `floor`, `zone`, `slot_type`, `status`, `hourly_rate`, `is_covered`, `is_ev_charging`, `created_at`, `updated_at`) VALUES (2, 'A2', 1, 'A', 'STANDARD', 'AVAILABLE', 5.0, 0, 0, '2026-12-14 20:04:03', NULL);
INSERT INTO `parking_slots` (`id`, `slot_number`, `floor`, `zone`, `slot_type`, `status`, `hourly_rate`, `is_covered`, `is_ev_charging`, `created_at`, `updated_at`) VALUES (3, 'A3', 1, 'A', 'COMPACT', 'AVAILABLE', 4.0, 0, 0, '2026-12-14 20:04:03', NULL);
INSERT INTO `parking_slots` (`id`, `slot_number`, `floor`, `zone`, `slot_type`, `status`, `hourly_rate`, `is_covered`, `is_ev_charging`, `created_at`, `updated_at`) VALUES (4, 'A4', 1, 'A', 'COMPACT', 'AVAILABLE', 4.0, 0, 0, '2026-12-14 20:04:03', NULL);
INSERT INTO `parking_slots` (`id`, `slot_number`, `floor`, `zone`, `slot_type`, `status`, `hourly_rate`, `is_covered`, `is_ev_charging`, `created_at`, `updated_at`) VALUES (5, 'A5', 1, 'A', 'LARGE', 'AVAILABLE', 7.0, 0, 0, '2026-12-14 20:04:03', NULL);
INSERT INTO `parking_slots` (`id`, `slot_number`, `floor`, `zone`, `slot_type`, `status`, `hourly_rate`, `is_covered`, `is_ev_charging`, `created_at`, `updated_at`) VALUES (6, 'B1', 1, 'B', 'STANDARD', 'AVAILABLE', 5.0, 0, 0, '2026-12-14 20:04:03', NULL);
INSERT INTO `parking_slots` (`id`, `slot_number`, `floor`, `zone`, `slot_type`, `status`, `hourly_rate`, `is_covered`, `is_ev_charging`, `created_at`, `updated_at`) VALUES (7, 'B2', 1, 'B', 'STANDARD', 'AVAILABLE', 5.0, 0, 0, '2026-12-14 20:04:03', NULL);
INSERT INTO `parking_slots` (`id`, `slot_number`, `floor`, `zone`, `slot_type`, `status`, `hourly_rate`, `is_covered`, `is_ev_charging`, `created_at`, `updated_at`) VALUES (8, 'B3', 1, 'B', 'BIKE', 'AVAILABLE', 2.0, 0, 0, '2026-12-14 20:04:03', NULL);
INSERT INTO `parking_slots` (`id`, `slot_number`, `floor`, `zone`, `slot_type`, `status`, `hourly_rate`, `is_covered`, `is_ev_charging`, `created_at`, `updated_at`) VALUES (9, 'B4', 1, 'B', 'BIKE', 'AVAILABLE', 2.0, 0, 0, '2026-12-14 20:04:03', NULL);
INSERT INTO `parking_slots` (`id`, `slot_number`, `floor`, `zone`, `slot_type`, `status`, `hourly_rate`, `is_covered`, `is_ev_charging`, `created_at`, `updated_at`) VALUES (10, 'B5', 1, 'B', 'DISABLED', 'AVAILABLE', 5.0, 0, 0, '2026-12-14 20:04:03', NULL);
INSERT INTO `parking_slots` (`id`, `slot_number`, `floor`, `zone`, `slot_type`, `status`, `hourly_rate`, `is_covered`, `is_ev_charging`, `created_at`, `updated_at`) VALUES (11, 'C1', 2, 'A', 'STANDARD', 'AVAILABLE', 5.0, 1, 0, '2026-12-14 20:04:03', NULL);
INSERT INTO `parking_slots` (`id`, `slot_number`, `floor`, `zone`, `slot_type`, `status`, `hourly_rate`, `is_covered`, `is_ev_charging`, `created_at`, `updated_at`) VALUES (12, 'C2', 2, 'A', 'STANDARD', 'AVAILABLE', 5.0, 1, 0, '2026-12-14 20:04:03', NULL);
INSERT INTO `parking_slots` (`id`, `slot_number`, `floor`, `zone`, `slot_type`, `status`, `hourly_rate`, `is_covered`, `is_ev_charging`, `created_at`, `updated_at`) VALUES (13, 'C3', 2, 'A', 'COMPACT', 'AVAILABLE', 4.0, 1, 0, '2026-12-14 20:04:03', NULL);
INSERT INTO `parking_slots` (`id`, `slot_number`, `floor`, `zone`, `slot_type`, `status`, `hourly_rate`, `is_covered`, `is_ev_charging`, `created_at`, `updated_at`) VALUES (14, 'C4', 2, 'A', 'LARGE', 'AVAILABLE', 7.0, 1, 1, '2026-12-14 20:04:03', NULL);
INSERT INTO `parking_slots` (`id`, `slot_number`, `floor`, `zone`, `slot_type`, `status`, `hourly_rate`, `is_covered`, `is_ev_charging`, `created_at`, `updated_at`) VALUES (15, 'C5', 2, 'A', 'STANDARD', 'AVAILABLE', 5.0, 1, 1, '2026-12-14 20:04:03', NULL);
INSERT INTO `parking_slots` (`id`, `slot_number`, `floor`, `zone`, `slot_type`, `status`, `hourly_rate`, `is_covered`, `is_ev_charging`, `created_at`, `updated_at`) VALUES (16, 'D1', 2, 'B', 'STANDARD', 'AVAILABLE', 5.0, 1, 0, '2026-12-14 20:04:03', NULL);
INSERT INTO `parking_slots` (`id`, `slot_number`, `floor`, `zone`, `slot_type`, `status`, `hourly_rate`, `is_covered`, `is_ev_charging`, `created_at`, `updated_at`) VALUES (17, 'D2', 2, 'B', 'COMPACT', 'AVAILABLE', 4.0, 1, 0, '2026-12-14 20:04:03', NULL);
INSERT INTO `parking_slots` (`id`, `slot_number`, `floor`, `zone`, `slot_type`, `status`, `hourly_rate`, `is_covered`, `is_ev_charging`, `created_at`, `updated_at`) VALUES (18, 'D3', 2, 'B', 'BIKE', 'AVAILABLE', 2.0, 1, 0, '2026-12-14 20:04:03', NULL);
INSERT INTO `parking_slots` (`id`, `slot_number`, `floor`, `zone`, `slot_type`, `status`, `hourly_rate`, `is_covered`, `is_ev_charging`, `created_at`, `updated_at`) VALUES (19, 'D4', 2, 'B', 'DISABLED', 'AVAILABLE', 5.0, 1, 0, '2026-12-14 20:04:03', NULL);
INSERT INTO `parking_slots` (`id`, `slot_number`, `floor`, `zone`, `slot_type`, `status`, `hourly_rate`, `is_covered`, `is_ev_charging`, `created_at`, `updated_at`) VALUES (20, 'D5', 2, 'B', 'STANDARD', 'AVAILABLE', 5.0, 1, 0, '2026-12-14 20:04:03', NULL);

-- Table: reservations (0 rows)
DROP TABLE IF EXISTS `reservations`;
CREATE TABLE `reservations` (
  `id` INT PRIMARY KEY,
  `user_id` INT,
  `vehicle_id` INT,
  `slot_id` INT,
  `start_time` DATETIME,
  `end_time` DATETIME,
  `status` VARCHAR(9),
  `total_amount` DOUBLE,
  `created_at` DATETIME,
  `updated_at` DATETIME
);



USE slotwise_db;
SELECT * FROM users;
SELECT * FROM parking_slots;