USE Linear_Algebra;

-- Q1: List all topics in alphabetical order by name.
SELECT name FROM topics
ORDER BY name ASC;

-- Q2: Find every topic whose name or description mentions "AXPY" or "DOT".
SELECT name, description
FROM topics
WHERE name LIKE '%AXPY%' OR name LIKE '%DOT%'
OR description LIKE '%AXPY%' OR description LIKE '%DOT%';

-- Q3: List every topic name alongside each category it belongs to.
SELECT topics.name, categories.category
FROM topics
INNER JOIN topic_categories ON topic_categories.topic_id = topics.id
INNER JOIN categories ON categories.id = topic_categories.category_id
ORDER BY topics.name ASC;

-- Q4: Show only the topics that belong to the "Matrices" category.
SELECT topics.name, categories.category
FROM topics
INNER JOIN topic_categories ON topic_categories.topic_id = topics.id
INNER JOIN categories ON categories.id = topic_categories.category_id
WHERE categories.category = 'Matrices';

-- Q5: Which topics belong to MORE THAN ONE category?
SELECT topics.name, COUNT(categories.category) AS 'number of categories'
FROM topics
INNER JOIN topic_categories ON topic_categories.topic_id = topics.id
INNER JOIN categories ON categories.id = topic_categories.category_id
GROUP BY topics.name
HAVING COUNT(categories.category) > 1
ORDER BY topics.name ASC;

-- Q6: Show every prerequisite connection in plain English:
SELECT prereq.name AS 'prerequisite', x.name AS 'leads into', prerequisites.description
FROM prerequisites
INNER JOIN topics AS prereq ON prereq.id = prerequisites.prereq_topic_id
INNER JOIN topics AS x ON x.id = prerequisites.topic_id;

-- Q7: For Topic 8 ("Matrices and Matrix-Vector Product Ax (2.4)"), list all direct prerequisites:
SELECT prereq.name, prerequisites.description, x.name
FROM prerequisites
INNER JOIN topics AS prereq ON prereq.id = prerequisites.prereq_topic_id
INNER JOIN topics AS x ON x.id = prerequisites.topic_id
WHERE x.id = 8;

-- Q8: If someone has just learned "Dot Product (DOT) (1.4.3)", what does it unlock:
SELECT prereq.name, unlocks.name AS 'leads into', prerequisites.description
FROM prerequisites
INNER JOIN topics AS prereq ON prereq.id = prerequisites.prereq_topic_id
INNER JOIN topics AS unlocks ON unlocks.id = prerequisites.topic_id
WHERE prereq.name = 'Dot Product (DOT) (1.4.3)';

-- Q9: List ALL 10 topics and count how many direct prerequisites each one has:
SELECT topics.name, COUNT(prerequisites.prereq_topic_id)
FROM topics
LEFT JOIN prerequisites ON prerequisites.topic_id = topics.id
GROUP BY topics.name
ORDER BY topics.name ASC;

-- Q10: Find starting foundation and terminal destination topics:
SELECT topics.name AS 'Topic Name', 'Root Foundation' AS 'Type'
FROM topics
LEFT JOIN prerequisites ON prerequisites.topic_id = topics.id
WHERE prerequisites.prereq_topic_id IS NULL
UNION
SELECT topics.name, 'Terminal Destination'
FROM topics
LEFT JOIN prerequisites ON prerequisites.prereq_topic_id = topics.id
WHERE prerequisites.topic_id IS NULL;

-- Q11: Find every prerequisite pair where a "Vectors" topic builds directly into a "Matrices" topic:
SELECT prereq.name AS 'Vector Topic', prereq_category.category, topic_category.category, x.name AS 'Matrix Topic'
FROM prerequisites
INNER JOIN topics AS prereq ON prereq.id = prerequisites.prereq_topic_id
INNER JOIN topic_categories AS prereq_tag ON prereq_tag.topic_id = prereq.id
INNER JOIN categories AS prereq_category ON prereq_category.id = prereq_tag.category_id
INNER JOIN topics AS x ON x.id = prerequisites.topic_id
INNER JOIN topic_categories AS topic_tag ON topic_tag.topic_id = x.id
INNER JOIN categories AS topic_category ON topic_category.id = topic_tag.category_id
WHERE prereq_category.id = 1 AND topic_category.id = 3;

-- Q12: Learning-Path Trace (2 hops) starting from Vectors in R^n:
SELECT first_topic.name AS 'Starting Topic', second_topic.name AS 'One Step', third_topic.name AS 'Two Steps'
FROM prerequisites
INNER JOIN topics AS first_topic ON first_topic.id = prerequisites.prereq_topic_id
INNER JOIN topics AS second_topic ON second_topic.id = prerequisites.topic_id
INNER JOIN prerequisites AS hop ON hop.prereq_topic_id = second_topic.id
INNER JOIN topics AS third_topic ON third_topic.id = hop.topic_id
WHERE first_topic.name = 'Vectors in R^n and Components (1.2.1)';
