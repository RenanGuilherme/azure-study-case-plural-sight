INSERT INTO auctiondb.product (name, description) VALUES
('Smartphone', 'Latest model smartphone with advanced features');

SET @smartphone_id = LAST_INSERT_ID();

INSERT INTO auctiondb.product (name, description) VALUES
('Laptop', 'High-performance laptop suitable for gaming and professional work');

SET @laptop_id = LAST_INSERT_ID();

INSERT INTO auctiondb.product (name, description) VALUES
('Tablet', 'Portable tablet for media consumption and light work');

SET @tablet_id = LAST_INSERT_ID();

INSERT INTO auctiondb.bids (product_id, user_id, amount) VALUES
(@smartphone_id, 1, 500),
(@smartphone_id, 2, 550),
(@smartphone_id, 3, 560),
(@laptop_id, 1, 1200),
(@laptop_id, 2, 1300),
(@laptop_id, 3, 2000),
(@tablet_id, 2, 200),
(@tablet_id, 1, 350),
(@tablet_id, 2, 400);


select * from auctiondb.product;
select * from auctiondb.bids;
