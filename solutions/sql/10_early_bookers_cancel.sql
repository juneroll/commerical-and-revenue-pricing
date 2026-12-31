-- Solution 10: Early bookers cancel more
-- order: no
SELECT CASE WHEN lead_time_days <= 7 THEN '0-7'
            WHEN lead_time_days <= 30 THEN '8-30'
            WHEN lead_time_days <= 90 THEN '31-90'
            WHEN lead_time_days <= 180 THEN '91-180'
            ELSE '181+' END AS lead_time_group,
       COUNT(*) AS bookings,
       100.0 * AVG(is_canceled) AS cancel_pct
FROM hotel_bookings
GROUP BY lead_time_group;
