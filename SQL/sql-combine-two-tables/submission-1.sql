-- Write your query below
-- Write a SQL query that returns the first_name, last_name, city, and state for every person. 
-- If a person has no matching address record, return NULL for both city and state.
SELECT person.first_name, person.last_name, address.city, address.state FROM person
LEFT JOIN address
    ON person.person_id = address.person_id
