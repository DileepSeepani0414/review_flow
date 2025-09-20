---DATABASE
CREATE DATABASE review_flow

---USE DATABASE
USE review_flow

---PRODUCTS TABLE
CREATE TABLE products(
		product_id INT IDENTITY(1,1) PRIMARY KEY,
		product_name VARCHAR(100) UNIQUE NOT NULL
		);

---USERS TABLE
CREATE TABLE users(
		user_id INT IDENTITY(1,1) PRIMARY KEY,
		user_name VARCHAR(100),
		first_name VARCHAR(50),
		last_name VARCHAR(50),
		email VARCHAR(100),
		phone_number VARCHAR(10)
		);

---LOCATION TABLE
CREATE TABLE location(
		location_id INT IDENTITY(1,1) PRIMARY KEY,
		country VARCHAR(50),
		state VARCHAR(50),
		city VARCHAR(50),
		postal_code VARCHAR(10)
		);

		DROP TABLE location;

---REVIEW TABLE
CREATE TABLE reviews(
		review_id INT IDENTITY(1,1) UNIQUE,
		user_name VARCHAR(50),
		product_name VARCHAR(100),
		rating DECIMAL(5,2),
		comment	TEXT,
		date DATE,
		city VARCHAR(50),
		postal_code VARCHAR(10),
		unique_hash VARCHAR(32) UNIQUE
		);

---INDEXES
CREATE INDEX idx_product_name ON products(product_name);
CREATE INDEX idx_user_name ON users(user_name);
CREATE INDEX idx_city ON location(city);

---TRIGGER FOR PRODUCT NAME INSERTION INTO PRODUCTS TABLE
GO
CREATE TRIGGER trg_products_insert ON reviews
AFTER INSERT
AS
BEGIN
    INSERT INTO products(product_name)
    SELECT DISTINCT i.product_name
    FROM Inserted i
    WHERE NOT EXISTS (
        SELECT 1 
        FROM products p
        WHERE p.product_name = i.product_name
    );
END;
drop trigger trg_products_insert

---TRIGGER FOR USER NAME INSERTION INTO USERS TABLE
GO
CREATE TRIGGER trg_users_insert ON reviews
AFTER INSERT
AS
BEGIN
	INSERT INTO users(user_name)
	SELECT DISTINCT i.user_name
	FROM INSERTED i
	WHERE NOT EXISTS (
		SELECT 1
		FROM users u
		WHERE u.user_name = i.user_name
	);
END;


---TRIGGER FOR CITY NAME AND POSTAL CODE INSERTION INTO LOCATION TABLE
GO
CREATE TRIGGER trg_insert_location_from_reviews ON reviews
AFTER INSERT
AS
BEGIN
    INSERT INTO location (city, postal_code)
    SELECT DISTINCT i.city, i.postal_code
    FROM inserted i
	WHERE NOT EXISTS(
			SELECT 1
			FROM location l
			WHERE l.city = i.city
			AND l.postal_code = i.postal_code
			);
END;

/*
---REVIEWS TABLE
CREATE TABLE reviews(
		review_id INT IDENTITY(1,1) UNIQUE,
		user_id INT,
		user_name VARCHAR(50),
		product_name VARCHAR(100),
		rating DECIMAL(5,2),
		comment	TEXT,
		date DATE,
		city VARCHAR(50),
		postal_code VARCHAR(10)
		CONSTRAINT fk_user_id FOREIGN KEY(user_id) REFERENCES users(user_id),
		CONSTRAINT fk_product_name FOREIGN KEY(product_name) REFERENCES products(product_name),
		CONSTRAINT fk_postal_code FOREIGN KEY(postal_code) REFERENCES location(postal_code),
		CONSTRAINT fk_date FOREIGN KEY(date) REFERENCES date(full_date),
		);
*/


SELECT * FROM reviews;
SELECT * FROM products;
SELECT * FROM users;
SELECT * FROM location;


