MYSQL TABLE CREATION QUERY :- 
create table smartphones(Company char(100),Model_Name char(100),Model_Number integer(100),Color char(50),Launch date,RAM char(25),ROM char(100),No_of_Camera integer(100),Battery char(100),USB char(100),IMEI integer(50),Network char(50),WLAN char(100),Bluetooth char(100),Display_Size char(100),Display_Type char(100),Display_Resolution char(100),OS char(100),Chipset char(100),CPU char(100),Speaker char(100),Sensors text(500),Tests text(500),Price integer(25));

MYSQL DATA INSERTION QUERY :-
-- Insert set 1 of smartphone data
INSERT INTO smartphones (Company, Model_Name, Model_Number, Color, Launch, Display_Type, RAM, ROM, No_of_Camera, Battery, IMEI, Network, WLAN, Bluetooth, OS, Chipset, CPU, Tests, Price)
VALUES
    ('Sony', 'Xperia 5 II', 5, 'Black', '2020-09-17', 'OLED', '8GB', '128GB', 3, '4000mAh', '98812', '5G', '802.11ax', '5.2', 'Android 10', 'Snapdragon 865', 'Octa-core', 'Passed', 799),

    ('LG', 'G8 ThinQ', 8, 'Silver', '2019-03-29', 'OLED', '6GB', '128GB', 2, '3500mAh', '98813', '4G', '802.11ac', '5.0', 'Android 9', 'Snapdragon 855', 'Octa-core', 'Passed', 599),

    ('Motorola', 'Moto G Stylus', 1, 'White', '2020-04-17', 'IPS LCD', '4GB', '128GB', 4, '4000mAh', '98814', '4G', '802.11ac', '5.0', 'Android 10', 'Snapdragon 665', 'Octa-core', 'Passed', 299),

    ('Google', 'Pixel 6', 6, 'Cyan', '2021-10-19', 'OLED', '8GB', '128GB', 2, '4600mAh', '98815', '5G', '802.11ax', '5.2', 'Android 12', 'Google Tensor', 'Octa-core', 'Passed', 699),

    ('OnePlus', 'OnePlus 9', 9, 'Blue', '2021-03-23', 'AMOLED', '8GB', '128GB', 3, '4500mAh', '98816', '5G', '802.11ax', '5.1', 'OxygenOS 11', 'Snapdragon 888', 'Octa-core', 'Passed', 699),

    ('Xiaomi', 'Redmi K30 Pro', 30, 'Purple', '2020-03-24', 'OLED', '6GB', '128GB', 4, '4700mAh', '98817', '5G', '802.11ax', '5.1', 'MIUI 11', 'Snapdragon 865', 'Octa-core', 'Passed', 499),

    ('Samsung', 'Samsung Galaxy M51', 51, 'Black', '2020-09-11', 'Super AMOLED Plus', '6GB', '128GB', 4, '7000mAh', '98818', '4G', '802.11ac', '5.0', 'Android 10', 'Snapdragon 730G', 'Octa-core', 'Passed', 329),

    ('Realme', 'Realme 6', 6, 'Blue', '2020-03-05', 'IPS LCD', '8GB', '128GB', 4, '4300mAh', '98819', '4G', '802.11ac', '5.0', 'Realme UI 1.0', 'Helio G90T', 'Octa-core', 'Passed', 229),

    ('Oppo', 'Oppo Reno 4 Pro', 4, 'Green', '2020-07-31', 'Super AMOLED', '8GB', '128GB', 4, '4000mAh', '98820', '4G', '802.11ac', '5.1', 'ColorOS 7.2', 'Snapdragon 720G', 'Octa-core', 'Passed', 399),

    ('Vivo', 'Vivo V21 5G', 21, 'Sunset Dazzle', '2021-05-06', 'AMOLED', '8GB', '128GB', 3, '4000mAh', '98821', '5G', '802.11ax', '5.1', 'Funtouch OS 11.1', 'Dimensity 800U', 'Octa-core', 'Passed', 399);
-- Insert set 2 of smartphone data with shorter display types
INSERT INTO smartphones (Company, Model_Name, Model_Number, Color, Launch, Display_Type, RAM, ROM, No_of_Camera, Battery, IMEI, Network, WLAN, Bluetooth, OS, Chipset, CPU, Tests, Price)
VALUES
    ('Sony', 'Xperia 1 II', 1, 'Purple', '2020-05-22', 'OLED', '8GB', '256GB', 4, '4000mAh', '98822', '5G', '802.11ax', '5.2', 'Android 10', 'Snapdragon 865', 'Octa-core', 'Passed', 999),

    ('LG', 'G7 ThinQ', 7, 'Silver', '2018-05-02', 'IPS LCD', '4GB', '64GB', 2, '3000mAh', '98823', '4G', '802.11ac', '5.0', 'Android 8.0', 'Snapdragon 845', 'Octa-core', 'Passed', 399),

    ('Motorola', 'Moto G Power', 1, 'Blue', '2020-02-07', 'IPS LCD', '4GB', '64GB', 3, '5000mAh', '98824', '4G', '802.11ac', '5.0', 'Android 10', 'Snapdragon 665', 'Octa-core', 'Passed', 249),

    ('Google', 'Pixel 4a', 4, 'Black', '2020-08-03', 'OLED', '6GB', '128GB', 1, '3140mAh', '98825', '4G', '802.11ac', '5.0', 'Android 10', 'Snapdragon 730G', 'Octa-core', 'Passed', 349),

    ('OnePlus', 'OnePlus 8T', 8, 'Green', '2020-10-14', 'Fluid AMOLED', '8GB', '128GB', 4, '4500mAh', '98826', '5G', '802.11ax', '5.1', 'OxygenOS 11', 'Snapdragon 865', 'Octa-core', 'Passed', 599),

    ('Xiaomi', 'Mi 11', 11, 'Silver', '2020-12-28', 'AMOLED', '8GB', '128GB', 3, '4600mAh', '98827', '5G', '802.11ax', '5.1', 'MIUI 12.5', 'Snapdragon 888', 'Octa-core', 'Passed', 749),

    ('Samsung', 'Samsung Galaxy S21', 21, 'Phantom Violet', '2021-01-29', 'Dynamic AMOLED 2X', '8GB', '128GB', 3, '4000mAh', '98828', '5G', '802.11ax', '5.2', 'Android 11', 'Exynos 2100', 'Octa-core', 'Passed', 799),

    ('Realme', 'Realme 7 Pro', 7, 'Mirror Silver', '2020-09-03', 'Super AMOLED', '8GB', '128GB', 4, '4500mAh', '98829', '4G', '802.11ac', '5.0', 'Realme UI 1.0', 'Snapdragon 720G', 'Octa-core', 'Passed', 299),

    ('Oppo', 'Oppo A15', 15, 'Mystery Blue', '2020-10-15', 'IPS LCD', '3GB', '32GB', 3, '4230mAh', '98830', '4G', '802.11ac', '4.2', 'ColorOS 7.2', 'Helio P35', 'Octa-core', 'Passed', 149),

    ('Vivo', 'Vivo V20', 20, 'Sunset Melody', '2020-10-13', 'AMOLED', '8GB', '128GB', 3, '4000mAh', '98831', '4G', '802.11ac', '5.1', 'Funtouch OS 11', 'Snapdragon 720G', 'Octa-core', 'Passed', 349);
