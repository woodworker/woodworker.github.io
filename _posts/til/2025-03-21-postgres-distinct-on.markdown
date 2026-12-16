---
layout: post
title: "Postgres DISTINCT ON"
date: 2025-03-21
categories: til
tags: [postgres, sql]
---

If you do a `SELECT DISTINCT` all your fields will be checked for distinctness, but if you just want to have
a few fields made distinct and then show the data you can use `DISTINCT ON`
a nice and easy way if you want to have a glimpse of sample data in a table

Example:

```sql
SELECT DISTINCT ON (type1, type2)
id, type1, type2, text_field, other_data
FROM table
```

this will return a "sample row" for every possible type1, type2 mixture

Source: <https://www.geeksforgeeks.org/postgresql-distinct-on-expression/>
