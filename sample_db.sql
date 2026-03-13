-- MySQL dump 10.13  Distrib 8.0.40, for Win64 (x86_64)
--
-- Host: 127.0.0.1    Database: mcp
-- ------------------------------------------------------
-- Server version	8.0.40

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `cart`
--

DROP TABLE IF EXISTS `cart`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `cart` (
  `id` int NOT NULL AUTO_INCREMENT,
  `user_id` int DEFAULT NULL,
  `item_id` int DEFAULT NULL,
  `total_amount` decimal(10,2) DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `user_id` (`user_id`),
  KEY `item_id` (`item_id`),
  CONSTRAINT `cart_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`),
  CONSTRAINT `cart_ibfk_2` FOREIGN KEY (`item_id`) REFERENCES `items` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=11 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `cart`
--

LOCK TABLES `cart` WRITE;
/*!40000 ALTER TABLE `cart` DISABLE KEYS */;
INSERT INTO `cart` VALUES (1,1,1,10.00),(2,2,2,12.50),(3,3,3,15.00),(4,4,4,20.00),(5,5,5,18.00),(6,6,6,22.00),(7,7,7,30.00),(8,8,8,25.00),(9,9,9,40.00),(10,10,10,35.00);
/*!40000 ALTER TABLE `cart` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `items`
--

DROP TABLE IF EXISTS `items`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `items` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(100) DEFAULT NULL,
  `price` decimal(10,2) DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=101 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `items`
--

LOCK TABLES `items` WRITE;
/*!40000 ALTER TABLE `items` DISABLE KEYS */;
INSERT INTO `items` VALUES (1,'Item 1',10.00),(2,'Item 2',12.50),(3,'Item 3',15.00),(4,'Item 4',20.00),(5,'Item 5',18.00),(6,'Item 6',22.00),(7,'Item 7',30.00),(8,'Item 8',25.00),(9,'Item 9',40.00),(10,'Item 10',35.00),(11,'Item 11',11.00),(12,'Item 12',13.00),(13,'Item 13',14.00),(14,'Item 14',16.00),(15,'Item 15',17.00),(16,'Item 16',19.00),(17,'Item 17',21.00),(18,'Item 18',23.00),(19,'Item 19',24.00),(20,'Item 20',26.00),(21,'Item 21',27.00),(22,'Item 22',28.00),(23,'Item 23',29.00),(24,'Item 24',31.00),(25,'Item 25',32.00),(26,'Item 26',33.00),(27,'Item 27',34.00),(28,'Item 28',36.00),(29,'Item 29',37.00),(30,'Item 30',38.00),(31,'Item 31',39.00),(32,'Item 32',41.00),(33,'Item 33',42.00),(34,'Item 34',43.00),(35,'Item 35',44.00),(36,'Item 36',45.00),(37,'Item 37',46.00),(38,'Item 38',47.00),(39,'Item 39',48.00),(40,'Item 40',49.00),(41,'Item 41',50.00),(42,'Item 42',51.00),(43,'Item 43',52.00),(44,'Item 44',53.00),(45,'Item 45',54.00),(46,'Item 46',55.00),(47,'Item 47',56.00),(48,'Item 48',57.00),(49,'Item 49',58.00),(50,'Item 50',59.00),(51,'Item 51',60.00),(52,'Item 52',61.00),(53,'Item 53',62.00),(54,'Item 54',63.00),(55,'Item 55',64.00),(56,'Item 56',65.00),(57,'Item 57',66.00),(58,'Item 58',67.00),(59,'Item 59',68.00),(60,'Item 60',69.00),(61,'Item 61',70.00),(62,'Item 62',71.00),(63,'Item 63',72.00),(64,'Item 64',73.00),(65,'Item 65',74.00),(66,'Item 66',75.00),(67,'Item 67',76.00),(68,'Item 68',77.00),(69,'Item 69',78.00),(70,'Item 70',79.00),(71,'Item 71',80.00),(72,'Item 72',81.00),(73,'Item 73',82.00),(74,'Item 74',83.00),(75,'Item 75',84.00),(76,'Item 76',85.00),(77,'Item 77',86.00),(78,'Item 78',87.00),(79,'Item 79',88.00),(80,'Item 80',89.00),(81,'Item 81',90.00),(82,'Item 82',91.00),(83,'Item 83',92.00),(84,'Item 84',93.00),(85,'Item 85',94.00),(86,'Item 86',95.00),(87,'Item 87',96.00),(88,'Item 88',97.00),(89,'Item 89',98.00),(90,'Item 90',99.00),(91,'Item 91',100.00),(92,'Item 92',101.00),(93,'Item 93',102.00),(94,'Item 94',103.00),(95,'Item 95',104.00),(96,'Item 96',105.00),(97,'Item 97',106.00),(98,'Item 98',107.00),(99,'Item 99',108.00),(100,'Item 100',109.00);
/*!40000 ALTER TABLE `items` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `users`
--

DROP TABLE IF EXISTS `users`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `users` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(100) DEFAULT NULL,
  `email` varchar(150) DEFAULT NULL,
  `mobile` varchar(20) DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=11 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `users`
--

LOCK TABLES `users` WRITE;
/*!40000 ALTER TABLE `users` DISABLE KEYS */;
INSERT INTO `users` VALUES (1,'User1','user1@test.com','9000000001'),(2,'User2','user2@test.com','9000000002'),(3,'User3','user3@test.com','9000000003'),(4,'User4','user4@test.com','9000000004'),(5,'User5','user5@test.com','9000000005'),(6,'User6','user6@test.com','9000000006'),(7,'User7','user7@test.com','9000000007'),(8,'User8','user8@test.com','9000000008'),(9,'User9','user9@test.com','9000000009'),(10,'User10','user10@test.com','9000000010');
/*!40000 ALTER TABLE `users` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Dumping events for database 'mcp'
--

--
-- Dumping routines for database 'mcp'
--
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-03-13 13:02:26
