CREATE TABLE Customer (
    customer_id INT PRIMARY KEY,
    name VARCHAR(50),
    phone VARCHAR(15),
    address VARCHAR(100)
);

CREATE TABLE Car (
    car_id INT PRIMARY KEY,
    model VARCHAR(50),
    brand VARCHAR(50),
    price INT,
    year INT
);

CREATE TABLE Showroom (
    showroom_id INT PRIMARY KEY,
    name VARCHAR(50),
    location VARCHAR(50)
);

CREATE TABLE Sales (
    sales_id INT PRIMARY KEY,
    customer_id INT,
    car_id INT,
    sale_date DATE,
    amount INT,
    FOREIGN KEY (customer_id) REFERENCES Customer(customer_id),
    FOREIGN KEY (car_id) REFERENCES Car(car_id)
);

INSERT INTO Customer VALUES 
(1, 'Snehal', '9876543210', 'Pune'),
(2, 'Rahul', '9998887771', 'Mumbai');

INSERT INTO Car VALUES
(101, 'Swift', 'Maruti', 600000, 2022),
(102, 'Creta', 'Hyundai', 1500000, 2023);

INSERT INTO Showroom VALUES
(1, 'AutoDrive Motors', 'Pune'),
(2, 'CityCars', 'Mumbai');

INSERT INTO Sales VALUES
(501, 1, 101, '2024-01-12', 600000),
(502, 2, 102, '2024-02-05', 1500000);

SELECT * FROM Customer;

SELECT s.sales_id, c.name AS customer, car.model AS car_model, s.amount, s.sale_date
FROM Sales s
JOIN Customer c ON s.customer_id = c.customer_id
JOIN Car car ON s.car_id = car.car_id;

-- Insert more customers
INSERT INTO Customer VALUES
(3, 'Aditi', '8885557770', 'Nagpur'),
(4, 'Rohit', '7776665550', 'Pune'),
(5, 'Neha', '9991112220', 'Mumbai'),
(6, 'Sagar', '6667778889', 'Nashik'),
(7, 'Priya', '5554443332', 'Pune');

-- Insert more cars
INSERT INTO Car VALUES
(103, 'City', 'Honda', 1400000, 2022),
(104, 'Thar', 'Mahindra', 1700000, 2024),
(105, 'Fortuner', 'Toyota', 3500000, 2023),
(106, 'Baleno', 'Maruti', 700000, 2022),
(107, 'Venue', 'Hyundai', 900000, 2023);

-- Insert more showrooms
INSERT INTO Showroom VALUES
(3, 'Elite Motors', 'Nagpur'),
(4, 'Premium Cars', 'Nashik');

-- Insert more sales
INSERT INTO Sales VALUES
(503, 3, 103, '2024-03-08', 1400000),
(504, 4, 104, '2024-03-15', 1700000),
(505, 5, 105, '2024-03-20', 3500000),
(506, 6, 106, '2024-04-01', 700000),
(507, 7, 107, '2024-04-05', 900000);

-- View all customers
SELECT * FROM Customer;

-- View all cars
SELECT * FROM Car;

-- View all sales with customer & car names
SELECT s.sales_id, c.name AS customer, car.model AS car_model, s.amount, s.sale_date
FROM Sales s
JOIN Customer c ON s.customer_id = c.customer_id
JOIN Car car ON s.car_id = car.car_id;

-- Total sales amount
SELECT SUM(amount) AS total_sales FROM Sales;

-- Number of cars sold by brand
SELECT car.brand, COUNT(*) AS cars_sold
FROM Sales s
JOIN Car car ON s.car_id = car.car_id
GROUP BY car.brand;




