-- Solution 07: Hotel scorecard
-- order: no
SELECT hotel,
       COUNT(*) AS bookings,
       100.0 * AVG(is_canceled) AS cancel_pct,
       SUM(CASE WHEN is_canceled = 0 AND adr > 0 THEN adr * nights END)
         / SUM(CASE WHEN is_canceled = 0 AND adr > 0 THEN nights END) AS adr
FROM hotel_bookings
GROUP BY hotel;
