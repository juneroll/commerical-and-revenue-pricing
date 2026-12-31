-- Solution 09: Who pays the bills
-- order: yes
SELECT market_segment,
       SUM(adr * nights) AS revenue,
       100.0 * SUM(adr * nights) / SUM(SUM(adr * nights)) OVER () AS share_pct
FROM hotel_bookings
WHERE is_canceled = 0 AND adr > 0
GROUP BY market_segment
ORDER BY revenue DESC;
