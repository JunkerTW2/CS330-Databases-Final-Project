-- Migration 002: Seed curriculum data
-- Inserts initial categories, topics, topic-category junction mappings, and prerequisite links.

USE Linear_Algebra;

-- 1. Categories (IDs 1-4)
INSERT IGNORE INTO categories (id, category) VALUES
(1, 'Vectors'),
(2, 'Linear Transformations'),
(3, 'Matrices'),
(4, 'Algorithms');

-- 2. Topics (IDs 1-10)
INSERT IGNORE INTO topics (id, name, description) VALUES
(1, 'Vectors in R^n and Components (1.2.1)', 'Ordered n-tuples of real numbers x_i representing direction and magnitude; default column orientation.'),
(2, 'Unit Basis Vectors e_j (1.2.2)', 'Standard vectors with 1 in entry j and 0 elsewhere; fundamental building blocks of R^n.'),
(3, 'Vector Copy, Add, Scale, Subtract (1.3.1-1.3.4)', 'Element-wise operations (COPY, ADD, SCAL) closed within R^n.'),
(4, 'AXPY and Linear Combinations (1.4.1-1.4.2)', 'Scaled vector addition y := alpha*x + y (AXPY) and linear combinations sum(x_j * v_j); any x = sum(x_i * e_i).'),
(5, 'Dot Product (DOT) (1.4.3)', 'Inner product x^T * y = sum(x_i * y_i); extracts components via e_i^T * x = x_i.'),
(6, 'Vector Functions f: R^n -> R^m (1.4.5-1.4.6)', 'Maps from n-dimensional vectors to m-dimensional vectors, setting up linearity.'),
(7, 'Linear Transformations (2.2)', 'Vector functions satisfying L(alpha*x) = alpha*L(x) and L(x+y) = L(x)+L(y), hence L(sum(alpha_j * v_j)) = sum(alpha_j * L(v_j)).'),
(8, 'Matrices and Matrix-Vector Product Ax (2.4)', '"It Goes Both Ways": f linear <=> f(x) = Ax where column a_j = L(e_j) = A*e_j and Ax = sum(x_j * a_j).'),
(9, 'Zero, Identity, Diagonal, and Triangular Matrices (3.2.1-3.2.4)', 'Special matrices tied to special linear maps: 0, I_n = (e_0 | ... | e_(n-1)), trace, diagonal D, lower/upper triangular (L intersect U = D).'),
(10, 'Matvec Algorithms: DOT vs AXPY (3.4)', 'Computing y := Ax + y row-wise via DOT or column-wise via AXPY (loop interchange); cost 2mn flops.');

-- 3. Topic <-> Category links (18 rows)
INSERT IGNORE INTO topic_categories (topic_id, category_id) VALUES
(1, 1),
(2, 1),
(3, 1), (3, 4),
(4, 1), (4, 4),
(5, 1), (5, 4),
(6, 1), (6, 2),
(7, 2),
(8, 1), (8, 2), (8, 3),
(9, 3),
(10, 1), (10, 3), (10, 4);

-- 4. Prerequisites (19 rows)
INSERT IGNORE INTO prerequisites (prereq_topic_id, topic_id, description) VALUES
(1, 2, 'e_j are specific vectors in R^n with a single 1 and 0s elsewhere.'),
(1, 3, 'COPY, ADD, SCAL, and subtraction operate component-wise on vectors in R^n.'),
(1, 5, 'Defines inner product x^T * y = sum(x_i * y_i) between two vectors of equal size.'),
(1, 6, 'Maps input vectors in R^n to output vectors in R^m.'),
(2, 4, 'Any vector x in R^n expands as a linear combination x = sum(x_i * e_i).'),
(2, 5, 'Dot product with e_i extracts component x_i = e_i^T * x.'),
(2, 8, 'Column j of matrix A is defined directly by transforming e_j: a_j = L(e_j).'),
(2, 9, 'The identity matrix has unit basis vectors as its columns: I_n = (e_0 | ... | e_(n-1)).'),
(3, 4, 'Combines scaling and vector addition into y := alpha*x + y and general sums sum(x_j * v_j).'),
(4, 7, 'Linearity L(alpha*x + beta*y) = alpha*L(x) + beta*L(y) means L preserves all linear combinations.'),
(4, 8, 'Matrix-vector multiplication Ax = sum(x_j * a_j) is a linear combination of A''s columns.'),
(4, 10, 'Column-by-column matvec accumulates y via AXPY updates.'),
(5, 8, 'Extracts individual matrix entries via a_(i,j) = e_i^T * (A * e_j).'),
(5, 10, 'Row-by-row matvec computes each output entry as a DOT product.'),
(6, 7, 'Linear transformations are vector functions preserving scaling and addition.'),
(7, 8, '"It Goes Both Ways": f is linear <=> f(x) = Ax for a unique matrix A.'),
(7, 9, 'Zero, identity, scaling, and triangular maps correspond to 0, I, D, L, and U matrices.'),
(8, 9, 'Identifies key structural matrix classes; L intersect U = Diagonal.'),
(8, 10, 'Turns Ax into concrete row-wise (DOT) and column-wise (AXPY) algorithms (2mn flops).');
