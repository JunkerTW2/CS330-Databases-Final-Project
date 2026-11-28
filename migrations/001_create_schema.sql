-- Migration 001: Create initial schema tables
-- Creates database if needed and establishes the 4 core 3NF tables with constraints.

CREATE DATABASE IF NOT EXISTS Linear_Algebra;
USE Linear_Algebra;

CREATE TABLE IF NOT EXISTS categories (
    id INTEGER PRIMARY KEY AUTO_INCREMENT,
    category VARCHAR(50) NOT NULL
);

CREATE TABLE IF NOT EXISTS topics (
    id INTEGER PRIMARY KEY AUTO_INCREMENT,
    name TEXT NOT NULL,
    description TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS prerequisites (
    prereq_topic_id INTEGER NOT NULL,
    topic_id INTEGER NOT NULL,
    description TEXT NOT NULL,
    PRIMARY KEY (prereq_topic_id, topic_id),
    FOREIGN KEY (prereq_topic_id) REFERENCES topics(id),
    FOREIGN KEY (topic_id) REFERENCES topics(id)
);

CREATE TABLE IF NOT EXISTS topic_categories (
    topic_id INTEGER NOT NULL,
    category_id INTEGER NOT NULL,
    PRIMARY KEY (topic_id, category_id),
    FOREIGN KEY (topic_id) REFERENCES topics(id),
    FOREIGN KEY (category_id) REFERENCES categories(id)
);
