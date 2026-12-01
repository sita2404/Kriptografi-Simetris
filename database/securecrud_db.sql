-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Nov 30, 2026 at 12:56 PM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `securecrud_db`
--

-- --------------------------------------------------------

--
-- Table structure for table `mahasiswa`
--

CREATE TABLE `mahasiswa` (
  `id` int(11) NOT NULL,
  `nonce` char(32) NOT NULL,
  `nama_ciphertext` longtext NOT NULL,
  `nim_ciphertext` longtext NOT NULL,
  `email_ciphertext` longtext NOT NULL,
  `auth_tag` char(64) NOT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `mahasiswa`
--

INSERT INTO `mahasiswa` (`id`, `nonce`, `nama_ciphertext`, `nim_ciphertext`, `email_ciphertext`, `auth_tag`, `created_at`, `updated_at`) VALUES
(4, '6f70b9c7f2cdfba1f57aeb7436163b28', '5a2831e91b141051c904c3208494e7cb', 'a3a4b99f16087598', '8e7bb5ce85d50736e924c27687fcf0989dcd', '891a1f2ae522190fd564ad405802ebed28334c45a56cdb6032ce6b46be3f1db8', '2026-11-30 11:02:41', '2026-11-30 11:02:41'),
(5, 'd327460b5fa40b57ef777482e2447be6', '29b5c83173c17adf643d4d', '920b34cf2b580c88', '4ccac8e194b8a5115452134c3262', '7f7cc53092cd4ffe21c73077c2962afa9048540aa506919dce77d0d150e062ea', '2026-11-30 11:31:19', '2026-11-30 11:31:19');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `mahasiswa`
--
ALTER TABLE `mahasiswa`
  ADD PRIMARY KEY (`id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `mahasiswa`
--
ALTER TABLE `mahasiswa`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
