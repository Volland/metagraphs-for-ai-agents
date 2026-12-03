CREATE TABLE meeting_wide (
  id        INTEGER PRIMARY KEY,
  attendee1 TEXT, attendee2 TEXT, attendee3 TEXT,
  room      TEXT, topic TEXT
);
INSERT INTO meeting_wide VALUES
  (1, 'Alice', 'Bob', 'Carol', 'Room A', 'Project Atlas'),
  (2, 'Bob', 'Carol', NULL,    'Room A', 'Project Atlas');
SELECT id FROM meeting_wide
WHERE 'Carol' IN (attendee1, attendee2, attendee3);
