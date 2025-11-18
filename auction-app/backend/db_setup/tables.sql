CREATE TABLE product (
    id INTEGER PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(80) NOT NULL,
    description TEXT
);

CREATE TABLE bids (
    id INTEGER PRIMARY KEY AUTO_INCREMENT,
    product_id INTEGER NOT NULL,
    user_id INTEGER NOT NULL,
    amount INTEGER NOT NULL,
    FOREIGN KEY (product_id) REFERENCES product(id)
);


-- Insert sample data into product table
INSERT INTO product (name, description) VALUES
('Smartphone', 'Latest model smartphone with advanced features');

-- Get the IDs of the inserted products
SET @smartphone_id = LAST_INSERT_ID();

INSERT INTO product (name, description) VALUES
('Laptop', 'High-performance laptop suitable for gaming and professional work');

SET @laptop_id = LAST_INSERT_ID();

INSERT INTO product (name, description) VALUES
('Tablet', 'Portable tablet for media consumption and light work');

SET @tablet_id = LAST_INSERT_ID();

-- Insert sample data into bids table
INSERT INTO bids (product_id, user_id, amount) VALUES
(@smartphone_id, 1, 500),
(@smartphone_id, 2, 550),
(@smartphone_id, 3, 560),
(@laptop_id, 1, 1200),
(@laptop_id, 2, 1300),
(@laptop_id, 3, 2000),
(@tablet_id, 2, 200),
(@tablet_id, 1, 350),
(@tablet_id, 2, 400);