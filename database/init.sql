CREATE DATABASE IF NOT EXISTS `test` DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci;
USE `test`;

DROP TABLE IF EXISTS `t_stokmenu`;
CREATE TABLE `t_stokmenu` (
  `id` BIGINT NOT NULL AUTO_INCREMENT,
  `stokcode` VARCHAR(16) NOT NULL,
  `stokname` VARCHAR(255) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `uniq_stokcode` (`stokcode`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- Notes:
-- 1. Stock tables are created dynamically after calling com.myrequests!loadstock.
-- 2. Dynamic table pattern: t_stoks2<stock_code>, for example t_stoks2300750.
-- 3. backend/test.sql contains legacy classroom tables and sample data.
