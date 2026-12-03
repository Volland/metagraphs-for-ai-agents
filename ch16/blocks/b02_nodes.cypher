COPY Person FROM 'data/people.csv' (header=true);
CREATE (:Room {name: 'Room A'}), (:Project {name: 'Project Atlas'}), (:Release {name: 'Atlas v2'});
CREATE (:Meeting {id: 'm1', title: 'Atlas planning', held_on: date('2026-03-02')}),
       (:Decision {id: 'd1', action: 'ship v2', decided_at: timestamp('2026-03-02 10:50:00')}),
       (:Incident {id: 'o17', severity: 'SEV-2', started_at: timestamp('2026-03-09 08:12:00')}),
       (:Meeting {id: 'm2', title: 'Outage-17 follow-up', held_on: date('2026-03-10')});
