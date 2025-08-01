-- SQL script to update the database for add-on services

-- 1. Create ServiceAddon table to define relationships between main services and add-on services
CREATE TABLE service_addon (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    service_id INTEGER NOT NULL,
    addon_service_id INTEGER NOT NULL,
    FOREIGN KEY (service_id) REFERENCES service (id),
    FOREIGN KEY (addon_service_id) REFERENCES service (id),
    UNIQUE (service_id, addon_service_id)
);

-- 2. Create BookingAddon table to track add-ons selected for each booking
CREATE TABLE booking_addon (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    booking_id INTEGER NOT NULL,
    service_id INTEGER NOT NULL,
    price FLOAT NOT NULL,
    FOREIGN KEY (booking_id) REFERENCES booking (id),
    FOREIGN KEY (service_id) REFERENCES service (id)
);

-- 3. Sample data: Map some existing add-on services to main services
-- Example mapping the "Bottom Lashes" add-on to various lash extension services
INSERT INTO service_addon (service_id, addon_service_id) 
SELECT s.id, a.id
FROM service s, service a
WHERE s.category = 'Lash Extensions' AND a.name = 'Bottom Lashes';

-- Example mapping the "Lash Removal" add-on to lash extension and refill services
INSERT INTO service_addon (service_id, addon_service_id) 
SELECT s.id, a.id
FROM service s, service a
WHERE (s.category = 'Lash Extensions' OR s.category = 'Lash Refills') AND a.name = 'Lash Removal';
