SELECT who.label AS who, me.type, a.label AS from_edge, b.label AS to_edge
FROM element AS me
JOIN member AS s  ON s.container_id = me.id AND s.role = 'from'
JOIN member AS t  ON t.container_id = me.id AND t.role = 'to'
JOIN member AS af ON af.container_id = t.member_id AND af.role = 'from'
JOIN member AS at ON at.container_id = t.member_id AND at.role = 'to'
JOIN element AS who ON who.id = s.member_id
JOIN element AS a   ON a.id = af.member_id
JOIN element AS b   ON b.id = at.member_id
WHERE me.type = 'asserts';
