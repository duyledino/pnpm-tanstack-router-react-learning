-- CREATE TABLE mvcc_demo (
--     id INT,
--     name TEXT
-- );

-- INSERT INTO mvcc_demo VALUES (1, 'Alice');

--Transaction1
BEGIN;

UPDATE mvcc_demo
SET name = 'Bob'
WHERE id = 1;

commit 