WITH RECURSIVE f AS (
    SELECT name, vitamin, value
    FROM Fruit
    WHERE name NOT IN (
        SELECT name FROM Fruit WHERE vitamin = 'Folate (folic acid)'
    )

    UNION ALL

    SELECT f.name, f.vitamin, f.value
    FROM f
    JOIN Fruit ON f.name = Fruit.name
)
SELECT * FROM f
ORDER BY name DESC, vitamin ASC;