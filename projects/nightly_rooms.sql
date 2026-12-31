-- Rooms sold and room revenue for each night at the Resort Hotel.
-- Change the two dates on the next line. Used in Project 3.
WITH RECURSIVE nights(night) AS (
    SELECT '2016-08-08'
    UNION ALL
    SELECT date(night, '+1 day') FROM nights WHERE night < '2016-08-14'
)
SELECT n.night,
       COUNT(*) AS rooms_sold,
       SUM(h.adr) / COUNT(*) AS adr
FROM nights n
JOIN hotel_bookings h
  ON h.hotel = 'Resort Hotel'
 AND h.is_canceled = 0
 AND h.nights > 0
 AND h.arrival_date <= n.night
 AND n.night < date(h.arrival_date, '+' || h.nights || ' days')
GROUP BY n.night
ORDER BY n.night;
