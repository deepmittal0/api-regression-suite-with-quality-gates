SELECT route,expected,observed,expected=observed AS passed
FROM observations
ORDER BY passed,route;
