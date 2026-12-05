SELECT
    count(*) AS "Routes checked",
    sum(passed) AS "Passing contracts",
    sum(1-passed) AS "Regressions"
FROM result;
