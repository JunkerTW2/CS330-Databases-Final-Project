DROP DATABASE Linear_Algebra;
CREATE DATABASE Linear_Algebra;
USE Linear_Algebra;

CREATE TABLE categories (
    id INTEGER PRIMARY KEY AUTO_INCREMENT,
    category VARCHAR(50) NOT NULL
);

CREATE TABLE topics (
    id INTEGER PRIMARY KEY AUTO_INCREMENT,
    name TEXT NOT NULL,
    description TEXT NOT NULL
);

CREATE TABLE prerequisites (
    prereq_topic_id INTEGER NOT NULL,
    topic_id INTEGER NOT NULL,
    FOREIGN KEY (prereq_topic_id) REFERENCES topics(id),
    FOREIGN KEY (topic_id) REFERENCES topics(id),
    PRIMARY KEY (prereq_topic_id, topic_id),
    description TEXT NOT NULL
);

CREATE TABLE topic_categories (
    topic_id INTEGER NOT NULL,
    category_id INTEGER NOT NULL,
    FOREIGN KEY (topic_id) REFERENCES topics(id),
    FOREIGN KEY (category_id) REFERENCES categories(id),
    PRIMARY KEY (topic_id, category_id)
);