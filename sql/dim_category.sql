-- Table: dim_category
-- One row represents one unique category.

CREATE TABLE IF NOT EXISTS dim_category (
    category_id INTEGER PRIMARY KEY,
    category_name VARCHAR(100) NOT NULL
);

INSERT INTO dim_category VALUES
    (1, 'Electronics'),
    (2, 'Clothing'),
    (3, 'Food')
ON CONFLICT (category_id) DO NOTHING;
