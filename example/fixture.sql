CREATE TABLE observations (route,expected,observed);
INSERT INTO observations VALUES
    ('/health',200,200),
    ('/missing',404,500);
