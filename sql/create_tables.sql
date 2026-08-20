-- create_tables.sql - typed DDL for the Olist warehouse (MySQL 8).
-- Grain documented per table (see EDA notebook §2). No semicolons in comments
-- (the loader strips comments before splitting, but let's not tempt fate).

DROP TABLE IF EXISTS order_items;
DROP TABLE IF EXISTS order_payments;
DROP TABLE IF EXISTS order_reviews;
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS customers;
DROP TABLE IF EXISTS products;
DROP TABLE IF EXISTS sellers;

-- one row = one order-customer link (NOT one person: use customer_unique_id)
CREATE TABLE customers (
    customer_id             CHAR(32)    NOT NULL PRIMARY KEY,
    customer_unique_id      CHAR(32)    NOT NULL,
    customer_zip_code_prefix INT        NOT NULL,
    customer_city           VARCHAR(64) NOT NULL,
    customer_state          CHAR(2)     NOT NULL,
    INDEX idx_cust_unique (customer_unique_id),
    INDEX idx_cust_state  (customer_state)
);

-- one row = one order
CREATE TABLE orders (
    order_id                        CHAR(32)   NOT NULL PRIMARY KEY,
    customer_id                     CHAR(32)   NOT NULL,
    order_status                    VARCHAR(16) NOT NULL,
    order_purchase_timestamp        DATETIME   NOT NULL,
    order_approved_at               DATETIME   NULL,
    order_delivered_carrier_date    DATETIME   NULL,
    order_delivered_customer_date   DATETIME   NULL,
    order_estimated_delivery_date   DATETIME   NULL,
    INDEX idx_orders_customer (customer_id),
    INDEX idx_orders_status   (order_status),
    INDEX idx_orders_purchase (order_purchase_timestamp)
);

-- one row = one item line within an order
CREATE TABLE order_items (
    order_id            CHAR(32)      NOT NULL,
    order_item_id       SMALLINT      NOT NULL,
    product_id          CHAR(32)      NOT NULL,
    seller_id           CHAR(32)      NOT NULL,
    shipping_limit_date DATETIME      NULL,
    price               DECIMAL(10,2) NOT NULL,
    freight_value       DECIMAL(10,2) NOT NULL,
    PRIMARY KEY (order_id, order_item_id),
    INDEX idx_items_product (product_id),
    INDEX idx_items_seller  (seller_id)
);

-- one row = one payment transaction (an order can have several)
CREATE TABLE order_payments (
    order_id             CHAR(32)      NOT NULL,
    payment_sequential   SMALLINT      NOT NULL,
    payment_type         VARCHAR(16)   NOT NULL,
    payment_installments SMALLINT      NOT NULL,
    payment_value        DECIMAL(10,2) NOT NULL,
    PRIMARY KEY (order_id, payment_sequential)
);

-- one row = one order's LATEST review (deduped at load per EDA trap #4)
CREATE TABLE order_reviews (
    review_id               CHAR(32) NOT NULL,
    order_id                CHAR(32) NOT NULL PRIMARY KEY,
    review_score            TINYINT  NOT NULL,
    review_comment_title    TEXT     NULL,
    review_comment_message  TEXT     NULL,
    review_creation_date    DATETIME NULL,
    review_answer_timestamp DATETIME NULL
);

-- one row = one product (with English category joined at load)
CREATE TABLE products (
    product_id                 CHAR(32)    NOT NULL PRIMARY KEY,
    product_category_name      VARCHAR(64) NULL,
    product_category_english   VARCHAR(64) NULL,
    product_weight_g           INT         NULL,
    product_length_cm          INT         NULL,
    product_height_cm          INT         NULL,
    product_width_cm           INT         NULL,
    INDEX idx_prod_cat (product_category_english)
);

-- one row = one seller
CREATE TABLE sellers (
    seller_id              CHAR(32)    NOT NULL PRIMARY KEY,
    seller_zip_code_prefix INT         NOT NULL,
    seller_city            VARCHAR(64) NOT NULL,
    seller_state           CHAR(2)     NOT NULL,
    INDEX idx_seller_state (seller_state)
);
