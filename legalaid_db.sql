-- phpMyAdmin SQL Dump
-- version 5.2.3
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Nov 28, 2026 at 10:07 PM
-- Server version: 10.11.19-MariaDB
-- PHP Version: 8.5.13

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `legalaid_db`
--

-- --------------------------------------------------------

--
-- Table structure for table `cases`
--

CREATE TABLE `cases` (
  `case_id` int(11) NOT NULL,
  `user_name` varchar(100) DEFAULT NULL,
  `category` varchar(50) NOT NULL,
  `facts_json` text NOT NULL,
  `triggered_rules` text NOT NULL,
  `created_at` timestamp NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `cases`
--

INSERT INTO `cases` (`case_id`, `user_name`, `category`, `facts_json`, `triggered_rules`, `created_at`) VALUES
(1, 'a1', 'defective_products', '{\"in_punjab\": \"yes\", \"personal_use\": \"yes\", \"product_faulty_construction\": \"yes\", \"product_design_defect\": \"yes\", \"missing_safety_warning\": \"yes\", \"breach_express_warranty\": \"yes\", \"consumer_misuse\": \"no\", \"notice_sent\": \"no\", \"within_30_days\": \"yes\"}', '[{\"rule_id\": \"R-DEF-01\", \"category\": \"defective_products\", \"priority\": 2, \"section\": \"Section 4 & Section 5, PCPA 2005\", \"conditions\": {\"in_punjab\": \"yes\", \"personal_use\": \"yes\", \"product_faulty_construction\": \"yes\", \"consumer_misuse\": \"no\"}, \"conclusion\": \"Defective Product in Construction or Composition.\", \"explanation\": \"A manufacturer or seller is liable when a product is broken, damaged, or fails to meet its basic performance standards.\", \"evidence\": [\"Original purchase receipt or invoice\", \"Clear photos or videos of the defect\", \"Original packaging and serial number\"], \"next_step\": \"Demand a repair, replacement, or full refund from the seller or manufacturer.\"}, {\"rule_id\": \"R-DEF-02\", \"category\": \"defective_products\", \"priority\": 2, \"section\": \"Section 6, PCPA 2005\", \"conditions\": {\"in_punjab\": \"yes\", \"personal_use\": \"yes\", \"product_design_defect\": \"yes\", \"consumer_misuse\": \"no\"}, \"conclusion\": \"Defective Product in Design.\", \"explanation\": \"A product is defective in design if an unsafe or flawed design caused it to malfunction during normal use.\", \"evidence\": [\"Purchase receipt\", \"Inspection note from a technician or repair shop\", \"Photos showing the design flaw\"], \"next_step\": \"Document the flaw and issue a formal written notice to the manufacturer or seller.\"}, {\"rule_id\": \"R-DEF-03\", \"category\": \"defective_products\", \"priority\": 2, \"section\": \"Section 7, PCPA 2005\", \"conditions\": {\"in_punjab\": \"yes\", \"personal_use\": \"yes\", \"missing_safety_warning\": \"yes\", \"consumer_misuse\": \"no\"}, \"conclusion\": \"Defective Due to Inadequate Safety Warning.\", \"explanation\": \"Manufacturers must provide clear warnings about potential hazards and proper usage instructions.\", \"evidence\": [\"Photos of the product box, labels, and user manual\", \"Purchase receipt\"], \"next_step\": \"Keep the original packaging and manuals as proof of missing warnings.\"}, {\"rule_id\": \"R-DEF-04\", \"category\": \"defective_products\", \"priority\": 2, \"section\": \"Section 8, PCPA 2005\", \"conditions\": {\"in_punjab\": \"yes\", \"personal_use\": \"yes\", \"breach_express_warranty\": \"yes\", \"consumer_misuse\": \"no\"}, \"conclusion\": \"Breach of Express Warranty.\", \"explanation\": \"A product is legally defective if it fails to match a written or spoken warranty or guarantee made at the time of sale.\", \"evidence\": [\"Signed warranty card or guarantee slip\", \"Purchase receipt\", \"Screenshots of written warranty claims (if bought online)\"], \"next_step\": \"Present the warranty card and issue a formal written claim for replacement or refund.\"}, {\"rule_id\": \"R-PROC-01\", \"category\": \"procedure\", \"priority\": 3, \"section\": \"Section 28, PCPA 2005\", \"conditions\": {\"in_punjab\": \"yes\", \"personal_use\": \"yes\", \"notice_sent\": \"no\", \"within_30_days\": \"yes\"}, \"conclusion\": \"Mandatory 15-Day Written Notice Required.\", \"explanation\": \"Before filing a claim in the Consumer Court, you must send a formal written notice to the seller or manufacturer giving them 15 days to resolve the issue.\", \"evidence\": [\"Copy of the written notice\", \"Registered post or courier tracking receipt\"], \"next_step\": \"Send a written notice via registered post or courier and wait 15 days before filing in the District Consumer Court.\"}]', '2026-11-28 21:01:17');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `cases`
--
ALTER TABLE `cases`
  ADD PRIMARY KEY (`case_id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `cases`
--
ALTER TABLE `cases`
  MODIFY `case_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
