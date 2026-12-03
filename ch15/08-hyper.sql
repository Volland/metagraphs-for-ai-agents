SELECT round(avg(arity), 2) AS avg_arity,
       min(arity) AS min_arity, max(arity) AS max_arity
FROM (SELECT hyperedge_id, count(*) AS arity
      FROM incidence GROUP BY hyperedge_id);
