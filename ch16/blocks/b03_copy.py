import real_ladybug as lb

db = lb.Database("ch16.lbdb")          # one file on disk; lb.Database() is in-memory
conn = lb.Connection(db)

pairs = [("Person", "Meeting"), ("Room", "Meeting"), ("Project", "Meeting"),
         ("Person", "Decision"), ("Release", "Decision"),
         ("Person", "Incident"), ("Release", "Incident")]
for src, dst in pairs:
    conn.execute(f"COPY IncidentTo FROM 'data/{src}_{dst}.csv' "
                 f"(from='{src}', to='{dst}', header=true)")

res = conn.execute("MATCH ()-[r:IncidentTo]->() RETURN count(r) AS incidences")
print(res.get_all())
