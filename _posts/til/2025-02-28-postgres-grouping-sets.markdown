---
layout: post
title: "Postgres grouping sets"
date: 2025-02-28
categories: til
tags: [sql, postgres]
---

`GROUP BY GROUPING SETS` and `GROUPING()`

Example from the linked article:

```sql
SELECT
    GROUPING(course_name) grouping_course,
    GROUPING(segment) grouping_segment,
    course_name,
    segment,
    SUM (quantity)
FROM
    geeksforgeeks_courses
GROUP BY
    GROUPING SETS (
        (course_name, segment),
        (course_name),
        (segment),
        ()
    )
ORDER BY
    course_name,
    segment;
```

Source: <https://www.geeksforgeeks.org/postgresql-grouping-sets/>
