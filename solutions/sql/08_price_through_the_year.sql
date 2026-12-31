-- Solution 08: Price through the year
-- order: yes
SELECT strftime('%m', arrival_date) AS month,
       SUM(CASE WHEN hotel = 'City Hotel' THEN adr * nights END) * 1.0
         / SUM(CASE WHEN hotel = 'City Hotel' THEN nights END) AS city_adr,
       SUM(CASE WHEN hotel = 'Resort Hotel' THEN adr * nights END) * 1.0
         / SUM(CASE WHEN hotel = 'Resort Hotel' THEN nights END) AS resort_adr
FROM hotel_bookings
WHERE is_canceled = 0 AND adr > 0 AND nights > 0
  AND arrival_date BETWEEN '2016-01-01' AND '2016-12-31'
GROUP BY month
ORDER BY month;
