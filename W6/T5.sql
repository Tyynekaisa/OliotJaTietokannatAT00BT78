SELECT id AS [opiskelija tunnus], name AS [nimi], group_id AS [ryhma], ects AS [ECTS]
FROM Students s1
WHERE ects = (SELECT MAX(s2.ects) FROM Students s2 WHERE s1.group_id = s2.group_id)
ORDER BY group_id;