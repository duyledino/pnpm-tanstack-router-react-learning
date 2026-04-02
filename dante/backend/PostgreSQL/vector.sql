create extension vector
SELECT * FROM pg_extension;

CREATE TABLE items (
    id SERIAL PRIMARY KEY,
    embedding vector(3)
);

select * from items;

INSERT INTO items (embedding) VALUES
('[1, 2, 3]'),
('[4, 5, 6]'),
('[1, 1, 1]');

-- Find the item with the closest embedding to '[1, 2, 2]'
SELECT *
FROM items
ORDER BY embedding <-> '[1, 2, 2]'
LIMIT 1;