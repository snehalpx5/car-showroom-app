Project description:


The provided SQL script is designed to create a comprehensive **Car Dealership Database** that efficiently manages the information related to customers, cars, showrooms, and sales transactions. The database consists of four primary tables: `Customer`, `Car`, `Showroom`, and `Sales`.

 The `Customer` table stores details of buyers including a unique customer ID, name, contact number, and address, which helps in uniquely identifying each customer and tracking their purchases. The `Car` table maintains detailed information about each car available in the dealership, including a unique car ID, the model name, brand, price, and manufacturing year, which allows for proper inventory management and analysis of sales trends by model or brand. The `Showroom` table captures information about various showrooms, including their unique showroom ID, name, and location, providing a clear representation of the physical locations where cars are available for sale. 
The `Sales` table plays a central role by recording all transactions, linking each sale to a specific customer and car through foreign key relationships, and storing important details such as the sale date and amount.
 The use of foreign keys ensures referential integrity, preventing inconsistencies such as recording a sale for a non-existent customer or car.
 

The script not only creates these tables but also populates them with initial and additional records to form a practical dataset, allowing for meaningful queries and analysis. It demonstrates fundamental SQL operations such as inserting data, joining tables to combine information, and performing aggregation to gain business insights. 

For example, queries are included to view all customers and cars, as well as to display sales transactions along with customer names and car models. More advanced queries calculate the total sales amount and determine the number of cars sold by each brand, which are essential for understanding revenue generation and market trends. Overall, this database simulates real-world operations of a car dealership by organizing data in a structured manner, ensuring accuracy through primary and foreign key constraints, and enabling both detailed reporting and high-level business analysis.
 It provides a solid foundation for expanding functionality, such as integrating showroom-specific sales, tracking customer purchase history, or generating financial reports, making it an ideal project for demonstrating database management skills and practical applications of SQL.


