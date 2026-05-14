# BIRD Mini-Dev — 2026-05-10T23:11:43+00:00

## Configuration
- **run_id**: 20260510_212541
- **tier**: smoke
- **tier_targets**: {'name': 'full', 'total': 500, 'simple': 148, 'moderate': 250, 'challenging': 102, 'max_dbs': 11, 'per_db_cap': 99}
- **max_queries**: None
- **seed**: 42
- **models**: ['gemini-2.5-flash']
- **model_provider_map**: {'gemini-2.5-flash': 'google/gemini-2.5-flash'}
- **sampled_count**: 500
- **difficulty_histogram**: {'simple': 148, 'moderate': 250, 'challenging': 102}
- **db_histogram**: {'debit_card_specializing': 30, 'student_club': 48, 'thrombosis_prediction': 50, 'european_football_2': 51, 'formula_1': 66, 'superhero': 52, 'codebase_community': 49, 'card_games': 52, 'toxicology': 40, 'california_schools': 30, 'financial': 32}
- **question_ids**: [1471, 1472, 1473, 1476, 1479, 1480, 1481, 1482, 1483, 1484, 1486, 1490, 1493, 1498, 1500, 1501, 1505, 1506, 1507, 1509, 1514, 1515, 1521, 1524, 1525, 1526, 1528, 1529, 1531, 1533, 1312, 1317, 1322, 1323, 1331, 1334, 1338, 1339, 1340, 1344, 1346, 1350, 1351, 1352, 1356, 1357, 1359, 1361, 1362, 1368, 1371, 1375, 1376, 1378, 1380, 1381, 1387, 1389, 1390, 1392, 1394, 1398, 1399, 1401, 1403, 1404, 1405, 1409, 1410, 1411, 1422, 1426, 1427, 1432, 1435, 1457, 1460, 1464, 1149, 1150, 1152, 1153, 1155, 1156, 1157, 1162, 1164, 1166, 1168, 1169, 1171, 1175, 1179, 1185, 1187, 1189, 1192, 1195, 1198, 1201, 1205, 1208, 1209, 1220, 1225, 1227, 1229, 1231, 1232, 1235, 1238, 1239, 1241, 1242, 1243, 1247, 1251, 1252, 1254, 1255, 1256, 1257, 1265, 1267, 1270, 1275, 1281, 1302, 1025, 1028, 1029, 1030, 1031, 1032, 1035, 1036, 1037, 1039, 1040, 1042, 1044, 1048, 1057, 1058, 1068, 1076, 1078, 1079, 1080, 1084, 1088, 1091, 1092, 1094, 1096, 1098, 1102, 1103, 1105, 1107, 1110, 1113, 1114, 1115, 1116, 1122, 1124, 1130, 1133, 1134, 1135, 1136, 1139, 1141, 1144, 1145, 1146, 1147, 1148, 846, 847, 850, 854, 857, 859, 861, 862, 865, 866, 868, 869, 872, 875, 877, 879, 880, 881, 884, 892, 894, 895, 896, 897, 898, 901, 902, 904, 906, 909, 910, 912, 915, 928, 930, 931, 933, 937, 940, 944, 945, 948, 950, 951, 954, 955, 959, 960, 962, 963, 964, 967, 971, 972, 977, 978, 981, 988, 989, 990, 717, 994, 1001, 1002, 1003, 1011, 1014, 719, 723, 724, 726, 728, 730, 732, 733, 736, 737, 738, 739, 740, 743, 744, 745, 747, 750, 751, 753, 758, 760, 761, 764, 765, 766, 769, 772, 773, 775, 779, 781, 782, 785, 786, 788, 790, 791, 792, 794, 796, 797, 798, 800, 801, 806, 819, 822, 824, 825, 829, 531, 532, 533, 539, 537, 544, 547, 549, 555, 557, 563, 565, 567, 568, 571, 572, 573, 576, 578, 581, 584, 586, 587, 592, 595, 598, 604, 629, 633, 634, 637, 639, 640, 665, 669, 671, 672, 678, 682, 683, 685, 687, 694, 701, 704, 705, 707, 710, 716, 340, 341, 344, 345, 346, 347, 349, 352, 356, 358, 366, 368, 371, 377, 379, 383, 391, 397, 402, 405, 407, 408, 409, 412, 414, 415, 416, 422, 424, 427, 440, 459, 462, 465, 466, 468, 469, 472, 473, 474, 477, 479, 480, 483, 484, 486, 487, 518, 522, 528, 529, 530, 195, 197, 198, 200, 201, 206, 207, 208, 212, 213, 215, 218, 219, 220, 226, 227, 228, 230, 231, 232, 234, 236, 239, 240, 242, 243, 244, 245, 247, 248, 249, 253, 255, 260, 263, 268, 273, 281, 282, 327, 5, 11, 12, 17, 23, 24, 25, 26, 27, 28, 31, 32, 37, 36, 39, 40, 41, 45, 46, 47, 48, 50, 62, 72, 77, 79, 82, 83, 85, 87, 89, 92, 93, 94, 95, 98, 99, 100, 112, 115, 116, 117, 118, 125, 128, 136, 137, 138, 129, 145, 149, 152, 159, 168, 169, 173, 186, 189, 192, 194, 119, 120]
- **started_at**: 2026-05-10T21:25:41+00:00
- **grader**: BIRD-official EX + Soft F1 (github.com/bird-bench/mini_dev/evaluation)
- **finished_at**: 2026-05-10T23:11:42+00:00

## EX (Execution Accuracy) — BIRD-official metric

| Model | Simple | Moderate | Challenging | **Total** |
|---|---|---|---|---|
| gemini-2.5-flash | 52.03 (148) | 39.20 (250) | 21.57 (102) | 39.40 (500) |

## Soft F1 — BIRD-official partial-credit metric

| Model | Simple | Moderate | Challenging | **Total** |
|---|---|---|---|---|
| gemini-2.5-flash | 57.34 (148) | 42.91 (250) | 26.42 (102) | 43.82 (500) |

## Cost & token usage

| Model | Tokens (in / out) | Avg per Q (in / out) | Avg latency | Total cost |
|---|---|---|---|---|
| gemini-2.5-flash | 4900072 / 1093742 | 9800 / 2187 | 12.7s | $0.696 |

## EX by database

| DB | gemini-2.5-flash |
|---|---|
| california_schools | 27 (8/30) |
| card_games | 40 (21/52) |
| codebase_community | 45 (22/49) |
| debit_card_specializing | 27 (8/30) |
| european_football_2 | 31 (16/51) |
| financial | 22 (7/32) |
| formula_1 | 36 (24/66) |
| student_club | 52 (25/48) |
| superhero | 67 (35/52) |
| thrombosis_prediction | 36 (18/50) |
| toxicology | 32 (13/40) |

## All failures (EX=0)


### gemini-2.5-flash (303 failures)

- q1471 (debit_card_specializing/simple) F1=0.00 — no SQL generated
  - **Q**: What is the ratio of customers who pay in EUR against customers who pay in CZK?
  - **Hint**: ratio of customers who pay in EUR against customers who pay in CZK = count(Currency = 'EUR') / count(Currency = 'CZK').
  - **Reference**: `SELECT CAST(SUM(CASE WHEN Currency = 'EUR' THEN 1 ELSE 0 END) AS REAL) / NULLIF(SUM(CASE WHEN Currency = 'CZK' THEN 1 ELSE 0 END), 0) FROM customers`
- q1472 (debit_card_specializing/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: In 2012, who had the least consumption in LAM?
  - **Hint**: Year 2012 can be presented as Between 201201 And 201212; The first 4 strings of the Date values in the yearmonth table can represent year.
  - **Generated**: `SELECT ym.customerid AS customer_id,
       ym.consumption AS total_consumption
FROM yearmonth ym
JOIN customers c ON ym.customerid = c.customerid
WHERE c.segment ILIKE 'LAM'
  AND ym.date LIKE '2012%'
ORDER BY ym.consumption ASC
LIMIT 1;`
  - **Reference**: `SELECT T1.CustomerID FROM customers AS T1 INNER JOIN yearmonth AS T2 ON T1.CustomerID = T2.CustomerID WHERE T1.Segment = 'LAM' AND SUBSTR(T2.Date, 1, 4) = '2012' GROUP BY T1.CustomerID ORDER BY SUM(T2.Consumption) ASC NULLS FIRST LIMIT 1`
- q1476 (debit_card_specializing/challenging) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What was the difference in gas consumption between CZK-paying customers and EUR-paying customers in 2012?
  - **Hint**: cast the consumption into float when perform calculation; Year 2012 can be presented as Between 201201 And 201212; The first 4 strings of the Date values in the yearmonth table can represent year; Dif
  - **Generated**: `SELECT SUM(CASE
               WHEN c.currency = 'CZK' THEN t.amount
               ELSE 0
           END) - SUM(CASE
                          WHEN c.currency = 'EUR' THEN t.amount
                          ELSE 0
                      END) AS consumption_difference
FROM transactions_1k AS t
JOIN c`
  - **Reference**: `SELECT SUM(CASE WHEN T1.Currency = 'CZK' THEN CAST(T2.Consumption AS float) ELSE 0 END) -SUM(CASE WHEN T1.Currency = 'EUR' THEN CAST(T2.Consumption AS float) ELSE 0 END) FROM customers AS T1 INNER JOIN yearmonth AS T2 ON T1.CustomerID = T2.CustomerID WHERE substring(T2.Date, 1, 4) = '2012'`
- q1479 (debit_card_specializing/moderate) F1=0.00 — no SQL generated
  - **Q**: Which year recorded the most consumption of gas paid in CZK?
  - **Hint**: The first 4 strings of the Date values in the yearmonth table can represent year.
  - **Reference**: `SELECT SUBSTR(T2.Date, 1, 4) FROM customers AS T1 INNER JOIN yearmonth AS T2 ON T1.CustomerID = T2.CustomerID WHERE T1.Currency = 'CZK' GROUP BY SUBSTR(T2.Date, 1, 4) ORDER BY SUM(T2.Consumption) DESC NULLS LAST LIMIT 1`
- q1480 (debit_card_specializing/moderate) F1=0.00 — EX=0, F1=0.00 | actual=0 / expected=1 rows
  - **Q**: What was the gas consumption peak month for SME customers in 2013?
  - **Hint**: Year 2013 can be presented as Between 201301 And 201312; The first 4 strings of the Date values in the yearmonth table can represent year; The 5th and 6th string of the date can refer to month.
  - **Generated**: `SELECT EXTRACT(MONTH
               FROM t.date) AS consumption_month,
       SUM(t.amount) AS total_gas_consumption
FROM transactions_1k t
JOIN customers c ON t.customerid = c.customerid
WHERE c.segment ILIKE 'SME'
  AND EXTRACT(YEAR
              FROM t.date) = 2013
GROUP BY EXTRACT(MONTH
        `
  - **Reference**: `SELECT SUBSTR(T2.Date, 5, 2) FROM customers AS T1 INNER JOIN yearmonth AS T2 ON T1.CustomerID = T2.CustomerID WHERE SUBSTR(T2.Date, 1, 4) = '2013' AND T1.Segment = 'SME' GROUP BY SUBSTR(T2.Date, 5, 2) ORDER BY SUM(T2.Consumption) DESC NULLS LAST LIMIT 1`
- q1481 (debit_card_specializing/challenging) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What is the difference in the annual average consumption of the customers with the least amount of consumption paid in CZK for 2013 between SME and LAM, LAM and KAM, and KAM and SME?
  - **Hint**: annual average consumption of customer with the lowest consumption in each segment = total consumption per year / the number of customer with lowest consumption in each segment; Difference in annual a
  - **Generated**: `WITH CustomerAnnualConsumption AS
  (SELECT c.customerid,
          c.segment,
          SUM(ym.consumption) AS total_annual_consumption
   FROM yearmonth ym
   JOIN customers c ON ym.customerid = c.customerid
   WHERE SUBSTRING(ym.date, 1, 4) = '2013'
     AND c.currency ILIKE 'CZK'
   GROUP BY c.c`
  - **Reference**: `SELECT CAST(SUM(CASE WHEN T1.Segment = 'SME' THEN T2.Consumption ELSE 0 END) AS REAL) / NULLIF(COUNT(T1.CustomerID), 0) - CAST(SUM(CASE WHEN T1.Segment = 'LAM' THEN T2.Consumption ELSE 0 END) AS REAL) / NULLIF(COUNT(T1.CustomerID), 0), CAST(SUM(CASE WHEN T1.Segment = 'LAM' THEN T2.Consumption ELSE 0`
- q1482 (debit_card_specializing/challenging) F1=0.00 — no SQL generated
  - **Q**: Which of the three segments—SME, LAM and KAM—has the biggest and lowest percentage increases in consumption paid in EUR between 2012 and 2013?
  - **Hint**: Increase or Decrease = consumption for 2013 - consumption for 2012; Percentage of Increase = (Increase or Decrease / consumption for 2013) * 100%; The first 4 strings of the Date values in the yearmon
  - **Reference**: `SELECT CAST((SUM(CASE WHEN T1.Segment = 'SME' AND T2.Date LIKE '2013%' THEN T2.Consumption ELSE 0 END) - SUM(CASE WHEN T1.Segment = 'SME' AND T2.Date LIKE '2012%' THEN T2.Consumption ELSE 0 END)) AS REAL) * 100 / NULLIF(SUM(CASE WHEN T1.Segment = 'SME' AND T2.Date LIKE '2012%' THEN T2.Consumption EL`
- q1483 (debit_card_specializing/simple) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: How much did customer 6 consume in total between August and November 2013?
  - **Hint**: Between August And November 2013 refers to Between 201308 And 201311; The first 4 strings of the Date values in the yearmonth table can represent year; The 5th and 6th string of the date can refer to 
  - **Generated**: `SELECT SUM(ym.consumption) AS total_consumption_amount
FROM yearmonth AS ym
WHERE ym.customerid = 6
  AND ym.date >= '2013-08'
  AND ym.date <= '2013-11';`
  - **Reference**: `SELECT SUM(Consumption) FROM yearmonth WHERE CustomerID = 6 AND Date BETWEEN '201308' AND '201311'`
- q1486 (debit_card_specializing/simple) F1=0.50 — EX=0, F1=0.50 | actual=1 / expected=1 rows
  - **Q**: Is it true that more SMEs pay in Czech koruna than in euros? If so, how many more?
  - **Hint**: Amount of more SMEs = Total of SMEs pay using Currency CZK - Total of SMEs pay using Currency EUR
  - **Generated**: `SELECT SUM(CASE
               WHEN c.currency = 'CZK' THEN 1
               ELSE 0
           END) AS smes_czk_count,
       SUM(CASE
               WHEN c.currency = 'EUR' THEN 1
               ELSE 0
           END) AS smes_eur_count,
       (SUM(CASE
                WHEN c.currency = 'CZK' THEN `
  - **Reference**: `SELECT SUM(CASE WHEN Currency = 'CZK' THEN 1 ELSE 0 END) - SUM(CASE WHEN Currency = 'EUR' THEN 1 ELSE 0 END) FROM customers WHERE Segment = 'SME'`
- q1490 (debit_card_specializing/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: How many percent of LAM customer consumed more than 46.73?
  - **Hint**: Percentage of LAM customer consumed more than 46.73 = (Total no. of LAM customers who consumed more than 46.73 / Total no. of LAM customers) * 100.
  - **Generated**: `SELECT CAST(COUNT(DISTINCT CASE
                               WHEN ym.consumption > 46.73 THEN c.customerid
                               ELSE NULL
                           END) AS NUMERIC) * 100.0 / COUNT(DISTINCT c.customerid) AS percent_lam_customers_above_threshold
FROM customers c
JOIN year`
  - **Reference**: `SELECT CAST(SUM(CASE WHEN T2.Consumption > 46.73 THEN 1 ELSE 0 END) AS REAL) * 100 / NULLIF(COUNT(T1.CustomerID), 0) FROM customers AS T1 INNER JOIN yearmonth AS T2 ON T1.CustomerID = T2.CustomerID WHERE T1.Segment = 'LAM'`
- q1493 (debit_card_specializing/simple) F1=0.00 — no SQL generated
  - **Q**: In February 2012, what percentage of customers consumed more than 528.3?
  - **Hint**: February 2012 refers to '201202' in yearmonth.date; The first 4 strings of the Date values in the yearmonth table can represent year; The 5th and 6th string of the date can refer to month.
  - **Reference**: `SELECT CAST(SUM(CASE WHEN Consumption > 528.3 THEN 1 ELSE 0 END) AS REAL) * 100 / NULLIF(COUNT(CustomerID), 0) FROM yearmonth WHERE Date = '201202'`
- q1498 (debit_card_specializing/simple) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What is the highest monthly consumption in the year 2012?
  - **Hint**: cast the consumption into float when perform calculation; The first 4 strings of the Date values in the yearmonth table can represent year; The 5th and 6th string of the date can refer to month.
  - **Generated**: `SELECT MAX(monthly_consumption) AS highest_monthly_consumption
FROM
  (SELECT SUBSTRING(ym.date, 1, 7) AS month_year,
          SUM(ym.consumption) AS monthly_consumption
   FROM yearmonth AS ym
   WHERE SUBSTRING(ym.date, 1, 4) = '2012'
   GROUP BY SUBSTRING(ym.date, 1, 7)) AS monthly_sums;`
  - **Reference**: `SELECT SUM(CAST(Consumption AS float)) FROM yearmonth WHERE SUBSTR(Date, 1, 4) = '2012' GROUP BY SUBSTR(Date, 5, 2) ORDER BY SUM(Consumption) DESC NULLS LAST LIMIT 1`
- q1500 (debit_card_specializing/simple) F1=0.00 — EX=0, F1=0.00 | actual=0 / expected=976 rows
  - **Q**: Please list the product description of the products consumed in September, 2013.
  - **Hint**: September 2013 refers to 201309; The first 4 strings of the Date values in the yearmonth table can represent year; The 5th and 6th string of the date can refer to month.
  - **Generated**: `SELECT DISTINCT p.description AS product_description
FROM products AS p
JOIN transactions_1k AS t ON p.productid = t.productid
WHERE EXTRACT(YEAR
              FROM t.date) = 2013
  AND EXTRACT(MONTH
              FROM t.date) = 9;`
  - **Reference**: `SELECT T3.Description FROM transactions_1k AS T1 INNER JOIN yearmonth AS T2 ON T1.CustomerID = T2.CustomerID INNER JOIN products AS T3 ON T1.ProductID = T3.ProductID WHERE T2.Date = '201309'`
- q1501 (debit_card_specializing/moderate) F1=0.00 — EX=0, F1=0.00 | actual=0 / expected=2 rows
  - **Q**: Please list the countries of the gas stations with transactions taken place in June, 2013.
  - **Hint**: June 2013 refers to '201306'; The first 4 strings of the Date values in the yearmonth table can represent year; The 5th and 6th string of the date can refer to month;
  - **Generated**: `SELECT DISTINCT gs.country AS gasstation_country
FROM transactions_1k t
JOIN gasstations gs ON t.gasstationid = gs.gasstationid
WHERE EXTRACT(MONTH
              FROM t.date) = 6
  AND EXTRACT(YEAR
              FROM t.date) = 2013;`
  - **Reference**: `SELECT DISTINCT T2.Country FROM transactions_1k AS T1 INNER JOIN gasstations AS T2 ON T1.GasStationID = T2.GasStationID INNER JOIN yearmonth AS T3 ON T1.CustomerID = T3.CustomerID WHERE T3.Date = '201306'`
- q1505 (debit_card_specializing/simple) F1=0.00 — EX=0, F1=0.00 | actual=0 / expected=1 rows
  - **Q**: Among the customers who paid in euro, how many of them have a monthly consumption of over 1000?
  - **Hint**: Pays in euro = Currency = 'EUR'.
  - **Generated**: `SELECT COUNT(DISTINCT c.customerid) AS customer_count_over_1000_eur_monthly
FROM customers c
JOIN transactions_1k t ON c.customerid = t.customerid
WHERE c.currency ILIKE 'EUR'
GROUP BY c.customerid,
         EXTRACT(YEAR
                 FROM t.date),
         EXTRACT(MONTH
                 FROM t.d`
  - **Reference**: `SELECT COUNT(*) FROM yearmonth AS T1 INNER JOIN customers AS T2 ON T1.CustomerID = T2.CustomerID WHERE T2.Currency = 'EUR' AND T1.Consumption > 1000.00`
- q1515 (debit_card_specializing/simple) F1=0.00 — no SQL generated
  - **Q**: What segment did the customer have at 2012/8/23 21:20:00?
  - **Hint**: '2012/8/23' can be represented by '2012-08-23'
  - **Reference**: `SELECT T2.Segment FROM transactions_1k AS T1 INNER JOIN customers AS T2 ON T1.CustomerID = T2.CustomerID WHERE T1.date = '2012-08-23' AND T1.time = '21:20:00'`
- q1524 (debit_card_specializing/simple) F1=0.00 — EX=0, F1=0.00 | actual=0 / expected=1 rows
  - **Q**: What's the nationality of the customer who spent 548.4 in 2012/8/24?
  - **Hint**: '2012/8/24' can be represented by '2012-08-24'; spent 548.4 refers to price = '548.4' 
  - **Generated**: `SELECT gs.country AS customer_nationality
FROM transactions_1k AS t
JOIN gasstations AS gs ON t.gasstationid = gs.gasstationid
WHERE t.price = 548.4
  AND t.date = '2012-08-24';`
  - **Reference**: `SELECT T2.Country FROM transactions_1k AS T1 INNER JOIN gasstations AS T2 ON T1.GasStationID = T2.GasStationID WHERE T1.Date = '2012-08-24' AND T1.Price = '548.4'`
- q1525 (debit_card_specializing/simple) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What is the percentage of the customers who used EUR in 2012/8/25?
  - **Hint**: '2012/8/25' can be represented by '2012-08-25'
  - **Generated**: `SELECT CAST(COUNT(DISTINCT CASE
                               WHEN c.currency ILIKE 'EUR' THEN t.customerid
                           END) AS REAL) * 100.0 / COUNT(DISTINCT t.customerid) AS eur_customer_percentage
FROM transactions_1k t
JOIN customers c ON t.customerid = c.customerid
WHERE t.date `
  - **Reference**: `SELECT CAST(SUM(CASE WHEN T2.Currency = 'EUR' THEN 1 ELSE 0 END) AS REAL) * 100 / NULLIF(COUNT(T1.CustomerID), 0) FROM transactions_1k AS T1 INNER JOIN customers AS T2 ON T1.CustomerID = T2.CustomerID WHERE T1.Date = '2012-08-25'`
- q1526 (debit_card_specializing/challenging) F1=0.00 — no SQL generated
  - **Q**: For the customer who paid 634.8 in 2012/8/25, what was the consumption decrease rate from Year 2012 to 2013?
  - **Hint**: '2012/8/24' can be represented by '2012-08-24'; Consumption decrease rate = (consumption_2012 - consumption_2013) / consumption_2012; paid 634.8 refers to price = '634.8'
  - **Reference**: `SELECT CAST(SUM(CASE WHEN SUBSTR(Date, 1, 4) = '2012' THEN Consumption ELSE 0 END) - SUM(CASE WHEN SUBSTR(Date, 1, 4) = '2013' THEN Consumption ELSE 0 END) AS REAL) / NULLIF(SUM(CASE WHEN SUBSTR(Date, 1, 4) = '2012' THEN Consumption ELSE 0 END), 0) FROM yearmonth WHERE CustomerID = (SELECT T1.Custom`
- q1529 (debit_card_specializing/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What is the amount spent by customer "38508" at the gas stations? How much had the customer spent in January 2012?
  - **Hint**: January 2012 refers to the Date value = '201201'
  - **Generated**: `SELECT t.customerid AS customer_id,
       SUM(t.amount) AS total_spent_at_gas_stations,
       SUM(CASE
               WHEN EXTRACT(YEAR
                            FROM t.date) = 2012
                    AND EXTRACT(MONTH
                                FROM t.date) = 1 THEN t.amount
             `
  - **Reference**: `SELECT SUM(T1.Price ), SUM(CASE WHEN T3.Date = '201201' THEN T1.Price ELSE 0 END) FROM transactions_1k AS T1 INNER JOIN gasstations AS T2 ON T1.GasStationID = T2.GasStationID INNER JOIN yearmonth AS T3 ON T1.CustomerID = T3.CustomerID WHERE T1.CustomerID = '38508'`
- q1531 (debit_card_specializing/moderate) F1=0.29 — EX=0, F1=0.29 | actual=1 / expected=1 rows
  - **Q**: Who is the top spending customer and how much is the average price per single item purchased by this customer? What currency was being used?
  - **Hint**: average price per single item = Total(price) / Total(amount)
  - **Generated**: `WITH top_spending_customer AS
  (SELECT t.customerid
   FROM transactions_1k t
   GROUP BY t.customerid
   ORDER BY SUM(t.price) DESC
   LIMIT 1)
SELECT tsc.customerid AS customer_id,
       c.currency AS customer_currency,
       SUM(t.price) AS total_spending,
       (SUM(t.price) / SUM(t.amount))`
  - **Reference**: `SELECT T2.CustomerID, SUM(T2.Price / NULLIF(T2.Amount, 0)), T1.Currency FROM customers AS T1 INNER JOIN transactions_1k AS T2 ON T1.CustomerID = T2.CustomerID WHERE T2.CustomerID = (SELECT CustomerID FROM yearmonth ORDER BY Consumption DESC NULLS LAST LIMIT 1) GROUP BY T2.CustomerID, T1.Currency`
- q1533 (debit_card_specializing/moderate) F1=0.00 — no SQL generated
  - **Q**: For all the people who paid more than 29.00 per unit of product id No.5. Give their consumption status in the August of 2012.
  - **Hint**: August of 2012 refers to the Date value = '201208' ; Price per unit of product = Price / Amount;
  - **Reference**: `SELECT T2.Consumption FROM transactions_1k AS T1 INNER JOIN yearmonth AS T2 ON T1.CustomerID = T2.CustomerID WHERE T1.Price / NULLIF(T1.Amount, 0) > 29.00 AND T1.ProductID = 5 AND T2.Date = '201208'`
- q1322 (student_club/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=4 rows
  - **Q**: Among the events attended by more than 10 members of the Student_Club, how many of them are meetings?
  - **Hint**: meetings events refers to type = 'Meeting'; attended by more than 10 members refers to COUNT(event_id) > 10
  - **Generated**: `SELECT COUNT(sub.event_id) AS meeting_event_count
FROM
  (SELECT e.event_id
   FROM attendance AS a
   JOIN event AS e ON a.link_to_event = e.event_id
   WHERE e.type ILIKE 'Meeting'
   GROUP BY e.event_id
   HAVING COUNT(a.link_to_member) > 10) AS sub;`
  - **Reference**: `SELECT COUNT(DISTINCT T1.event_id) FROM event AS T1 INNER JOIN attendance AS T2 ON T1.event_id = T2.link_to_event WHERE T1.type = 'Meeting' GROUP BY T1.event_id HAVING COUNT(T2.link_to_event) > 10`
- q1334 (student_club/simple) F1=0.00 — EX=0, F1=0.00 | actual=3 / expected=3 rows
  - **Q**: List the full name of the Student_Club members that grew up in Illinois state.
  - **Hint**: full name of member refers to first_name, last_name
  - **Generated**: `SELECT m.first_name || ' ' || m.last_name AS full_name
FROM member AS m
JOIN zip_code AS z ON m.zip = z.zip_code
WHERE z.state ILIKE 'Illinois';`
  - **Reference**: `SELECT T1.first_name, T1.last_name FROM member AS T1 INNER JOIN zip_code AS T2 ON T1.zip = T2.zip_code WHERE T2.state = 'Illinois'`
- q1338 (student_club/moderate) F1=0.00 — EX=0, F1=0.00 | actual=0 / expected=3 rows
  - **Q**: Was each expense in October Meeting on October 8, 2019 approved?
  - **Hint**: event_name = 'October Meeting' where event_date = '2019-10-08'; approved = True means expenses was approved; approved = False means expenses was not approved
  - **Generated**: `SELECT e.expense_description AS expense_description,
       e.approved AS is_approved
FROM expense AS e
JOIN budget AS b ON e.link_to_budget = b.budget_id
JOIN event AS ev ON b.link_to_event = ev.event_id
WHERE ev.event_name ILIKE 'October Meeting'
  AND ev.event_date = 'October 8, 2019';`
  - **Reference**: `SELECT T3.approved FROM event AS T1 INNER JOIN budget AS T2 ON T1.event_id = T2.link_to_event INNER JOIN expense AS T3 ON T2.budget_id = T3.link_to_budget WHERE T1.event_name = 'October Meeting' AND T1.event_date LIKE '2019-10-08%'`
- q1340 (student_club/moderate) F1=0.00 — no SQL generated
  - **Q**: Calculate the difference of the total amount spent in all events by the Student_Club in year 2019 and 2020.
  - **Hint**: The first 4 strings of the event_date values in the event table can represent year; The difference of the total amount spent = SUBTRACT(spent where YEAR(event_date) = 2019, spent where YEAR(event_date
  - **Reference**: `SELECT SUM(CASE WHEN SUBSTR(T1.event_date, 1, 4) = '2019' THEN T2.spent ELSE 0 END) - SUM(CASE WHEN SUBSTR(T1.event_date, 1, 4) = '2020' THEN T2.spent ELSE 0 END) AS num FROM event AS T1 INNER JOIN budget AS T2 ON T1.event_id = T2.link_to_event`
- q1344 (student_club/simple) F1=0.00 — EX=0, F1=0.00 | actual=0 / expected=1 rows
  - **Q**: What was the notes of the fundraising on 2019/9/14?
  - **Hint**: fundraising on 2019/9/14 refers to source = 'Fundraising' where date_received = '2019-09-14'
  - **Generated**: `SELECT i.notes AS fundraising_notes
FROM income i
WHERE i.source ILIKE 'Fundraising'
  AND i.date_received = '2019/9/14';`
  - **Reference**: `SELECT notes FROM income WHERE source = 'Fundraising' AND date_received = '2019-09-14'`
- q1350 (student_club/moderate) F1=0.00 — EX=0, F1=0.00 | actual=0 / expected=1 rows
  - **Q**: What is the status of the event which bought "Post Cards, Posters" on 2019/8/20?
  - **Hint**: 'Post Cards, Posters' is an expense description; on 2019/8/20 refers to expense_date = '2019-8-20'; status of event refers to event_status
  - **Generated**: `SELECT e.status AS event_status
FROM event AS e
JOIN budget AS b ON e.event_id = b.link_to_event
JOIN expense AS ex ON b.budget_id = ex.link_to_budget
WHERE ex.expense_description ILIKE 'Post Cards, Posters'
  AND ex.expense_date = '2019/8/20';`
  - **Reference**: `SELECT T1.event_status FROM budget AS T1 INNER JOIN expense AS T2 ON T1.budget_id = T2.link_to_budget WHERE T2.expense_description = 'Post Cards, Posters' AND T2.expense_date = '2019-08-20'`
- q1359 (student_club/challenging) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: How many times was the budget in Advertisement for "Yearly Kickoff" meeting more than "October Meeting"?
  - **Hint**: budget in Advertisement refer to category = 'Advertisement' in the budget table; DIVIDE(SUM(amount when event_name = 'Yearly Kickoff'), SUM(amount when event_name = 'October Meeting'))
  - **Generated**: `SELECT COUNT(*) AS comparison_count
FROM
  (SELECT b_yk.amount AS yearly_kickoff_amount
   FROM budget b_yk
   JOIN event e_yk ON b_yk.link_to_event = e_yk.event_id
   WHERE b_yk.category ILIKE 'Advertisement'
     AND e_yk.event_name ILIKE 'Yearly Kickoff') AS yearly_kickoff_budgets
CROSS JOIN
  (S`
  - **Reference**: `SELECT CAST(SUM(CASE WHEN T2.event_name = 'Yearly Kickoff' THEN T1.amount ELSE 0 END) AS REAL) / NULLIF(SUM(CASE WHEN T2.event_name = 'October Meeting' THEN T1.amount ELSE 0 END), 0) FROM budget AS T1 INNER JOIN event AS T2 ON T1.link_to_event = T2.event_id WHERE T1.category = 'Advertisement' AND T2`
- q1375 (student_club/moderate) F1=0.00 — EX=0, F1=0.00 | actual=5 / expected=5 rows
  - **Q**: List all the members of the "School of Applied Sciences, Technology and Education" department.
  - **Hint**: list all members means to list all the full name; full name refers to first_name, last_name;
  - **Generated**: `SELECT m.first_name || ' ' || m.last_name AS member_full_name
FROM member AS m
JOIN major AS ma ON m.link_to_major = ma.major_id
WHERE ma.department ILIKE 'School of Applied Sciences, Technology and Education';`
  - **Reference**: `SELECT T1.first_name, T1.last_name FROM member AS T1 INNER JOIN major AS T2 ON T1.link_to_major = T2.major_id WHERE T2.department = 'School of Applied Sciences, Technology and Education'`
- q1376 (student_club/moderate) F1=0.67 — EX=0, F1=0.67 | actual=1 / expected=1 rows
  - **Q**: Among all the closed events, which event has the highest spend-to-budget ratio?
  - **Hint**: closed events refers to event_name where status = 'Closed'; highest spend-to budget ratio refers to MAX(DIVIDE(spent, amount))
  - **Generated**: `SELECT e.event_name AS event_name,
       (b.spent / b.amount) AS spend_to_budget_ratio
FROM event e
JOIN budget b ON e.event_id = b.link_to_event
WHERE e.status ILIKE 'Closed'
  AND b.amount > 0
ORDER BY (b.spent / b.amount) DESC
LIMIT 1;`
  - **Reference**: `SELECT T2.event_name FROM budget AS T1 INNER JOIN event AS T2 ON T1.link_to_event = T2.event_id WHERE T2.status = 'Closed' ORDER BY T1.spent / NULLIF(T1.amount, 0) DESC NULLS LAST LIMIT 1`
- q1381 (student_club/moderate) F1=0.00 — EX=0, F1=0.00 | actual=29 / expected=29 rows
  - **Q**: List the name of students that have attended more than 7 events.
  - **Hint**: name of students means the full name; full name refers to first_name, last_name; attended more than 7 events refers to COUNT(link_to_event) > 7
  - **Generated**: `SELECT CONCAT(m.first_name, ' ', m.last_name) AS student_full_name
FROM attendance a
JOIN member m ON a.link_to_member = m.member_id
GROUP BY m.member_id,
         m.first_name,
         m.last_name
HAVING COUNT(a.link_to_event) > 7;`
  - **Reference**: `SELECT T1.first_name, T1.last_name FROM member AS T1 INNER JOIN attendance AS T2 ON T1.member_id = T2.link_to_member GROUP BY T1.member_id, T1.first_name, T1.last_name HAVING COUNT(T2.link_to_event) > 7`
- q1389 (student_club/simple) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Which event has the lowest cost?
  - **Hint**: event refers to event_name; lowest cost means MIN(cost)
  - **Generated**: `SELECT e.event_name AS event_name,
       SUM(ex.cost) AS total_event_cost
FROM event e
JOIN budget b ON e.event_id = b.link_to_event
JOIN expense ex ON b.budget_id = ex.link_to_budget
GROUP BY e.event_name
ORDER BY total_event_cost ASC
LIMIT 1;`
  - **Reference**: `SELECT T1.event_name FROM event AS T1 INNER JOIN budget AS T2 ON T1.event_id = T2.link_to_event INNER JOIN expense AS T3 ON T2.budget_id = T3.link_to_budget ORDER BY T3.cost NULLS FIRST LIMIT 1`
- q1390 (student_club/moderate) F1=0.00 — no SQL generated
  - **Q**: Based on the total cost for all event, what is the percentage of cost for Yearly Kickoff event?
  - **Hint**: percentage = DIVIDE(SUM(cost where event_name = 'Yearly Kickoff'), SUM(cost)) * 100
  - **Reference**: `SELECT CAST(SUM(CASE WHEN T1.event_name = 'Yearly Kickoff' THEN T3.cost ELSE 0 END) AS REAL) * 100 / NULLIF(SUM(T3.cost), 0) FROM event AS T1 INNER JOIN budget AS T2 ON T1.event_id = T2.link_to_event INNER JOIN expense AS T3 ON T2.budget_id = T3.link_to_budget`
- q1392 (student_club/simple) F1=0.67 — EX=0, F1=0.67 | actual=1 / expected=1 rows
  - **Q**: Indicate the top source of funds received in September 2019 based on their amount.
  - **Hint**: top source funds refers to MAX(source); September 2019 means date_received BETWEEN '2019-09-01' and '2019-09-30'
  - **Generated**: `SELECT i.source AS fund_source,
       SUM(i.amount) AS total_amount_received
FROM income AS i
WHERE i.date_received LIKE '2019-09-%'
GROUP BY i.source
ORDER BY total_amount_received DESC
LIMIT 1;`
  - **Reference**: `SELECT source FROM income WHERE date_received BETWEEN '2019-09-01' AND '2019-09-30' ORDER BY source DESC NULLS LAST LIMIT 1`
- q1398 (student_club/moderate) F1=0.67 — EX=0, F1=0.67 | actual=1 / expected=1 rows
  - **Q**: Name the event with the highest amount spent on advertisement.
  - **Hint**: Name of event refers to event_name; highest amount spent on advertisement refers to MAX(spent) where category = 'Advertisement'
  - **Generated**: `SELECT e.event_name AS event_name,
       SUM(b.spent) AS total_advertisement_spent
FROM budget b
JOIN event e ON b.link_to_event = e.event_id
WHERE b.category ILIKE 'Advertisement'
GROUP BY e.event_name
ORDER BY total_advertisement_spent DESC
LIMIT 1;`
  - **Reference**: `SELECT T2.event_name FROM budget AS T1 INNER JOIN event AS T2 ON T1.link_to_event = T2.event_id WHERE T1.category = 'Advertisement' ORDER BY T1.spent DESC NULLS LAST LIMIT 1`
- q1399 (student_club/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=14 rows
  - **Q**: Did Maya Mclean attend the 'Women's Soccer' event?
  - **Hint**: Maya Mclean is the full name; full name refers to first_name, last_name; 'Women's Soccer' is an event_name
  - **Generated**: `SELECT COUNT(DISTINCT a.link_to_member) AS attended_event_count
FROM attendance AS a
JOIN member AS m ON a.link_to_member = m.member_id
JOIN event AS e ON a.link_to_event = e.event_id
WHERE m.first_name ILIKE 'Maya'
  AND m.last_name ILIKE 'Mclean'
  AND e.event_name ILIKE 'Women''s Soccer';`
  - **Reference**: `SELECT CASE WHEN T3.event_name = 'Women''s Soccer' THEN 'YES' END AS result FROM member AS T1 INNER JOIN attendance AS T2 ON T1.member_id = T2.link_to_member INNER JOIN event AS T3 ON T2.link_to_event = T3.event_id WHERE T1.first_name = 'Maya' AND T1.last_name = 'Mclean'`
- q1404 (student_club/moderate) F1=0.00 — EX=0, F1=0.00 | actual=2 / expected=1 rows
  - **Q**: Identify the type of expenses and their total value approved for 'October Meeting' event.
  - **Hint**: total value refers to SUM(cost); 'October Meeting' is an event name;
  - **Generated**: `SELECT b.category AS expense_category,
       SUM(e.cost) AS total_approved_value
FROM event ev
JOIN budget b ON ev.event_id = b.link_to_event
JOIN expense e ON b.budget_id = e.link_to_budget
WHERE ev.event_name ILIKE 'October Meeting'
  AND e.approved ILIKE 'true'
GROUP BY b.category
ORDER BY b.cat`
  - **Reference**: `SELECT T1.type, SUM(T3.cost) FROM event AS T1 INNER JOIN budget AS T2 ON T1.event_id = T2.link_to_event INNER JOIN expense AS T3 ON T2.budget_id = T3.link_to_budget WHERE T1.event_name = 'October Meeting' GROUP BY T1.type`
- q1405 (student_club/moderate) F1=0.80 — EX=0, F1=0.80 | actual=4 / expected=4 rows
  - **Q**: Calculate the amount budgeted for 'April Speaker' event. List all the budgeted categories for said event in an ascending order based on their amount budgeted.
  - **Hint**: 'April Speaker' is an event name; amount budgeted refers to SUM(amount); budget categories refers to category
  - **Generated**: `SELECT e.event_name AS event_name,
       b.category AS budget_category,
       b.amount AS budgeted_amount
FROM budget b
JOIN event e ON b.link_to_event = e.event_id
WHERE e.event_name ILIKE 'April Speaker'
ORDER BY b.amount ASC;`
  - **Reference**: `SELECT T2.category, SUM(T2.amount) FROM event AS T1 INNER JOIN budget AS T2 ON T1.event_id = T2.link_to_event WHERE T1.event_name = 'April Speaker' GROUP BY T2.category ORDER BY SUM(T2.amount) ASC`
- q1409 (student_club/simple) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Mention the total expense used on 8/20/2019.
  - **Hint**: total expense refers SUM(cost) where expense_date = '2019-08-20'
  - **Generated**: `SELECT SUM(e.cost) AS total_expense_amount
FROM expense e
WHERE e.expense_date = '8/20/2019';`
  - **Reference**: `SELECT SUM(cost) FROM expense WHERE expense_date = '2019-08-20'`
- q1410 (student_club/simple) F1=0.40 — EX=0, F1=0.40 | actual=1 / expected=1 rows
  - **Q**: List out the full name and total cost that member id "rec4BLdZHS2Blfp4v" incurred?
  - **Hint**: full name refers to first_name, last name
  - **Generated**: `SELECT m.first_name || ' ' || m.last_name AS member_full_name,
       SUM(e.cost) AS total_cost_incurred
FROM member AS m
JOIN expense AS e ON m.member_id = e.link_to_member
WHERE m.member_id = 'rec4BLdZHS2Blfp4v'
GROUP BY m.first_name,
         m.last_name;`
  - **Reference**: `SELECT T1.first_name, T1.last_name, SUM(T2.cost) FROM member AS T1 INNER JOIN expense AS T2 ON T1.member_id = T2.link_to_member WHERE T1.member_id = 'rec4BLdZHS2Blfp4v' GROUP BY T1.first_name, T1.last_name`
- q1422 (student_club/simple) F1=0.00 — EX=0, F1=0.00 | actual=3 / expected=4 rows
  - **Q**: State the category of events were held at MU 215.
  - **Hint**: 'MU 215' is the location of event; 
  - **Generated**: `SELECT DISTINCT e.type AS event_category
FROM event e
WHERE e.location ILIKE 'MU 215';`
  - **Reference**: `SELECT DISTINCT T2.category FROM event AS T1 INNER JOIN budget AS T2 ON T1.event_id = T2.link_to_event WHERE T1.location = 'MU 215'`
- q1427 (student_club/moderate) F1=0.33 — EX=0, F1=0.33 | actual=16 / expected=4 rows
  - **Q**: What are the budget category of the events located at MU 215 and a guest speaker type with a 0 budget spent?
  - **Hint**: budget category refers to category; events located at refers to location; type = 'Guest Speaker'; 0 budget spent refers to spent = 0; 
  - **Generated**: `SELECT b.category AS budget_category
FROM budget b
JOIN event e ON b.link_to_event = e.event_id
WHERE e.location ILIKE 'MU 215'
  AND e.type ILIKE 'Guest Speaker'
  AND b.spent = 0;`
  - **Reference**: `SELECT DISTINCT T2.category, T1.type FROM event AS T1 INNER JOIN budget AS T2 ON T1.event_id = T2.link_to_event WHERE T1.location = 'MU 215' AND T2.spent = 0 AND T1.type = 'Guest Speaker'`
- q1435 (student_club/moderate) F1=0.00 — no SQL generated
  - **Q**: List the names of closed event as "game" that was closed from 3/15/2019 to 3/20/2020.
  - **Hint**: name of events refers event_name; game event that was closed refers to type = 'Game' where status = 'Closed'; event_date BETWEEN '2019-03-15' and '2020-03-20'; 
  - **Reference**: `SELECT DISTINCT event_name FROM event WHERE type = 'Game' AND DATE(SUBSTR(event_date, 1, 10)) BETWEEN '2019-03-15' AND '2020-03-20' AND status = 'Closed'`
- q1464 (student_club/challenging) F1=0.00 — EX=0, F1=0.00 | actual=0 / expected=2 rows
  - **Q**: Write the full names of students who received funds on the date of 9/9/2019 and include the amount received.
  - **Hint**: full name refers to first_name, last_name, amount of funds received refers to amount, received funds on date refers to date_received
  - **Generated**: `SELECT m.first_name || ' ' || m.last_name AS student_full_name,
       i.amount AS amount_received
FROM income i
JOIN member m ON i.link_to_member = m.member_id
WHERE i.date_received = '9/9/2019';`
  - **Reference**: `SELECT DISTINCT T3.first_name, T3.last_name, T4.amount FROM event AS T1 INNER JOIN attendance AS T2 ON T1.event_id = T2.link_to_event INNER JOIN member AS T3 ON T3.member_id = T2.link_to_member INNER JOIN income AS T4 ON T4.link_to_member = T3.member_id WHERE T4.date_received = '2019-09-09'`
- q1149 (thrombosis_prediction/moderate) F1=0.00 — no SQL generated
  - **Q**: Are there more in-patient or outpatient who were male? What is the deviation in percentage?
  - **Hint**: male refers to SEX = 'M'; in-patient refers to Admission = '+'; outpatient refers to Admission = '-'; percentage = DIVIDE(COUNT(ID) where SEX = 'M' and Admission = '+', COUNT(ID) where SEX  = 'M' and 
  - **Reference**: `SELECT CAST(SUM(CASE WHEN Admission = '+' THEN 1 ELSE 0 END) AS REAL) * 100 / NULLIF(SUM(CASE WHEN Admission = '-' THEN 1 ELSE 0 END), 0) FROM Patient WHERE SEX = 'M'`
- q1150 (thrombosis_prediction/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What is the percentage of female patient were born after 1930?
  - **Hint**: female refers to Sex = 'F'; patient who were born after 1930 refers to year(Birthday) > '1930'; calculation = DIVIDE(COUNT(ID) where year(Birthday) > '1930' and SEX = 'F'), (COUNT(ID) where SEX = 'F')
  - **Generated**: `SELECT CAST(SUM(CASE
                    WHEN p.sex ILIKE 'F'
                         AND EXTRACT(YEAR
                                     FROM p.birthday) > 1930 THEN 1
                    ELSE 0
                END) AS REAL) * 100.0 / COUNT(p.id) AS female_patients_born_after_1930_pct
FROM patie`
  - **Reference**: `SELECT CAST(SUM(CASE WHEN TO_CHAR(CAST(Birthday AS TIMESTAMP), 'YYYY') > '1930' THEN 1 ELSE 0 END) AS REAL) * 100 / NULLIF(COUNT(*), 0) FROM Patient WHERE SEX = 'F'`
- q1152 (thrombosis_prediction/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What is the ratio of outpatient to inpatient followed up treatment among all the 'SLE' diagnosed patient?
  - **Hint**: 'SLE' diagnosed patient means Diagnosis = 'SLE'; inpatient refers to Admission = '+'; outpatient refers to Admission = '-'; calculation =  DIVIDE(COUNT(ID) where Diagnosis = 'SLE' and Admission = '+',
  - **Generated**: `SELECT ROUND(CAST(SUM(CASE
                          WHEN p.admission = '+' THEN 1
                          ELSE 0
                      END) AS NUMERIC) / NULLIF(SUM(CASE
                                                        WHEN p.admission = '-' THEN 1
                                         `
  - **Reference**: `SELECT SUM(CASE WHEN Admission = '+' THEN 1.0 ELSE 0 END) / NULLIF(SUM(CASE WHEN Admission = '-' THEN 1 ELSE 0 END), 0) FROM Patient WHERE Diagnosis = 'SLE'`
- q1153 (thrombosis_prediction/simple) F1=0.00 — no SQL generated
  - **Q**: What is the disease patient '30609' diagnosed with. List all the date of laboratory tests done for this patient.
  - **Hint**: '30609' is the Patient ID; disease means Diagnosis
  - **Reference**: `SELECT T1.Diagnosis, T2.Date FROM Patient AS T1 INNER JOIN Laboratory AS T2 ON T1.ID = T2.ID WHERE T1.ID = 30609`
- q1162 (thrombosis_prediction/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: How many female patients who came at the hospital in 1997 was immediately followed at the outpatient clinic?
  - **Hint**: female refers to sex = 'F'; came at the hospital in 1997 refers to year(Description) = '1997'; immediately followed at the outpatient clinic refers to Admission = '-'
  - **Generated**: `SELECT COUNT(DISTINCT p.id) AS patient_count
FROM patient AS p
JOIN examination AS e ON p.id = e.id
WHERE p.sex = 'F'
  AND EXTRACT(YEAR
              FROM p."First Date") = 1997
  AND p.admission = '+(';`
  - **Reference**: `SELECT COUNT(*) FROM Patient WHERE TO_CHAR(CAST(Description AS TIMESTAMP), 'YYYY') = '1997' AND SEX = 'F' AND Admission = '-'`
- q1168 (thrombosis_prediction/challenging) F1=0.40 — EX=0, F1=0.40 | actual=1 / expected=1 rows
  - **Q**: The oldest SJS patient's medical laboratory work was completed on what date, and what age was the patient when they initially arrived at the hospital?
  - **Hint**: The larger the birthday value, the younger the person is, and vice versa; 'SJS' refers to diagnosis; (SUBTRACT(year(`First Date`)), year(Birthday)); age of the patients when they initially arrived at 
  - **Generated**: `SELECT MAX(l.date) AS latest_lab_completion_date,
       (EXTRACT(YEAR
                FROM osp."First Date") - EXTRACT(YEAR
                                                 FROM osp.birthday)) AS age_at_first_arrival_years
FROM
  (SELECT p.id,
          p.birthday,
          p."First Date"
   FROM `
  - **Reference**: `SELECT T1.Date, EXTRACT(YEAR FROM T2."First Date") - EXTRACT(YEAR FROM T2.Birthday) AS Age, T2.Birthday FROM Laboratory AS T1 INNER JOIN Patient AS T2 ON T1.ID = T2.ID WHERE T2.Diagnosis = 'SJS' AND T2.Birthday IS NOT NULL ORDER BY T2.Birthday ASC LIMIT 1`
- q1169 (thrombosis_prediction/challenging) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What is the ratio of male to female patients among all those with abnormal uric acid counts?
  - **Hint**: male refers to SEX = 'M'; female refers to SEX = 'F'; abnormal uric acid refers to UA < = '8.0' where SEX = 'M', UA < = '6.5' where SEX = 'F'; calculation = DIVIDE(SUM(UA <= '8.0' and SEX = 'M'), SUM(
  - **Generated**: `SELECT ROUND(CAST(COUNT(DISTINCT CASE
                                     WHEN p.sex = 'M'
                                          AND l.ua <= 8.0 THEN p.id
                                 END) AS NUMERIC) / NULLIF(CAST(COUNT(DISTINCT CASE
                                                        `
  - **Reference**: `SELECT CAST(SUM(CASE WHEN T2.UA <= 8.0 AND T1.SEX = 'M' THEN 1 ELSE 0 END) AS REAL) / NULLIF(SUM(CASE WHEN T2.UA <= 6.5 AND T1.SEX = 'F' THEN 1 ELSE 0 END), 0) FROM Patient AS T1 INNER JOIN Laboratory AS T2 ON T1.ID = T2.ID`
- q1175 (thrombosis_prediction/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: How old was the patient who had the highest hemoglobin count at the time of the examination, and what is the doctor's diagnosis?
  - **Hint**: How old the patient refers to SUBTRACT(year(`Examination Date`), year(Birthday)); the highest hemoglobin count refers to MAX(HGB); HGB is not NULL;
  - **Generated**: `SELECT EXTRACT(YEAR
               FROM e."Examination Date") - EXTRACT(YEAR
                                                    FROM p.birthday) AS patient_age_at_examination,
       p.diagnosis AS doctor_diagnosis
FROM patient p
JOIN examination e ON p.id = e.id
JOIN laboratory l ON p.id = l.id
AN`
  - **Reference**: `SELECT EXTRACT(YEAR FROM T2.Date) - EXTRACT(YEAR FROM T1.Birthday) AS age_difference, T1.Diagnosis FROM Patient AS T1 INNER JOIN Laboratory AS T2 ON T1.ID = T2.ID WHERE T2.HGB IS NOT NULL ORDER BY T2.HGB DESC LIMIT 1`
- q1179 (thrombosis_prediction/moderate) F1=0.00 — EX=0, F1=0.00 | actual=0 / expected=1 rows
  - **Q**: For the patient who was diagnosed with SLE on 1994/2/19, what was his/her anti-Cardiolipin antibody concentration status on 1993/11/12?
  - **Hint**: diagnosed with SLE refers to Diagnosis = 'SLE'; 1994/2/19 refers to Description = '1994-02-19'; anti-Cardiolipin refers to aCL IgM; 1993/11/12 refers to Examination Date = '1993/11/12'
  - **Generated**: `SELECT e.id AS patient_id,
       e."aCL IgG" AS acl_igg_concentration,
       e."aCL IgM" AS acl_igm_concentration,
       e."aCL IgA" AS acl_iga_concentration
FROM examination AS e
WHERE e.id =
    (SELECT e_sle.id
     FROM examination AS e_sle
     WHERE e_sle.diagnosis ILIKE 'SLE'
       AND e_`
  - **Reference**: `SELECT "aCL IgA", "aCL IgG", "aCL IgM" FROM Examination WHERE ID IN (SELECT ID FROM Patient WHERE Diagnosis = 'SLE' AND Description = '1994-02-19') AND "Examination Date" = '1993-11-12'`
- q1185 (thrombosis_prediction/challenging) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: For the patient who was born on 1959/2/18, what is the decrease rate for his/her total cholesterol from November to December in 1981?
  - **Hint**: born on 1959/2/18 refers to Birthday = '1959-02-18'; calculation = DIVISION(SUBTRACT(SUM(Birthday = '1959-02-18' and Date like '1981-11-%' THEN `T-CHO`), SUM(Birthday = '1959-02-18' and Date like '198
  - **Generated**: `SELECT ROUND(((AVG(CASE
                       WHEN EXTRACT(MONTH
                                    FROM l.date) = 11 THEN l."T-CHO"
                   END) - AVG(CASE
                                  WHEN EXTRACT(MONTH
                                               FROM l.date) = 12 THEN l."T-CH`
  - **Reference**: `SELECT CAST((SUM(CASE WHEN T2.date::text LIKE '1981-11-%' THEN T2."T-CHO" ELSE 0 END) - SUM(CASE WHEN T2.date::text LIKE '1981-12-%' THEN T2."T-CHO" ELSE 0 END)) AS REAL) / NULLIF(SUM(CASE WHEN T2.date::text LIKE '1981-12-%' THEN T2."T-CHO" ELSE 0 END), 0) FROM Patient AS T1 INNER JOIN Laboratory AS`
- q1187 (thrombosis_prediction/moderate) F1=0.00 — EX=0, F1=0.00 | actual=2 / expected=63 rows
  - **Q**: How many patients who were examined between 1987/7/6 and 1996/1/31 had a GPT level greater than 30 and an ALB level less than 4? List them by their ID.
  - **Hint**: examined between 1987/7/6 and 1996/1/31 refers to Date BETWEEN '1987-07-06' AND '1996-01-31'; GPT level greater than 30 refers to GPT > 30; ALB level less than 4 ALB < 4
  - **Generated**: `SELECT DISTINCT p.id AS patient_id
FROM patient p
JOIN examination e ON p.id = e.id
JOIN laboratory l ON p.id = l.id
WHERE e."Examination Date" BETWEEN '1987-07-06' AND '1996-01-31'
  AND l.gpt > 30
  AND l.alb < 4
ORDER BY p.id;`
  - **Reference**: `SELECT DISTINCT ID FROM Laboratory WHERE Date BETWEEN '1987-07-06' AND '1996-01-31' AND GPT > 30 AND ALB < 4`
- q1195 (thrombosis_prediction/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What is the average blood albumin level for female patients with a PLT greater than 400 who have been diagnosed with SLE?
  - **Hint**: average blood albumin level refers to AVG(ALB); female refers to SEX = 'F'; PLT greater than 400 refers to PLT > 400; diagnosed with SLE refers to Diagnosis= 'SLE'
  - **Generated**: `SELECT AVG(l.alb) AS avg_blood_albumin_level
FROM patient AS p
JOIN examination AS e ON p.id = e.id
JOIN laboratory AS l ON p.id = l.id
WHERE p.sex ILIKE 'F'
  AND l.plt > 400
  AND e.diagnosis ILIKE '%SLE%';`
  - **Reference**: `SELECT AVG(T2.ALB) FROM Patient AS T1 INNER JOIN Laboratory AS T2 ON T1.ID = T2.ID WHERE T2.PLT > 400 AND T1.Diagnosis = 'SLE' AND T1.SEX = 'F'`
- q1201 (thrombosis_prediction/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What percentage of patients who were born in 1980 and were diagnosed with RA are women?
  - **Hint**: born in 1980 refers to YEAR(BIRTHDAY) = '1980'; 'RA' refers to Diagnosis='RA' ; women refers to SEX = 'F'; calculation = DIVIDE(SUM(SEX = 'F'), COUNT(SEX)) * 100
  - **Generated**: `WITH PatientsBorn1980AndDiagnosedRA AS
  (SELECT DISTINCT p.id,
                   p.sex
   FROM patient AS p
   JOIN laboratory AS l ON p.id = l.id
   WHERE EXTRACT(YEAR
                 FROM p.birthday) = 1980
     AND l.ra IN ('+',
                  '2+'))
SELECT ROUND(CAST(SUM(CASE
             `
  - **Reference**: `SELECT CAST(SUM(CASE WHEN SEX = 'F' THEN 1 ELSE 0 END) AS REAL) * 100 / NULLIF(COUNT(ID), 0) FROM Patient WHERE Diagnosis = 'RA' AND TO_CHAR(CAST(Birthday AS TIMESTAMP), 'YYYY') = '1980'`
- q1205 (thrombosis_prediction/moderate) F1=0.06 — EX=0, F1=0.06 | actual=67 / expected=67 rows
  - **Q**: Was the patient with the number 57266's uric acid within a normal range?
  - **Hint**: uric acid within a normal range refers to UA > 8.0 and SEX = 'M'OR UA > 6.5 and SEX = 'F'
  - **Generated**: `SELECT p.id AS patient_id,
       p.sex AS patient_sex,
       l.ua AS uric_acid_level,
       CASE
           WHEN (p.sex = 'M'
                 AND l.ua > 8.0)
                OR (p.sex = 'F'
                    AND l.ua > 6.5) THEN TRUE
           ELSE FALSE
       END AS is_uric_acid_normal
FROM`
  - **Reference**: `SELECT CASE WHEN (T1.SEX = 'F' AND T2.UA > 6.5) OR (T1.SEX = 'M' AND T2.UA > 8.0) THEN TRUE ELSE FALSE END FROM Patient AS T1 INNER JOIN Laboratory AS T2 ON T1.ID = T2.ID WHERE T1.ID = 57266`
- q1225 (thrombosis_prediction/moderate) F1=0.00 — no SQL generated
  - **Q**: List and group all patients by sex for total bilirubin (T-BIL) level not within the normal range.
  - **Hint**: List refers to GROUP_CONCAT(DISTINCT ID); total bilirubin (T-BIL) not within normal range refers to T-BIL > = 2.0
  - **Reference**: `SELECT T1.ID, T1.SEX FROM Patient AS T1 INNER JOIN Laboratory AS T2 ON T1.ID = T2.ID WHERE T2."T-BIL" >= 2.0 GROUP BY T1.SEX,T1.ID`
- q1227 (thrombosis_prediction/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What is the average age of the male patient with high cholesterol?
  - **Hint**: average age = DIVIDE(SUM(SUBTRACT(YEAR(NOW()), YEAR(birthday))), COUNT(ID)); male patient refers to sex = 'M'; high cholesterol refers to `T-CHO` > = 250;
  - **Generated**: `SELECT AVG(EXTRACT(YEAR
                   FROM AGE(CURRENT_DATE, p.birthday))) AS average_patient_age
FROM patient p
JOIN laboratory l ON p.id = l.id
WHERE p.sex = 'M'
  AND l."T-CHO" > 200;`
  - **Reference**: `SELECT AVG(EXTRACT(YEAR FROM CURRENT_DATE) - EXTRACT(YEAR FROM T1.Birthday)) FROM Patient AS T1 INNER JOIN Laboratory AS T2 ON T1.ID = T2.ID WHERE T2."T-CHO" >= 250 AND T1.SEX = 'M'`
- q1231 (thrombosis_prediction/challenging) F1=0.00 — no SQL generated
  - **Q**: For patient born between 1936-1956, how many male patients have creatinine phosphokinase beyond the normal range?
  - **Hint**: born between 1936-1956 refers to year(Birthday) BETWEEN '1936' AND '1956'; male patients refers to sex = 'M'; creatinine phosphokinase beyond the normal range refers to CPK > = 250; Should consider DI
  - **Reference**: `SELECT COUNT(DISTINCT T1.ID) FROM Patient AS T1 INNER JOIN Laboratory AS T2 ON T1.ID = T2.ID WHERE TO_CHAR(CAST(T1.Birthday AS TIMESTAMP), 'YYYY') BETWEEN '1936' AND '1956' AND T1.SEX = 'M' AND T2.CPK >= 250`
- q1235 (thrombosis_prediction/moderate) F1=0.08 — EX=0, F1=0.08 | actual=73 / expected=73 rows
  - **Q**: What are the patient's diagnosis for those who has lower red blood blood cell? State their ID and age.
  - **Hint**: patient's diagnosis refers to Diagnosis; lower red blood cell refers to RBC < 3.5; age = SUBTRACT(year(current_timestamp), year(Birthday)); 
  - **Generated**: `SELECT DISTINCT p.id AS patient_id,
                EXTRACT(YEAR
                        FROM CURRENT_DATE) - EXTRACT(YEAR
                                                     FROM p.birthday) AS patient_age,
                p.diagnosis AS patient_diagnosis
FROM patient p
JOIN laboratory l ON p.id =`
  - **Reference**: `SELECT DISTINCT T1.Diagnosis, T1.ID, EXTRACT(YEAR FROM CURRENT_TIMESTAMP) - EXTRACT(YEAR FROM T1.Birthday) AS Age FROM Patient AS T1 INNER JOIN Laboratory AS T2 ON T1.ID = T2.ID WHERE T2.RBC < 3.5`
- q1241 (thrombosis_prediction/challenging) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: For patients with abnormal platelet level, state the number of patients with lower than normal range. How is it compare to the number of patients with higher than normal range?
  - **Hint**: abnormal platelet level refers to PLT <= 100 or PLT >= 400; platelet level lower than normal range refers to PLT < 100; calculation = SUBTRACT(SUM(PLT < 100), SUM(PLT > 400)); platelet level higher th
  - **Generated**: `SELECT SUM(CASE
               WHEN l.plt < 100 THEN 1
               ELSE 0
           END) AS patients_lower_than_normal_count,
       SUM(CASE
               WHEN l.plt > 400 THEN 1
               ELSE 0
           END) AS patients_higher_than_normal_count
FROM laboratory AS l
WHERE l.plt < 100
 `
  - **Reference**: `SELECT SUM(CASE WHEN T2.PLT <= 100 THEN 1 ELSE 0 END) - SUM(CASE WHEN T2.PLT >= 400 THEN 1 ELSE 0 END) FROM Patient AS T1 INNER JOIN Laboratory AS T2 ON T1.ID = T2.ID`
- q1242 (thrombosis_prediction/challenging) F1=0.00 — no SQL generated
  - **Q**: For laboratory examinations take in 1984, list all patients below 50 years old with normal platelet level.
  - **Hint**: laboratory examinations take in 1984 refers to YEAR(Date) = '1984'; below 50 years old = SUBTRACT(year(current_timestamp), year(Birthday)) < 50; normal platelet level refers to PLT between 100 and 400
  - **Reference**: `SELECT DISTINCT T1.ID FROM Patient AS T1 INNER JOIN Laboratory AS T2 ON T1.ID = T2.ID WHERE T2.PLT BETWEEN 100 AND 400 AND EXTRACT(YEAR FROM T2.Date) - EXTRACT(YEAR FROM T1.Birthday) < 50 AND EXTRACT(YEAR FROM T2.Date) = 1984`
- q1243 (thrombosis_prediction/challenging) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: For all patients who are older than 55 years old, what is the percentage of female who has abnormal prothrombin time (PT)?
  - **Hint**: older than 55 years old = SUBTRACT(year(current_timestamp), year(Birthday)) > 55; abnormal prothrombin time (PT) refers to PT > = 14; percentage = DIVIDE(SUM(PT > = 14 AND SEX = 'F'), SUM(PT > = 14)) 
  - **Generated**: `SELECT ROUND((SUM(CASE
                      WHEN l.pt >= 14
                           AND p.sex = 'F' THEN 1.0
                      ELSE 0.0
                  END) / NULLIF(SUM(CASE
                                        WHEN l.pt >= 14 THEN 1.0
                                        ELSE 0.0
 `
  - **Reference**: `SELECT CAST(SUM(CASE WHEN T2.PT >= 14 AND T1.SEX = 'F' THEN 1 ELSE 0 END) AS REAL) * 100 / NULLIF(COUNT(CASE WHEN T2.PT >= 14 THEN 1 ELSE 0 END), 0) FROM Patient AS T1 INNER JOIN Laboratory AS T2 ON T1.ID = T2.ID WHERE EXTRACT(YEAR FROM CURRENT_TIMESTAMP) - EXTRACT(YEAR FROM T1.Birthday) > 55`
- q1247 (thrombosis_prediction/challenging) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Among the male patients who have a normal level of white blood cells, how many of them have an abnormal fibrinogen level?
  - **Hint**: male patients refers to Sex = 'M'; normal level of white blood cells refers to WBC > 3.5 and WBC <9.0; abnormal fibrinogen level refers to FG < = 150 or FG > = 450; Don't compute repetitive ones.
  - **Generated**: `SELECT COUNT(DISTINCT p.id) AS patient_count
FROM patient AS p
JOIN laboratory AS l ON p.id = l.id
WHERE p.sex ILIKE 'M'
  AND l.wbc > 3.5
  AND l.wbc < 9.0
  AND (l.fg <= 150
       OR l.fg >= 450);`
  - **Reference**: `SELECT COUNT(DISTINCT T1.ID) FROM Patient AS T1 INNER JOIN Laboratory AS T2 ON T1.ID = T2.ID WHERE T2.FG <= 150 OR T2.FG >= 450 AND T2.WBC > 3.5 AND T2.WBC < 9.0 AND T1.SEX = 'M'`
- q1251 (thrombosis_prediction/simple) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: How many patients with an Ig G higher than normal?
  - **Hint**: Ig G higher than normal refers to IGG >= 2000; Should consider DISTINCT in the final result;
  - **Generated**: `SELECT COUNT(DISTINCT l.id) AS distinct_patient_count
FROM laboratory l
WHERE l.igg >= 2000;`
  - **Reference**: `SELECT COUNT(DISTINCT T1.ID) FROM Patient AS T1 INNER JOIN Laboratory AS T2 ON T1.ID = T2.ID INNER JOIN Examination AS T3 ON T3.ID = T2.ID WHERE T2.IGG >= 2000`
- q1252 (thrombosis_prediction/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Among the patients with a normal Ig G level, how many of them have symptoms?
  - **Hint**: normal Ig G level refers to IGG > 900 and IGG < 2000; have symptoms refers to Symptoms IS NOT NULL;
  - **Generated**: `SELECT COUNT(DISTINCT l.id) AS patient_count
FROM laboratory l
JOIN examination e ON l.id = e.id
WHERE l.igg > 900
  AND l.igg < 2000
  AND e.symptoms IS NOT NULL;`
  - **Reference**: `SELECT COUNT(T1.ID) FROM Patient AS T1 INNER JOIN Laboratory AS T2 ON T1.ID = T2.ID INNER JOIN Examination AS T3 ON T3.ID = T2.ID WHERE T2.IGG BETWEEN 900 AND 2000 AND NOT T3.Symptoms IS NULL`
- q1254 (thrombosis_prediction/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: How many patients with a normal Ig A level came to the hospital after 1990/1/1?
  - **Hint**: normal Ig A level refers to IGA > 80 AND IGA < 500; came to the hospital after 1990/1/1 refers to YEAR(`First Date`) > = 1990;
  - **Generated**: `SELECT COUNT(DISTINCT p.id) AS patient_count
FROM patient AS p
JOIN laboratory AS l ON p.id = l.id
WHERE l.iga > 80
  AND l.iga < 500
  AND EXTRACT(YEAR
              FROM p."First Date") >= 1990;`
  - **Reference**: `SELECT COUNT(T1.ID) FROM Patient AS T1 INNER JOIN Laboratory AS T2 ON T1.ID = T2.ID WHERE T2.IGA BETWEEN 80 AND 500 AND TO_CHAR(CAST(T1."First Date" AS TIMESTAMP), 'YYYY') > '1990'`
- q1255 (thrombosis_prediction/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: For the patients with an abnormal Ig M level, what is the most common disease they are diagnosed with?
  - **Hint**: abnormal Ig M level refers to IGM <=40 OR IGM >= 400; most common disease refers to MAX(COUNT(Diagnosis));
  - **Generated**: `SELECT e.diagnosis AS most_common_diagnosis,
       COUNT(e.diagnosis) AS diagnosis_count
FROM laboratory l
JOIN examination e ON l.id = e.id
WHERE l.igm <= 40
  OR l.igm >= 400
GROUP BY e.diagnosis
ORDER BY diagnosis_count DESC
LIMIT 1;`
  - **Reference**: `SELECT T1.Diagnosis FROM Patient AS T1 INNER JOIN Laboratory AS T2 ON T1.ID = T2.ID WHERE NOT T2.IGM BETWEEN 40 AND 400 GROUP BY T1.Diagnosis ORDER BY COUNT(T1.Diagnosis) DESC NULLS LAST LIMIT 1`
- q1256 (thrombosis_prediction/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: How many patients with a abnormal C-reactive protein don't have their data recorded?
  - **Hint**: abnormal C-reactive protein refers to CRP ='+'; don't have data recorded refers to Description IS NULL;
  - **Generated**: `SELECT COUNT(DISTINCT p.id) AS patient_count
FROM patient p
JOIN laboratory l ON p.id = l.id
WHERE l.crp = '+'
  AND p.description IS NULL;`
  - **Reference**: `SELECT COUNT(T1.ID) FROM Patient AS T1 INNER JOIN Laboratory AS T2 ON T1.ID = T2.ID WHERE (T2.CRP = '+') AND T1.Description IS NULL`
- q1257 (thrombosis_prediction/challenging) F1=0.00 — no SQL generated
  - **Q**: Among the patients whose creatinine level is abnormal, how many of them aren't 70 yet?
  - **Hint**: creatinine level is abnormal refers to CRE >= 1.5; aren't 70 yet refers to SUBTRACT((YEAR(CURDATE()), YEAR(Birthday))) < 70; 
  - **Reference**: `SELECT COUNT(DISTINCT T1.ID) FROM Patient AS T1 INNER JOIN Laboratory AS T2 ON T1.ID = T2.ID WHERE T2.CRE >= 1.5 AND EXTRACT(YEAR FROM AGE(CURRENT_DATE, T1.Birthday)) < 70`
- q1265 (thrombosis_prediction/moderate) F1=0.00 — no SQL generated
  - **Q**: How many patients have a normal level of anti-ribonuclear protein and have been admitted to the hospital?
  - **Hint**: normal level of anti-ribonuclear protein refers to RNP = '-', '+-'; And'-' means 'negative'; '+-' refers to '0'; admitted to the hospital refers to Admission = '+'; Should consider DISTINCT in the fin
  - **Reference**: `SELECT COUNT(DISTINCT T1.ID) FROM Patient AS T1 INNER JOIN Laboratory AS T2 ON T1.ID = T2.ID WHERE T2.RNP = 'negative' OR T2.RNP = '0' AND T1.Admission = '+'`
- q1267 (thrombosis_prediction/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Among the patients with normal anti-SM, how many of them does not have thrombosis?
  - **Hint**: normal anti-SM refers to SM IN('-', '+-'); SM = 'negative' means '-'; SM = '0' means '+-'; SM = '1' means '+'; does not have thrombosis refers to Thrombosis = 0;
  - **Generated**: `SELECT COUNT(DISTINCT t1.id) AS patient_count
FROM laboratory AS t1
JOIN examination AS t2 ON t1.id = t2.id
WHERE t1.sm IN ('-',
                '+-')
  AND t2.thrombosis = 0;`
  - **Reference**: `SELECT COUNT(T1.ID) FROM Examination AS T1 INNER JOIN Laboratory AS T2 ON T1.ID = T2.ID WHERE T2.SM IN ('negative', '0') AND T1.Thrombosis = 0`
- q1275 (thrombosis_prediction/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Among the patients who has a normal level of anti-centromere and a normal level of anti-SSB, how many of them are male?
  - **Hint**: normal level of anti-centromere refers to CENTROMEA IN('-', '+-'); normal level of anti-SSB refers to SSB IN('-', '+-'); male refers to Sex = 'M'; Should consider DISTINCT in the final result;
  - **Generated**: `SELECT COUNT(DISTINCT p.id) AS male_patient_count
FROM patient AS p
JOIN laboratory AS l ON p.id = l.id
WHERE p.sex = 'M'
  AND l.centromea IN ('-',
                      '+-')
  AND l.ssb IN ('-',
                '+-');`
  - **Reference**: `SELECT COUNT(DISTINCT T1.ID) FROM Patient AS T1 INNER JOIN Laboratory AS T2 ON T1.ID = T2.ID WHERE T2.CENTROMEA IN ('negative', '0') AND T2.SSB IN ('negative', '0') AND T1.SEX = 'M'`
- q1302 (thrombosis_prediction/challenging) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: For the patients with a normal range of creatinine phosphokinase, how many of them have a positive measure of degree of coagulation?
  - **Hint**: normal range of creatinine phosphokinase refers to CPK < 250; positive measure of degree of coagulation refers to KCT = '+' or RVVT = '+' or LAC = '+' ;
  - **Generated**: `SELECT COUNT(DISTINCT l.id) AS patient_count
FROM laboratory l
JOIN examination e ON l.id = e.id
WHERE l.cpk < 250
  AND (e.kct = '+'
       OR e.rvvt = '+'
       OR e.lac = '+');`
  - **Reference**: `SELECT COUNT(T1.ID) FROM Patient AS T1 INNER JOIN Laboratory AS T2 ON T1.ID = T2.ID INNER JOIN Examination AS T3 ON T1.ID = T3.ID WHERE T2.CPK < 250 AND (T3.KCT = '+' OR T3.RVVT = '+' OR T3.LAC = '+')`
- q1028 (european_football_2/challenging) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: In Scotland Premier League, which away team won the most during the 2010 season?
  - **Hint**: Final result should return the Team.team_long_name; Scotland Premier League refers to League.name = 'Scotland Premier League'; away team refers to away_team_api_id; away team that won the most refers 
  - **Generated**: `SELECT t.team_long_name AS away_team_name,
       COUNT(m.id) AS total_away_wins
FROM MATCH m
JOIN league l ON m.league_id = l.id
JOIN country c ON l.country_id = c.id
JOIN team t ON m.away_team_api_id = t.team_api_id
WHERE c.name ILIKE 'Scotland'
  AND l.name ILIKE 'Scotland Premier League'
  AND m`
  - **Reference**: `SELECT teamInfo.team_long_name FROM League AS leagueData INNER JOIN Match AS matchData ON leagueData.id = matchData.league_id INNER JOIN Team AS teamInfo ON matchData.away_team_api_id = teamInfo.team_api_id WHERE leagueData.name = 'Scotland Premier League' AND matchData.season = '2009/2010' AND matc`
- q1029 (european_football_2/moderate) F1=0.00 — EX=0, F1=0.00 | actual=4 / expected=4 rows
  - **Q**: What are the speed in which attacks are put together of the top 4 teams with the highest build Up Play Speed?
  - **Hint**: speed in which attacks are put together refers to buildUpPlaySpeed;highest build up play speed refers to MAX(buildUpPlaySpeed)
  - **Generated**: `WITH latest_team_attributes AS
  (SELECT ta.team_api_id,
          ta.buildupplayspeed,
          ROW_NUMBER() OVER (PARTITION BY ta.team_api_id
                             ORDER BY ta.date DESC) AS rn
   FROM team_attributes ta)
SELECT t.team_long_name AS team_name,
       lta.buildupplayspeed AS `
  - **Reference**: `SELECT t1.buildUpPlaySpeed FROM Team_Attributes AS t1 INNER JOIN Team AS t2 ON t1.team_api_id = t2.team_api_id ORDER BY t1.buildUpPlaySpeed ASC NULLS FIRST LIMIT 4`
- q1031 (european_football_2/challenging) F1=0.00 — no SQL generated
  - **Q**: At present, calculate for the player's age who have a sprint speed of no less than 97 between 2013 to 2015.
  - **Hint**: players age at present = SUBTRACT((DATETIME(), birthday)); sprint speed of no less than 97 refers to sprint_speed > = 97; between 2013 to 2015 refers to YEAR(date) > = '2013' AND YEAR(date) < = '2015'
  - **Reference**: `SELECT DISTINCT EXTRACT(YEAR FROM AGE(NOW(), t2.birthday::timestamp)) + (CASE WHEN EXTRACT(MONTH FROM AGE(NOW(), t2.birthday::timestamp)) > 0 OR EXTRACT(DAY FROM AGE(NOW(), t2.birthday::timestamp)) > 0 THEN 1 ELSE 0 END) AS age FROM Player_Attributes AS t1 INNER JOIN Player AS t2 ON t1.player_api_id`
- q1036 (european_football_2/challenging) F1=0.00 — no SQL generated
  - **Q**: List the long name of teams with above-average build-up play passing in 2012.
  - **Hint**: long name of teams refers to team_long_name; build-up play passing refers to buildUpPlayPassing; above-average build-up play passing = buildUpPlayPassing > DIVIDE(SUM(buildUpPlayPassing), COUNT(team_l
  - **Reference**: `SELECT DISTINCT t4.team_long_name FROM Team_Attributes AS t3 INNER JOIN Team AS t4 ON t3.team_api_id = t4.team_api_id WHERE SUBSTR(t3."date", 1, 4) = '2012' AND t3.buildUpPlayPassing > (SELECT CAST(SUM(t2.buildUpPlayPassing) AS REAL) / NULLIF(COUNT(t1.id), 0) FROM Team AS t1 INNER JOIN Team_Attribut`
- q1037 (european_football_2/challenging) F1=0.00 — no SQL generated
  - **Q**: Calculate the percentage of players who prefer left foot, who were born between 1987 and 1992.
  - **Hint**: players who prefer left foot refers to preferred_foot = 'left'; percentage of players who prefer left foot = DIVIDE(MULTIPLY((SUM(preferred_foot = 'left'), 100)), COUNT(player_fifa_api_id)); born betw
  - **Reference**: `SELECT CAST(COUNT(CASE WHEN t2.preferred_foot = 'left' THEN t1.id ELSE NULL END) AS REAL) * 100 / NULLIF(COUNT(t1.id), 0) AS percent FROM Player AS t1 INNER JOIN Player_Attributes AS t2 ON t1.player_api_id = t2.player_api_id WHERE SUBSTR(t1.birthday, 1, 4) BETWEEN '1987' AND '1992'`
- q1039 (european_football_2/simple) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Find the average number of long-shot done by Ahmed Samir Farag.
  - **Hint**: average number of long shot = DIVIDE(SUM(long_shots), COUNT(player_fifa_api_id));
  - **Generated**: `SELECT AVG(pa.long_shots) AS avg_long_shots
FROM player_attributes pa
JOIN player p ON pa.player_api_id = p.player_api_id
WHERE p.player_name ILIKE 'Ahmed Samir Farag';`
  - **Reference**: `SELECT CAST(SUM(t2.long_shots) AS REAL) / NULLIF(COUNT(t2."date"), 0) FROM Player AS t1 INNER JOIN Player_Attributes AS t2 ON t1.player_api_id = t2.player_api_id WHERE t1.player_name = 'Ahmed Samir Farag'`
- q1040 (european_football_2/moderate) F1=0.20 — EX=0, F1=0.20 | actual=10 / expected=10 rows
  - **Q**: List the top 10 players' names whose heights are above 180 in descending order of average heading accuracy.
  - **Hint**: heights are above 180 refers to Player.height > 180; average heading accuracy = DIVIDE(SUM(heading_accuracy), COUNT(player_fifa_api_id));
  - **Generated**: `SELECT p.player_name AS player_name,
       AVG(pa.heading_accuracy) AS avg_heading_accuracy
FROM player p
JOIN player_attributes pa ON p.player_api_id = pa.player_api_id
WHERE p.height > 180
GROUP BY p.player_name
ORDER BY avg_heading_accuracy DESC
LIMIT 10;`
  - **Reference**: `SELECT t1.player_name FROM Player AS t1 INNER JOIN Player_Attributes AS t2 ON t1.player_api_id = t2.player_api_id WHERE t1.height > 180 GROUP BY t1.id ORDER BY CAST(SUM(t2.heading_accuracy) AS REAL) / NULLIF(COUNT(t2."player_fifa_api_id"), 0) DESC NULLS LAST LIMIT 10`
- q1048 (european_football_2/simple) F1=0.00 — no SQL generated
  - **Q**: What is the overall rating of the football player Gabriel Tamas in year 2011?
  - **Hint**: in year 2011 refers to strftime('%Y', date) = '2011';
  - **Reference**: `SELECT t2.overall_rating FROM Player AS t1 INNER JOIN Player_Attributes AS t2 ON t1.player_api_id = t2.player_api_id WHERE t1.player_name = 'Gabriel Tamas' AND TO_CHAR(CAST(t2.date AS TIMESTAMP), 'YYYY') = '2011'`
- q1057 (european_football_2/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Calculate the average home team goal in the 2010/2011 season in the country of Poland.
  - **Hint**: average home team goal = AVG(home_team_goal)= SUM(home_team_goal) / COUNT(DISTINCT Match.id) WHERE name = 'Poland' and season = '2010/2011';
  - **Generated**: `SELECT AVG(m.home_team_goal) AS avg_home_team_goal
FROM MATCH m
JOIN country c ON m.country_id = c.id
WHERE m.season ILIKE '2010/2011'
  AND c.name ILIKE 'Poland';`
  - **Reference**: `SELECT CAST(SUM(t2.home_team_goal) AS REAL) / NULLIF(COUNT(t2.id), 0) FROM Country AS t1 INNER JOIN Match AS t2 ON t1.id = t2.country_id WHERE t1.name = 'Poland' AND t2.season = '2010/2011'`
- q1058 (european_football_2/challenging) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Who has the highest average finishing rate between the highest and shortest football player?
  - **Hint**: finishing rate refers to finishing; highest average finishing rate = MAX(AVG(finishing)); highest football player refers to MAX(height); shortest football player refers to MIN(height);
  - **Generated**: `WITH player_heights AS
  (SELECT player_api_id,
          player_name,
          height,
          RANK() OVER (
                       ORDER BY height ASC) AS shortest_rank,
          RANK() OVER (
                       ORDER BY height DESC) AS tallest_rank
   FROM player),
     filtered_players A`
  - **Reference**: `SELECT A FROM (SELECT AVG(finishing) AS result, 'Max' AS A FROM Player AS T1 INNER JOIN Player_Attributes AS T2 ON T1.player_api_id = T2.player_api_id WHERE T1.height = (SELECT MAX(height) FROM Player) UNION SELECT AVG(finishing) AS result, 'Min' AS A FROM Player AS T1 INNER JOIN Player_Attributes A`
- q1068 (european_football_2/moderate) F1=0.00 — no SQL generated
  - **Q**: From 2010 to 2015, what was the average overall rating of players who are higher than 170?
  - **Hint**: from 2010 to 2015 refers to strftime('%Y', date) >= '2010' AND <= '2015'; average overall rating = SUM(t2.overall_rating)/ COUNT(t2.id); higher than 170 refers to Player.height > 170;
  - **Reference**: `SELECT CAST(SUM(t2.overall_rating) AS REAL) / NULLIF(COUNT(t2.id), 0) FROM Player AS t1 INNER JOIN Player_Attributes AS t2 ON t1.player_api_id = t2.player_api_id WHERE t1.height > 170 AND TO_CHAR(CAST(t2."date" AS TIMESTAMP), 'YYYY') >= '2010' AND TO_CHAR(CAST(t2."date" AS TIMESTAMP), 'YYYY') <= '20`
- q1076 (european_football_2/challenging) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What is the difference of the average ball control score between Abdou Diallo and Aaron Appindangoye
?
  - **Hint**: difference of the average ball control = SUBTRACT(AVG(ball_control WHERE player_name = 'Abdou Diallo'), AVG(ball_control WHERE player_name = 'Aaron Appindangoye')); AVG(ball_control WHERE player_name 
  - **Generated**: `WITH player_avg_scores AS
  (SELECT p.player_name AS player_name,
          AVG(pa.ball_control) AS avg_ball_control
   FROM player AS p
   JOIN player_attributes AS pa ON p.player_api_id = pa.player_api_id
   WHERE p.player_name ILIKE 'Abdou Diallo'
     OR p.player_name ILIKE 'Aaron Appindangoye'
`
  - **Reference**: `SELECT CAST(SUM(CASE WHEN t1.player_name = 'Abdou Diallo' THEN t2.ball_control ELSE 0 END) AS REAL) / NULLIF(COUNT(CASE WHEN t1.player_name = 'Abdou Diallo' THEN t2.id ELSE NULL END), 0) - CAST(SUM(CASE WHEN t1.player_name = 'Aaron Appindangoye' THEN t2.ball_control ELSE 0 END) AS REAL) / NULLIF(COU`
- q1078 (european_football_2/simple) F1=0.67 — EX=0, F1=0.67 | actual=1 / expected=1 rows
  - **Q**: Which player is older, Aaron Lennon or Abdelaziz Barrada?
  - **Hint**: The larger the birthday value, the younger the person is, and vice versa;
  - **Generated**: `SELECT player_name AS player_name,
       birthday AS player_birthday
FROM player
WHERE player_name ILIKE 'Aaron Lennon'
  OR player_name ILIKE 'Abdelaziz Barrada'
ORDER BY CAST(birthday AS DATE) ASC
LIMIT 1;`
  - **Reference**: `SELECT player_name FROM Player WHERE player_name IN ('Aaron Lennon', 'Abdelaziz Barrada') ORDER BY birthday ASC NULLS FIRST LIMIT 1`
- q1079 (european_football_2/simple) F1=0.67 — EX=0, F1=0.67 | actual=1 / expected=1 rows
  - **Q**: Which player is the tallest?
  - **Hint**: tallest player refers to MAX(height);
  - **Generated**: `SELECT T1.player_name AS player_name,
       T1.height AS player_height
FROM player AS T1
ORDER BY T1.height DESC
LIMIT 1`
  - **Reference**: `SELECT player_name FROM Player ORDER BY height DESC NULLS LAST LIMIT 1`
- q1080 (european_football_2/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Among the players whose preferred foot was the left foot when attacking, how many of them would remain in his position when the team attacked?
  - **Hint**: preferred foot when attacking was the left refers to preferred_foot = 'left'; players who would remain in his position when the team attacked refers to attacking_work_rate = 'low';
  - **Generated**: `SELECT COUNT(DISTINCT pa.player_api_id) AS player_count
FROM player_attributes AS pa
WHERE pa.preferred_foot ILIKE 'left'
  AND pa.attacking_work_rate ILIKE 'low';`
  - **Reference**: `SELECT COUNT(player_api_id) FROM Player_Attributes WHERE preferred_foot = 'left' AND attacking_work_rate = 'low'`
- q1084 (european_football_2/challenging) F1=0.00 — no SQL generated
  - **Q**: Among the players born before the year 1986, how many of them would remain in his position and defense while the team attacked?
  - **Hint**: players born before the year 1986 refers to strftime('%Y', birthday)<'1986'; players who would remain in his position and defense while the team attacked refers to defensive_work_rate = 'high'; Should
  - **Reference**: `SELECT COUNT(DISTINCT t1.player_name) FROM Player AS t1 INNER JOIN Player_Attributes AS t2 ON t1.player_api_id = t2.player_api_id WHERE TO_CHAR(CAST(t1.birthday AS TIMESTAMP), 'YYYY') < '1986' AND t2.defensive_work_rate = 'high'`
- q1091 (european_football_2/moderate) F1=0.00 — no SQL generated
  - **Q**: How many matches were held in the Belgium Jupiler League in April, 2009?
  - **Hint**: Belgium Jupiler League refers to League.name = 'Belgium Jupiler League'; in April, 2009 refers to SUBSTR(`date`, 1, 7);
  - **Reference**: `SELECT COUNT(t2.id) FROM League AS t1 INNER JOIN Match AS t2 ON t1.id = t2.league_id WHERE t1.name = 'Belgium Jupiler League' AND SUBSTR(t2."date", 1, 7) = '2009-04'`
- q1092 (european_football_2/simple) F1=0.40 — EX=0, F1=0.40 | actual=1 / expected=4 rows
  - **Q**: Give the name of the league had the most matches in the 2008/2009 season?
  - **Hint**: league that had the most matches in the 2008/2009 season refers to MAX(league_name WHERE season = '2008/2009');
  - **Generated**: `SELECT l.name AS league_name
FROM MATCH m
JOIN league l ON m.league_id = l.id
WHERE m.season = '2008/2009'
GROUP BY l.name
ORDER BY COUNT(m.id) DESC
LIMIT 1;`
  - **Reference**: `SELECT t1.name FROM League AS t1 JOIN Match AS t2 ON t1.id = t2.league_id WHERE t2.season = '2008/2009' GROUP BY t1.name HAVING COUNT(t2.id) = (SELECT MAX(match_count) FROM (SELECT COUNT(t2.id) AS match_count FROM Match AS t2 WHERE t2.season = '2008/2009' GROUP BY t2.league_id) AS subquery)`
- q1094 (european_football_2/challenging) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: How much higher in percentage is Ariel Borysiuk's overall rating than that of Paulin Puel?
  - **Hint**: how much higher in percentage = MULTIPLY(DIVIDE(SUBTRACT(overall_rating WHERE player_name = 'Ariel Borysiuk', overall_rating WHERE player_name = 'Paulin Puel'), overall_rating WHERE player_name = 'Pau
  - **Generated**: `WITH PlayerRatings AS
  (SELECT p.player_name,
          AVG(pa.overall_rating) AS avg_overall_rating
   FROM player AS p
   JOIN player_attributes AS pa ON p.player_api_id = pa.player_api_id
   WHERE p.player_name ILIKE 'Ariel Borysiuk'
     OR p.player_name ILIKE 'Paulin Puel'
   GROUP BY p.player`
  - **Reference**: `SELECT (SUM(CASE WHEN t1.player_name = 'Ariel Borysiuk' THEN t2.overall_rating ELSE 0 END) * 1.0 - SUM(CASE WHEN t1.player_name = 'Paulin Puel' THEN t2.overall_rating ELSE 0 END)) * 100 / NULLIF(SUM(CASE WHEN t1.player_name = 'Paulin Puel' THEN t2.overall_rating ELSE 0 END), 0) FROM Player AS t1 INN`
- q1096 (european_football_2/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Calculate the average overall rating of Pietro Marino.
  - **Hint**: Pietro Marino refers to player_name = 'Pietro Marino'; average overall rating AVG(T1.overall_rating)
  - **Generated**: `SELECT AVG(pa.overall_rating) AS average_overall_rating
FROM player p
JOIN player_attributes pa ON p.player_api_id = pa.player_api_id
WHERE p.player_name ILIKE 'Pietro Marino';`
  - **Reference**: `SELECT CAST(SUM(t2.overall_rating) AS REAL) / NULLIF(COUNT(t2.id), 0) FROM Player AS t1 INNER JOIN Player_Attributes AS t2 ON t1.player_api_id = t2.player_api_id WHERE t1.player_name = 'Pietro Marino'`
- q1107 (european_football_2/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: When was the first time did Kevin Constant have his highest crossing score? Give the date.
  - **Hint**: Kevin Constant refers to player_name = 'Kevin Constant'; highest crossing score refers to MAX(crossing)
  - **Generated**: `SELECT pa.date AS first_highest_crossing_date
FROM player_attributes pa
JOIN player p ON pa.player_api_id = p.player_api_id
WHERE p.player_name ILIKE 'Kevin Constant'
  AND pa.crossing =
    (SELECT MAX(pa_sub.crossing)
     FROM player_attributes pa_sub
     JOIN player p_sub ON pa_sub.player_api_i`
  - **Reference**: `SELECT "date" FROM (SELECT t2.crossing, t2."date" FROM Player AS t1 INNER JOIN Player_Attributes AS t2 ON t1.player_fifa_api_id = t2.player_fifa_api_id WHERE t1.player_name = 'Kevin Constant' ORDER BY t2.crossing DESC) AS subquery ORDER BY "date" DESC LIMIT 1`
- q1114 (european_football_2/challenging) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What was the average overall rating for Marko Arnautovic from 2007/2/22 to 2016/4/21?
  - **Hint**: average overall rating refers to avg(overall_rating); Marko Arnautovic refers to player_name = 'Marko Arnautovic'; from 2007/2/22 to 2016/4/21 refers to the first 10 characters of date BETWEEN '2007-0
  - **Generated**: `SELECT AVG(pa.overall_rating) AS avg_overall_rating
FROM player_attributes pa
JOIN player p ON pa.player_api_id = p.player_api_id
WHERE p.player_name ILIKE 'Marko Arnautovic'
  AND pa.date BETWEEN '2007-02-22' AND '2016-04-21';`
  - **Reference**: `SELECT CAST(SUM(t2.overall_rating) AS REAL) / NULLIF(COUNT(t2.id), 0) FROM Player AS t1 INNER JOIN Player_Attributes AS t2 ON t1.player_fifa_api_id = t2.player_fifa_api_id WHERE t1.player_name = 'Marko Arnautovic' AND SUBSTR(t2."date", 1, 10) BETWEEN '2007-02-22' AND '2016-04-21'`
- q1115 (european_football_2/challenging) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What percentage is Landon Donovan's overall rating higher than Jordan Bowery on 2013/7/12?
  - **Hint**: Landon Donovan's refers to player_name = 'Landon Donovan'; Jordan Bowery refers to player_name = 'Jordan Bowery'; percentage refers to DIVIDE(SUBTRACT(player_name = 'Landon Donovan' overall_rating; pl
  - **Generated**: `WITH donovan_rating AS
  (SELECT pa.overall_rating
   FROM player_attributes pa
   JOIN player p ON pa.player_api_id = p.player_api_id
   WHERE p.player_name ILIKE 'Landon Donovan'
     AND pa.date = '2013-07-12 00:00:00'),
     bowery_rating AS
  (SELECT pa.overall_rating
   FROM player_attributes `
  - **Reference**: `SELECT (SUM(CASE WHEN t1.player_name = 'Landon Donovan' THEN t2.overall_rating ELSE 0 END) * 1.0 - SUM(CASE WHEN t1.player_name = 'Jordan Bowery' THEN t2.overall_rating ELSE 0 END)) * 100 / NULLIF(SUM(CASE WHEN t1.player_name = 'Landon Donovan' THEN t2.overall_rating ELSE 0 END), 0) AS LvsJ_percent `
- q1116 (european_football_2/simple) F1=0.67 — EX=0, F1=0.67 | actual=1 / expected=1 rows
  - **Q**: List down most tallest players' name.
  - **Hint**: tallest refers to rank based on the height in descending order; Most tallest players refers to rank = 1 
  - **Generated**: `SELECT p.player_name AS player_name,
       p.height AS player_height
FROM player AS p
WHERE p.height =
    (SELECT MAX(height)
     FROM player);`
  - **Reference**: `SELECT player_name FROM (SELECT player_name, height, DENSE_RANK() OVER (ORDER BY height DESC) AS rank FROM Player) AS subquery WHERE rank = 1`
- q1122 (european_football_2/simple) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: State the name of the most strongest player.
  - **Hint**: strongest players refers to player has MAX(overall_rating)
  - **Generated**: `SELECT p.player_name AS player_name
FROM player_attributes pa
JOIN player p ON pa.player_api_id = p.player_api_id
ORDER BY pa.overall_rating DESC
LIMIT 1;`
  - **Reference**: `SELECT DISTINCT t1.player_name FROM Player AS t1 INNER JOIN Player_Attributes AS t2 ON t1.player_api_id = t2.player_api_id WHERE t2.overall_rating = (SELECT MAX(overall_rating) FROM Player_Attributes)`
- q1133 (european_football_2/simple) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: How many football players born after the 1990s have the first name "Aaron"?
  - **Hint**: first name "Aaron" refers to player_name LIKE 'Aaron%'; born after the 1990s refers to birthday > '1990'
  - **Generated**: `SELECT COUNT(DISTINCT p.id) AS player_count
FROM player AS p
WHERE p.player_name ILIKE 'Aaron %'
  AND EXTRACT(YEAR
              FROM p.birthday::date) > 1999;`
  - **Reference**: `SELECT COUNT(id) FROM Player WHERE birthday > '1990' AND player_name LIKE 'Aaron%'`
- q1134 (european_football_2/simple) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What is the difference between players 6 and 23's jumping scores?
  - **Hint**: difference between players 6 and 23's jumping scores refers to SUBTRACT(jumping AND id = 6,jumping AND id = 23)
  - **Generated**: `SELECT ABS(
             (SELECT pa.jumping
              FROM player_attributes pa
              WHERE pa.player_api_id = 6
              ORDER BY pa.date::date DESC
              LIMIT 1) -
             (SELECT pa.jumping
              FROM player_attributes pa
              WHERE pa.player_api_id`
  - **Reference**: `SELECT SUM(CASE WHEN t1.id = 6 THEN t1.jumping ELSE 0 END) - SUM(CASE WHEN t1.id = 23 THEN t1.jumping ELSE 0 END) FROM Player_Attributes AS t1`
- q1135 (european_football_2/moderate) F1=0.00 — EX=0, F1=0.00 | actual=4 / expected=4 rows
  - **Q**: Please provide top four football players' IDs who are among the lowest potential players and prefer to use the right foot when attacking.
  - **Hint**: lowest potential players refers to MIN(potential); prefer to use the right foot when attacking refers to preferred_foot = 'right'
  - **Generated**: `SELECT T1.player_api_id AS player_id
FROM player_attributes AS T1
WHERE T1.preferred_foot ILIKE 'right'
ORDER BY T1.potential ASC
LIMIT 4`
  - **Reference**: `SELECT id FROM Player_Attributes WHERE preferred_foot = 'right' ORDER BY potential ASC NULLS LAST LIMIT 4`
- q1136 (european_football_2/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: How many players had the highest potential score for crossing that preferred to use their left foots while attacking?
  - **Hint**: highest potential score for crossing refers to MAX(crossing); preferred to use their left foots while attacking refers to preferred_foot = 'left'
  - **Generated**: `SELECT COUNT(DISTINCT pa.player_api_id) AS player_count
FROM player_attributes pa
WHERE pa.potential =
    (SELECT MAX(potential)
     FROM player_attributes)
  AND pa.preferred_foot ILIKE 'left'
  AND pa.attacking_work_rate IN ('high',
                                 'medium');`
  - **Reference**: `SELECT COUNT(t1.id) FROM Player_Attributes AS t1 WHERE t1.preferred_foot = 'left' AND t1.crossing = (SELECT MAX(crossing) FROM Player_Attributes)`
- q1139 (european_football_2/challenging) F1=0.00 — EX=0, F1=0.00 | actual=0 / expected=1 rows
  - **Q**: What was the final score for the match on September 24, 2008, in the Belgian Jupiler League between the home team and the away team?
  - **Hint**: September 24, 2008 refers to date like '2008-09-24%'; in the Belgian Jupiler League refers to League.name = 'Belgium Jupiler League'; final score for home team refers to home_team_goal; final score fo
  - **Generated**: `SELECT ht.team_long_name AS home_team_name,
       at.team_long_name AS away_team_name,
       m.home_team_goal AS home_team_score,
       m.away_team_goal AS away_team_score
FROM MATCH AS m
JOIN league AS l ON m.league_id = l.id
JOIN team AS ht ON m.home_team_api_id = ht.team_api_id
JOIN team AS AT`
  - **Reference**: `SELECT t2.home_team_goal, t2.away_team_goal FROM League AS t1 INNER JOIN Match AS t2 ON t1.id = t2.league_id WHERE t1.name = 'Belgium Jupiler League' AND t2."date" LIKE '2008-09-24%'`
- q1144 (european_football_2/simple) F1=0.67 — EX=0, F1=0.67 | actual=1 / expected=1 rows
  - **Q**: Please state the finishing rate and curve score of the player who has the heaviest weight.
  - **Hint**: finishing rate refer to finishing; curve score refer to curve; heaviest weight refers to MAX(weight)
  - **Generated**: `SELECT p.player_name AS player_name,
       pa.finishing AS finishing_score,
       pa.curve AS curve_score
FROM player AS p
JOIN player_attributes AS pa ON p.player_api_id = pa.player_api_id
WHERE p.weight =
    (SELECT MAX(weight)
     FROM player)
ORDER BY pa.date DESC
LIMIT 1;`
  - **Reference**: `SELECT id, finishing, curve FROM Player_Attributes WHERE player_api_id = (SELECT player_api_id FROM Player ORDER BY weight DESC NULLS LAST LIMIT 1) LIMIT 1`
- q1145 (european_football_2/simple) F1=0.67 — EX=0, F1=0.67 | actual=4 / expected=4 rows
  - **Q**: Which top 4 leagues had the most games in the 2015-2016 season?
  - **Hint**: in the 2015-2016 season refers to season = '2015/2016'; league with most games refers to League.name where MAX(COUNT(id))
  - **Generated**: `SELECT l.name AS league_name,
       COUNT(m.id) AS game_count
FROM MATCH m
JOIN league l ON m.league_id = l.id
WHERE m.season = '2015/2016'
GROUP BY l.name
ORDER BY game_count DESC
LIMIT 4;`
  - **Reference**: `SELECT t1.name FROM League AS t1 INNER JOIN Match AS t2 ON t1.id = t2.league_id WHERE t2.season = '2015/2016' GROUP BY t1.name ORDER BY COUNT(t2.id) DESC NULLS LAST LIMIT 4`
- q1146 (european_football_2/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Please provide the full name of the away team that scored the most goals.
  - **Hint**: full name refers to team_long_name; away team refers to away_team_api_id; scored the most goals refers to MAX(away_team_goal)
  - **Generated**: `SELECT t.team_long_name AS away_team_full_name
FROM MATCH m
JOIN team t ON m.away_team_api_id = t.team_api_id
GROUP BY t.team_long_name
ORDER BY SUM(m.away_team_goal) DESC
LIMIT 1;`
  - **Reference**: `SELECT t2.team_long_name FROM Match AS t1 INNER JOIN Team AS t2 ON t1.away_team_api_id = t2.team_api_id ORDER BY t1.away_team_goal DESC NULLS LAST LIMIT 1`
- q1147 (european_football_2/simple) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Please name one player whose overall strength is the greatest.
  - **Hint**: overall strength is the greatest refers to MAX(overall_rating)
  - **Generated**: `SELECT p.player_name AS player_name
FROM player_attributes pa
JOIN player p ON pa.player_api_id = p.player_api_id
ORDER BY pa.strength DESC
LIMIT 1;`
  - **Reference**: `SELECT DISTINCT t1.player_name FROM Player AS t1 INNER JOIN Player_Attributes AS t2 ON t1.player_api_id = t2.player_api_id WHERE t2.overall_rating = (SELECT MAX(overall_rating) FROM Player_Attributes)`
- q1148 (european_football_2/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What is the percentage of players that are under 180 cm who have an overall strength of more than 70?
  - **Hint**: percentage refers to DIVIDE(COUNT(height < 180 AND overall_rating > 70),COUNT(id)) * 100
  - **Generated**: `SELECT ROUND(CAST(COUNT(p_filtered.player_api_id) AS DECIMAL) * 100.0 / COUNT(p_total.player_api_id), 2) AS percentage_players_meeting_criteria
FROM
  (SELECT DISTINCT player_api_id
   FROM player) AS p_total
LEFT JOIN
  (SELECT DISTINCT p.player_api_id
   FROM player AS p
   JOIN player_attributes `
  - **Reference**: `SELECT CAST(COUNT(CASE WHEN t2.overall_rating > 70 AND t1.height < 180 THEN t1.id ELSE NULL END) AS REAL) * 100 / NULLIF(COUNT(t1.id), 0) AS percent FROM Player AS t1 INNER JOIN Player_Attributes AS t2 ON t1.player_api_id = t2.player_api_id`
- q847 (formula_1/simple) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What is the surname of the driver with the best lap time in race number 19 in the second qualifying period?
  - **Hint**: race number refers to raceId; second qualifying period refers to q2; best lap time refers to MIN(q2);
  - **Generated**: `SELECT d.surname AS driver_surname
FROM drivers d
JOIN qualifying q ON d.driverid = q.driverid
JOIN races r ON q.raceid = r.raceid
WHERE r.round = 19
  AND q.q2 IS NOT NULL
  AND q.q2 != ''
ORDER BY q.q2 ASC
LIMIT 1;`
  - **Reference**: `SELECT T2.surname FROM qualifying AS T1 INNER JOIN drivers AS T2 ON T2.driverId = T1.driverId WHERE T1.raceId = 19 ORDER BY T1.q2 ASC NULLS FIRST LIMIT 1`
- q861 (formula_1/simple) F1=0.00 — EX=0, F1=0.00 | actual=0 / expected=2 rows
  - **Q**: What is his number of the driver who finished 0:01:54 in the Q3 of qualifying race No.903?
  - **Hint**: race number refers to raceId; finished 0:0M:SS in the Q3 refers to q3 LIKE 'M:SS%'
  - **Generated**: `SELECT q.number AS driver_number
FROM qualifying q
WHERE q.raceid = 903
  AND q.q3 = '0:01:54';`
  - **Reference**: `SELECT T2.number FROM qualifying AS T1 INNER JOIN drivers AS T2 ON T2.driverId = T1.driverId WHERE T1.raceId = 903 AND T1.q3 LIKE '1:54%'`
- q865 (formula_1/moderate) F1=0.80 — EX=0, F1=0.80 | actual=1 / expected=1 rows
  - **Q**: For all the drivers who finished the game in race No. 592, who is the oldest?
  - **Hint**: drivers who finished the race refers to time is not empty (i.e. time IS NOT NULL); race number refers to raceId; date of birth refers to drivers.dob; The larger the birthday value, the younger the per
  - **Generated**: `SELECT d.forename AS driver_forename,
       d.surname AS driver_surname,
       d.dob AS driver_date_of_birth
FROM results r
JOIN drivers d ON r.driverid = d.driverid
JOIN status s ON r.statusid = s.statusid
WHERE r.raceid = 592
  AND s.status ILIKE 'Finished'
ORDER BY d.dob ASC
LIMIT 1;`
  - **Reference**: `SELECT T1.forename, T1.surname FROM drivers AS T1 INNER JOIN results AS T2 ON T2.driverId = T1.driverId WHERE T2.raceId = 592 AND NOT T2.time IS NULL AND NOT T1.dob IS NULL ORDER BY T1.dob ASC NULLS FIRST LIMIT 1`
- q866 (formula_1/moderate) F1=0.00 — EX=0, F1=0.00 | actual=0 / expected=9 rows
  - **Q**: Who was the player that got the lap time of 0:01:27 in the race No. 161? Show his introduction website.
  - **Hint**: player and driver are synonyms; the lap time of 0:0M:SS refers to lapTime.time LIKE 'M:SS%';race number refers to raceId; introduction website of the drivers refers to url;
  - **Generated**: `SELECT d.forename AS driver_forename,
       d.surname AS driver_surname,
       d.url AS driver_introduction_website
FROM laptimes lt
JOIN drivers d ON lt.driverid = d.driverid
WHERE lt.raceid = 161
  AND lt.time = '0:01:27';`
  - **Reference**: `SELECT DISTINCT T2.forename, T2.surname, T2.url FROM lapTimes AS T1 INNER JOIN drivers AS T2 ON T2.driverId = T1.driverId WHERE T1.raceId = 161 AND T1.time LIKE '1:27%'`
- q868 (formula_1/simple) F1=0.80 — EX=0, F1=0.80 | actual=19 / expected=1 rows
  - **Q**: Where is Malaysian Grand Prix held? Give the location coordinates.
  - **Hint**: location coordinates refers to (lat, lng); Malaysian Grand Prix refers to races.name = 'Malaysian Grand Prix'
  - **Generated**: `SELECT c.location AS circuit_location,
       c.lat AS latitude,
       c.lng AS longitude
FROM races r
JOIN circuits c ON r.circuitid = c.circuitid
WHERE r.name ILIKE '%Malaysian Grand Prix%';`
  - **Reference**: `SELECT DISTINCT T1.lat, T1.lng FROM circuits AS T1 INNER JOIN races AS T2 ON T2.circuitID = T1.circuitId WHERE T2.name = 'Malaysian Grand Prix'`
- q872 (formula_1/simple) F1=0.00 — EX=0, F1=0.00 | actual=0 / expected=1 rows
  - **Q**: In the race No. 45, for the driver who had the Q3 time as 0:01:33, what is his abbreviated code?
  - **Hint**: race number refers to raceId; had the Q3 time as 0:0M:SS refers to q3 LIKE 'M:SS%'
  - **Generated**: `SELECT d.code AS driver_code
FROM drivers d
JOIN qualifying q ON d.driverid = q.driverid
JOIN races r ON q.raceid = r.raceid
WHERE r.raceid = 45
  AND q.q3 = '0:01:33';`
  - **Reference**: `SELECT T2.code FROM qualifying AS T1 INNER JOIN drivers AS T2 ON T2.driverId = T1.driverId WHERE T1.raceId = 45 AND T1.q3 LIKE '1:33%'`
- q877 (formula_1/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: For all the drivers who finished the game in race No. 872, who is the youngest?
  - **Hint**: race number refers to raceId; drivers who finished the race refers to time has value; the youngest is a driver where MAX(dob);
  - **Generated**: `SELECT d.forename AS driver_forename,
       d.surname AS driver_surname,
       d.dob AS driver_dob
FROM results r
JOIN drivers d ON r.driverid = d.driverid
WHERE r.raceid = 872
  AND r.position IS NOT NULL
  AND r.position > 0
ORDER BY d.dob DESC
LIMIT 1;`
  - **Reference**: `SELECT T1.forename, T1.surname FROM drivers AS T1 INNER JOIN results AS T2 ON T2.driverId = T1.driverId WHERE T2.raceId = 872 AND NOT T2.time IS NULL ORDER BY T1.dob DESC NULLS LAST LIMIT 1`
- q880 (formula_1/challenging) F1=0.00 — no SQL generated
  - **Q**: Paul di Resta was in the No. 853 race, what percent faster did he finish in the 853rd race than the next race for the fastest lap speed?
  - **Hint**: Paul di Resta refers to the full name of the driver; Full name of the driver refers to drivers.forename ='Paul' and drivers.surname = 'di Resta'; race number refers to raceId; percentage = DIVIDE(SUBT
  - **Reference**: `SELECT (SUM(CASE WHEN T2.raceId = 853 THEN T2.fastestLapSpeed::numeric ELSE 0 END) - SUM(CASE WHEN T2.raceId = 854 THEN T2.fastestLapSpeed::numeric ELSE 0 END)) * 100 / NULLIF(SUM(CASE WHEN T2.raceId = 853 THEN T2.fastestLapSpeed::numeric ELSE 0 END), 0) FROM drivers AS T1 INNER JOIN results AS T2 O`
- q881 (formula_1/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: For the drivers who took part in the race in 1983/7/16, what's their race completion rate?
  - **Hint**: DIVIDE(COUNT(driverid when time has value ), (COUNT(driverid )) as percentage; in 1983/7/16 refers to when date = '1983-07-16'
  - **Generated**: `SELECT (COUNT(CASE
                  WHEN res.time IS NOT NULL THEN res.driverid
              END) * 100.0) / COUNT(res.driverid) AS race_completion_rate_pct
FROM results res
JOIN races r ON res.raceid = r.raceid
WHERE r.date = '1983-07-16';`
  - **Reference**: `SELECT CAST(COUNT(CASE WHEN NOT T2.time IS NULL THEN T2.driverId END) AS REAL) * 100 / NULLIF(COUNT(T2.driverId), 0) FROM races AS T1 INNER JOIN results AS T2 ON T2.raceId = T1.raceId WHERE T1.date = '1983-07-16'`
- q892 (formula_1/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: State the driver with the most points scored. Find his full name with that points.
  - **Hint**: the most points scored refers to max(points); Full name of the driver refers to drivers.forename and drivers.surname;
  - **Generated**: `SELECT d.forename || ' ' || d.surname AS driver_full_name,
       SUM(ds.points) AS total_points_scored
FROM driverstandings ds
JOIN drivers d ON ds.driverid = d.driverid
GROUP BY d.driverid,
         d.forename,
         d.surname
ORDER BY total_points_scored DESC
LIMIT 1;`
  - **Reference**: `SELECT T3.forename, T3.surname, T2.points FROM races AS T1 INNER JOIN driverStandings AS T2 ON T2.raceId = T1.raceId INNER JOIN drivers AS T3 ON T3.driverId = T2.driverId ORDER BY T2.points DESC NULLS LAST LIMIT 1`
- q894 (formula_1/moderate) F1=1.00 — EX=0, F1=1.00 | actual=1 / expected=1 rows
  - **Q**: What is the best lap time recorded? List the driver and race with such recorded lap time.
  - **Hint**: the best lap time refers to min(milliseconds); List the driver refers to drivers.forename and drivers.surname; List the race refers to races.name
  - **Generated**: `SELECT d.forename AS driver_forename,
       d.surname AS driver_surname,
       r.name AS race_name,
       lt.milliseconds AS best_lap_milliseconds
FROM laptimes lt
JOIN drivers d ON lt.driverid = d.driverid
JOIN races r ON lt.raceid = r.raceid
WHERE lt.milliseconds =
    (SELECT MIN(milliseconds)`
  - **Reference**: `SELECT T2.milliseconds, T1.forename, T1.surname, T3.name FROM drivers AS T1 INNER JOIN lapTimes AS T2 ON T1.driverId = T2.driverId INNER JOIN races AS T3 ON T2.raceId = T3.raceId ORDER BY T2.milliseconds ASC NULLS FIRST LIMIT 1`
- q896 (formula_1/challenging) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Calculate the percentage whereby Hamilton was not at the 1st track of the the f1 circuit since 2010.
  - **Hint**: percentage = DIVIDE(COUNT(raceId) where surname = 'Hamilton' and position>1), (COUNT(raceId) where surname = 'Hamilton'); since 2010 refers to year >= 2010
  - **Generated**: `SELECT ROUND(CAST(SUM(CASE
                          WHEN res.position > 1 THEN 1
                          ELSE 0
                      END) AS NUMERIC) * 100.0 / COUNT(res.raceid), 2) AS hamilton_not_first_place_pct
FROM results res
JOIN drivers d ON res.driverid = d.driverid
JOIN races r ON res.r`
  - **Reference**: `SELECT CAST(COUNT(CASE WHEN T2.position <> 1 THEN T2.position END) AS REAL) * 100 / NULLIF(COUNT(T2.driverStandingsId), 0) FROM races AS T1 INNER JOIN driverStandings AS T2 ON T2.raceId = T1.raceId INNER JOIN drivers AS T3 ON T3.driverId = T2.driverId WHERE T3.surname = 'Hamilton' AND T1.year >= 201`
- q897 (formula_1/moderate) F1=0.89 — EX=0, F1=0.89 | actual=1 / expected=1 rows
  - **Q**: Name the driver with the most winning. Mention his nationality and what is his maximum point scores.
  - **Hint**: Full name of the driver refers to drivers.forename and drivers.surname; the most winning refers to MAX(COUNT(wins)); average point scores refers to MAX(points);
  - **Generated**: `SELECT d.forename AS driver_forename,
       d.surname AS driver_surname,
       d.nationality AS driver_nationality,
       SUM(ds.wins) AS total_wins,
       MAX(ds.points) AS max_points_score
FROM driverstandings ds
JOIN drivers d ON ds.driverid = d.driverid
GROUP BY d.driverid,
         d.forena`
  - **Reference**: `SELECT T1.forename, T1.surname, T1.nationality, MAX(T2.points) FROM drivers AS T1 INNER JOIN driverStandings AS T2 ON T2.driverId = T1.driverId WHERE T2.wins >= 1 GROUP BY T1.forename, T1.surname, T1.nationality ORDER BY COUNT(T2.wins) DESC NULLS LAST LIMIT 1`
- q898 (formula_1/simple) F1=0.67 — EX=0, F1=0.67 | actual=1 / expected=1 rows
  - **Q**: How old is the youngest Japanese driver? What is his name?
  - **Hint**: date of birth refers to drivers.dob; The larger the birthday value, the younger the person is, and vice versa; Japanese refers to nationality = 'Japanese'; age = YEAR(CURRENT_TIMESTAMP) - YEAR(dob);
  - **Generated**: `SELECT d.forename AS driver_forename,
       d.surname AS driver_surname,
       EXTRACT(YEAR
               FROM AGE(CURRENT_DATE, d.dob)) AS driver_age_years
FROM drivers d
WHERE d.nationality ILIKE 'Japanese'
ORDER BY d.dob DESC
LIMIT 1;`
  - **Reference**: `SELECT EXTRACT(YEAR FROM CURRENT_TIMESTAMP) - EXTRACT(YEAR FROM dob) AS age, forename, surname FROM drivers WHERE nationality = 'Japanese' ORDER BY dob DESC LIMIT 1`
- q902 (formula_1/simple) F1=0.00 — EX=0, F1=0.00 | actual=0 / expected=15 rows
  - **Q**: Which race was Alex Yoong in when he was in track number less than 20?
  - **Hint**: Alex Yoong refers to the full name of the driver; Full name of the driver refers to drivers.forename and drivers.surname;track number less than 10 refers to position < 20
  - **Generated**: `SELECT r.name AS race_name
FROM drivers d
JOIN results res ON d.driverid = res.driverid
JOIN races r ON res.raceid = r.raceid
WHERE d.forename ILIKE 'Alex'
  AND d.surname ILIKE 'Yoong'
  AND res.number < 20;`
  - **Reference**: `SELECT T1.name FROM races AS T1 INNER JOIN driverStandings AS T2 ON T2.raceId = T1.raceId INNER JOIN drivers AS T3 ON T3.driverId = T2.driverId WHERE T3.forename = 'Alex' AND T3.surname = 'Yoong' AND T2.position < 20`
- q906 (formula_1/moderate) F1=0.50 — EX=0, F1=0.50 | actual=1 / expected=1 rows
  - **Q**: Which was Lewis Hamilton first race? What was his points recorded for his first race event?
  - **Hint**: first race refers to min(Year); Lewis Hamiltonrefers to the full name of the driver; Full name of the driver refers to drivers.forename and drivers.surname;
  - **Generated**: `SELECT r.name AS race_name,
       res.points AS race_points
FROM drivers d
JOIN results res ON d.driverid = res.driverid
JOIN races r ON res.raceid = r.raceid
WHERE d.forename ILIKE 'Lewis'
  AND d.surname ILIKE 'Hamilton'
ORDER BY r.date ASC
LIMIT 1;`
  - **Reference**: `SELECT T1.name, T2.points FROM races AS T1 INNER JOIN driverStandings AS T2 ON T2.raceId = T1.raceId INNER JOIN drivers AS T3 ON T3.driverId = T2.driverId WHERE T3.forename = 'Lewis' AND T3.surname = 'Hamilton' ORDER BY T1.year ASC NULLS FIRST LIMIT 1`
- q909 (formula_1/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Among all European Grand Prix races, what is the percentage of the races were hosted in Germany?
  - **Hint**: European Grand Prix races refers to races.name = 'European Grand Prix';percentage = divide(COUNT(races where country = Germany and name = 'Europearn Grand Prix'),COUNT(races where name = 'Europearn Gr
  - **Generated**: `SELECT CAST(SUM(CASE
                    WHEN c.country ILIKE 'Germany' THEN 1
                    ELSE 0
                END) AS NUMERIC) * 100.0 / COUNT(r.raceid) AS germany_hosted_percentage
FROM races r
JOIN circuits c ON r.circuitid = c.circuitid
WHERE r.name ILIKE '%European Grand Prix%';`
  - **Reference**: `SELECT CAST(COUNT(CASE WHEN T1.country = 'Germany' THEN T2.circuitID END) AS REAL) * 100 / NULLIF(COUNT(T2.circuitId), 0) FROM circuits AS T1 INNER JOIN races AS T2 ON T2.circuitID = T1.circuitId WHERE T2.name = 'European Grand Prix'`
- q928 (formula_1/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Which driver ranked the first in the Canadian Grand Prix in 2007? Please give his reference name.
  - **Hint**: reference name refers to driverRef; Canadian Grand Prix refers to races.name = 'Canadian Grand Prix';
  - **Generated**: `SELECT d.driverref AS driver_reference_name
FROM drivers d
JOIN results r ON d.driverid = r.driverid
JOIN races ra ON r.raceid = ra.raceid
WHERE ra.name ILIKE 'Canadian Grand Prix'
  AND ra.year = 2007
  AND r.position = 1;`
  - **Reference**: `SELECT T3.forename, T3.surname, T3.driverRef FROM races AS T1 INNER JOIN results AS T2 ON T2.raceId = T1.raceId INNER JOIN drivers AS T3 ON T3.driverId = T2.driverId WHERE T1.name = 'Canadian Grand Prix' AND T2.rank = 1 AND T1.year = 2007`
- q930 (formula_1/simple) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=37 rows
  - **Q**: In which Formula_1 race did Lewis Hamilton rank the highest?
  - **Hint**: rank the highest refers to min(rank); Lewis Hamilton refers to the full name of the driver; Full name of the driver refers to drivers.forename and drivers.surname;
  - **Generated**: `SELECT r.name AS race_name,
       res.positionorder AS driver_position
FROM drivers AS d
JOIN results AS res ON d.driverid = res.driverid
JOIN races AS r ON res.raceid = r.raceid
WHERE d.forename ILIKE 'Lewis'
  AND d.surname ILIKE 'Hamilton'
ORDER BY res.positionorder ASC
LIMIT 1;`
  - **Reference**: `SELECT name FROM races WHERE raceId IN (SELECT raceId FROM results WHERE rank = 1 AND driverId = (SELECT driverId FROM drivers WHERE forename = 'Lewis' AND surname = 'Hamilton'))`
- q931 (formula_1/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What was the fastest lap speed among all drivers in the 2009 Spanish Grand Prix?
  - **Hint**: the fastest lap speed among all refers to max(fastestLapSpeed); Spanish Grand Prix refers to races.name = 'Spanish Grand Prix';
  - **Generated**: `SELECT MAX(CAST(r.fastestlapspeed AS REAL)) AS fastest_lap_speed
FROM results r
JOIN races ra ON r.raceid = ra.raceid
WHERE ra.year = 2009
  AND ra.name ILIKE '%Spanish Grand Prix%';`
  - **Reference**: `SELECT T2.fastestLapSpeed FROM races AS T1 INNER JOIN results AS T2 ON T2.raceId = T1.raceId WHERE T1.name = 'Spanish Grand Prix' AND T1.year = 2009 AND NOT T2.fastestLapSpeed IS NULL ORDER BY T2.fastestLapSpeed DESC NULLS LAST LIMIT 1`
- q937 (formula_1/simple) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What's the finish time for the driver who ranked second in 2008's Chinese Grand Prix?
  - **Hint**: finish time refers to time; Chinese Grand Prix refers to races.name = 'Chinese Grand Prix';
  - **Generated**: `SELECT r.time AS finish_time
FROM results r
JOIN races ra ON r.raceid = ra.raceid
WHERE ra.year = 2008
  AND ra.name ILIKE '%Chinese Grand Prix%'
  AND r.positionorder = 2;`
  - **Reference**: `SELECT T1.time FROM results AS T1 INNER JOIN races AS T2 ON T1.raceId = T2.raceId WHERE T1.rank = 2 AND T2.name = 'Chinese Grand Prix' AND T2.year = 2008`
- q944 (formula_1/challenging) F1=0.00 — EX=0, F1=0.00 | actual=0 / expected=1 rows
  - **Q**: How much faster in percentage is the champion than the driver who finished the race last in the 2008 Australian Grand Prix?
  - **Hint**: how much faster in percentage = divide(subtract(incremental time, champion time), last_driver time) * 100; last driver finished time = incremental time + champion time; only champion's finished time i
  - **Generated**: `WITH australian_gp_2008_race AS
  (SELECT races.raceid
   FROM races
   WHERE races.year = 2008
     AND races.name ILIKE '%Australian Grand Prix%'),
     champion_time AS
  (SELECT res.milliseconds AS champion_milliseconds
   FROM results AS res
   JOIN australian_gp_2008_race AS agp ON res.raceid `
  - **Reference**: `WITH time_in_seconds AS (SELECT T1.positionOrder, CASE WHEN T1.positionOrder = 1 THEN (CAST(SUBSTR(T1.time, 1, 1) AS REAL) * 3600) + (CAST(SUBSTR(T1.time, 3, 2) AS REAL) * 60) + CAST(SUBSTR(T1.time, 6) AS REAL) ELSE CAST(SUBSTR(T1.time, 2) AS REAL) END AS time_seconds FROM results AS T1 INNER JOIN r`
- q948 (formula_1/simple) F1=0.02 — EX=0, F1=0.02 | actual=79 / expected=1 rows
  - **Q**: What are the maximum points of British constructors?
  - **Hint**: maximum points = MAX(points); British is a nationality
  - **Generated**: `SELECT c.name AS constructor_name,
       MAX(cs.points) AS max_points
FROM constructorstandings cs
JOIN constructors c ON cs.constructorid = c.constructorid
WHERE c.nationality ILIKE 'British'
GROUP BY c.name
ORDER BY max_points DESC;`
  - **Reference**: `SELECT MAX(T1.points) FROM constructorStandings AS T1 INNER JOIN constructors AS T2 ON T1.constructorId = T2.constructorId WHERE T2.nationality = 'British'`
- q951 (formula_1/simple) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: How many Japanese constructors have 0 points in 2 races?
  - **Hint**: 2 races refers to COUNT(raceID) = 2; Japanese refers to constructors.nationality = 'Japanese';
  - **Generated**: `SELECT COUNT(DISTINCT c.constructorid) AS japanese_constructors_with_zero_points_in_two_races_count
FROM constructors c
JOIN constructorresults cr ON c.constructorid = cr.constructorid
WHERE c.nationality ILIKE 'Japanese'
  AND cr.points = 0
GROUP BY c.constructorid
HAVING COUNT(DISTINCT cr.raceid) `
  - **Reference**: `SELECT COUNT(T1.raceId) FROM constructorStandings AS T1 INNER JOIN constructors AS T2 ON T1.constructorId = T2.constructorId WHERE T1.points = 0 AND T2.nationality = 'Japanese' GROUP BY T1.constructorId HAVING COUNT(raceId) = 2`
- q954 (formula_1/challenging) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Please calculate the race completion percentage of Japanese drivers from 2007 to 2009.
  - **Hint**: from 2007 to 2009 refers to year between 2007 and 2009; race completion refers to time is not null; percentage = Divide(COUNT(DriverID where time is not null and year between 2007 and 2009),Count (Dri
  - **Generated**: `SELECT ROUND(CAST(COUNT(CASE
                            WHEN res.time IS NOT NULL THEN 1
                        END) AS DECIMAL(10, 2)) * 100.0 / COUNT(res.driverid), 2) AS race_completion_percentage
FROM results AS res
JOIN drivers AS d ON res.driverid = d.driverid
JOIN races AS ra ON res.raceid `
  - **Reference**: `SELECT CAST(SUM(CASE WHEN NOT T1.time IS NULL THEN 1 ELSE 0 END) AS REAL) * 100 / NULLIF(COUNT(T1.raceId), 0) FROM results AS T1 INNER JOIN races AS T2 ON T1.raceId = T2.raceId INNER JOIN drivers AS T3 ON T1.driverId = T3.driverId WHERE T3.nationality = 'Japanese' AND T2.year BETWEEN 2007 AND 2009`
- q955 (formula_1/challenging) F1=0.50 — EX=0, F1=0.50 | actual=25 / expected=25 rows
  - **Q**: What is the average time in seconds of champion for each year, before year 1975?
  - **Hint**: only champion's finished time is represented by 'HH:MM:SS.mmm'; finished the game refers to time is not null; before year 1975 refers to year < 1975;
  - **Generated**: `SELECT r.year AS race_year,
       AVG(res.milliseconds) / 1000.0 AS avg_champion_time_seconds
FROM races r
JOIN results res ON r.raceid = res.raceid
WHERE r.year < 1975
  AND res.position = 1
  AND res.milliseconds IS NOT NULL
GROUP BY r.year
ORDER BY r.year;`
  - **Reference**: `WITH time_in_seconds AS (SELECT T2.year, T2.raceId, T1.positionOrder, CASE WHEN T1.positionOrder = 1 THEN (CASE WHEN SPLIT_PART(T1.time, ':', 1) <> '' AND SPLIT_PART(T1.time, ':', 2) <> '' AND SPLIT_PART(SPLIT_PART(T1.time, ':', 3), '.', 1) <> '' THEN (CAST(SPLIT_PART(T1.time, ':', 1) AS REAL) * 360`
- q959 (formula_1/simple) F1=0.00 — reference SQL failed (BIRD-side bug): (sqlalchemy.exc.InvalidRequestError) A value is required for bind parameter '__'
[
  - **Q**: What is the fastest lap number of the champion in 2009?
  - **Hint**: in 2009 refers to year = 2009; Only the time of the champion shows in the format of "hour: minutes: seconds.millionsecond"
  - **Generated**: `SELECT lt.lap AS fastest_lap_number
FROM laptimes lt
JOIN races r ON lt.raceid = r.raceid
WHERE r.year = 2009
  AND lt.driverid =
    (SELECT ds.driverid
     FROM driverstandings ds
     WHERE ds.raceid =
         (SELECT r_inner.raceid
          FROM races r_inner
          WHERE r_inner.year = 20`
  - **Reference**: `SELECT T1.fastestLap FROM results AS T1 INNER JOIN races AS T2 ON T1.raceId = T2.raceId WHERE T2.year = 2009 AND T1.time LIKE '_:%:__.___'`
- q962 (formula_1/challenging) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: From 2000 to 2005, what percentage of drivers who were born before 1985 and the lap numbers were over 50?
  - **Hint**: born before 1985 refers to year(dob)<1985; in 2000 to 2005 refers to year between 2000 and 2005; percentage = Divide(COUNT(driverId where year (dob) <1985 and laps >50),COUNT(DriverID where year betwe
  - **Generated**: `SELECT ROUND((CAST(COUNT(DISTINCT CASE
                                      WHEN d.dob < '1985-01-01'
                                           AND lt.lap > 50 THEN d.driverid
                                      ELSE NULL
                                  END) AS DECIMAL) * 100) / CAST(COUNT(DIS`
  - **Reference**: `SELECT CAST(SUM(CASE WHEN TO_CHAR(CAST(T3.dob AS TIMESTAMP), 'YYYY') < '1985' AND T1.laps > 50 THEN 1 ELSE 0 END) AS REAL) * 100 / NULLIF(COUNT(*), 0) FROM results AS T1 INNER JOIN races AS T2 ON T1.raceId = T2.raceId INNER JOIN drivers AS T3 ON T1.driverId = T3.driverId WHERE T2.year BETWEEN 2000 A`
- q963 (formula_1/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: How many French drivers who obtain the laptime less than 02:00.00?
  - **Hint**: lap time less than 02:00.00 refers to seconds < 120;
  - **Generated**: `SELECT COUNT(DISTINCT d.driverid) AS french_drivers_with_fast_lap_count
FROM drivers d
JOIN laptimes l ON d.driverid = l.driverid
WHERE d.nationality ILIKE 'French'
  AND l.milliseconds < 120000;`
  - **Reference**: `SELECT COUNT(T1.driverId) FROM drivers AS T1 INNER JOIN lapTimes AS T2 ON T1.driverId = T2.driverId WHERE T1.nationality = 'French' AND (EXTRACT(MINUTE FROM T2.time::INTERVAL) * 60 + EXTRACT(SECOND FROM T2.time::INTERVAL)) < 120`
- q964 (formula_1/simple) F1=0.00 — EX=0, F1=0.00 | actual=0 / expected=157 rows
  - **Q**: List out the code for drivers who have nationality in America.
  - **Hint**: nationality = 'America'
  - **Generated**: `SELECT d.code AS driver_code
FROM drivers AS d
WHERE d.nationality ILIKE 'America';`
  - **Reference**: `SELECT code FROM drivers WHERE Nationality = 'American'`
- q967 (formula_1/simple) F1=0.67 — EX=0, F1=0.67 | actual=1 / expected=1 rows
  - **Q**: State code numbers of top 3 yougest drivers. How many Netherlandic drivers among them?
  - **Hint**: youngest driver refers to Max (year(dob)); Netherlandic and Dutch refer to the same country
  - **Generated**: `WITH youngest_drivers AS
  (SELECT d.code,
          d.nationality
   FROM drivers AS d
   ORDER BY d.dob DESC
   LIMIT 3)
SELECT STRING_AGG(yd.code, ', ') AS top_3_youngest_driver_codes,
       SUM(CASE
               WHEN yd.nationality ILIKE 'Dutch' THEN 1
               ELSE 0
           END) AS`
  - **Reference**: `SELECT COUNT(*) FROM (SELECT nationality FROM drivers ORDER BY dob DESC LIMIT 3) AS T3 WHERE nationality = 'Dutch'`
- q972 (formula_1/moderate) F1=0.00 — no SQL generated
  - **Q**: Which drivers who were born in 1971 and has the fastest lap time on the race? Give id and code of these drivers.
  - **Hint**: born in 1971 refers to year(dob) = 1971; has the fastest lap time refers to fastestLapTime has values
  - **Reference**: `SELECT T2.driverId, T2.code FROM results AS T1 INNER JOIN drivers AS T2 ON T1.driverId = T2.driverId WHERE TO_CHAR(CAST(T2.dob AS TIMESTAMP), 'YYYY') = '1971' AND NOT T1.fastestLapTime IS NULL`
- q978 (formula_1/simple) F1=0.32 — EX=0, F1=0.32 | actual=3 / expected=2 rows
  - **Q**: How many times the circuits were held in Austria? Please give their location and coordinates.
  - **Hint**: location coordinates refers to (lat,lng); Austria refers to country = 'Austria';
  - **Generated**: `SELECT c.name AS circuit_name,
       c.location AS circuit_location,
       c.lat AS latitude,
       c.lng AS longitude,
       COUNT(r.raceid) AS race_count
FROM circuits AS c
JOIN races AS r ON c.circuitid = r.circuitid
WHERE c.country ILIKE 'Austria'
GROUP BY c.circuitid,
         c.name,
     `
  - **Reference**: `SELECT DISTINCT location, lat, lng FROM circuits WHERE country = 'Austria'`
- q981 (formula_1/moderate) F1=0.00 — EX=0, F1=0.00 | actual=0 / expected=1 rows
  - **Q**: On what year did the youngest driver had his first qualifying race? Also state the name, date and time of the race.
  - **Hint**: date of birth refers to drivers.dob; The larger the birthday value, the younger the person is, and vice versa; first qualifying race refers to MIN(races.date);
  - **Generated**: `SELECT r.year AS race_year,
       r.name AS race_name,
       r.date AS race_date,
       r.time AS race_time
FROM drivers AS d
JOIN qualifying AS q ON d.driverid = q.driverid
JOIN races AS r ON q.raceid = r.raceid
WHERE d.driverid =
    (SELECT d_sub.driverid
     FROM drivers AS d_sub
     ORDER `
  - **Reference**: `SELECT T3.year, T3.name, T3.date, T3.time FROM qualifying AS T1 INNER JOIN drivers AS T2 ON T1.driverId = T2.driverId INNER JOIN races AS T3 ON T1.raceId = T3.raceId WHERE T1.driverId = (SELECT driverId FROM drivers ORDER BY dob DESC NULLS LAST LIMIT 1) ORDER BY T3.date ASC NULLS FIRST LIMIT 1`
- q988 (formula_1/challenging) F1=0.80 — EX=0, F1=0.80 | actual=3 / expected=3 rows
  - **Q**: List down top 3 German drivers who has the shortest average pit stop duration and were born between 1980-1985.
  - **Hint**: Full name of the driver refers to drivers.forename and drivers.surname; born between 1980-1985 refers to 1980< year(dob)>1985; Average pitstop duration refers to Divide(SUM(duration),COUNT(duration));
  - **Generated**: `SELECT d.forename AS driver_forename,
       d.surname AS driver_surname,
       AVG(p.milliseconds) AS avg_pit_stop_milliseconds
FROM drivers d
JOIN pitstops p ON d.driverid = p.driverid
WHERE d.nationality ILIKE 'German'
  AND d.dob BETWEEN '1980-01-01' AND '1985-12-31'
GROUP BY d.driverid,
      `
  - **Reference**: `SELECT T2.forename, T2.surname FROM pitStops AS T1 INNER JOIN drivers AS T2 ON T1.driverId = T2.driverId WHERE T2.nationality = 'German' AND EXTRACT(YEAR FROM T2.dob) BETWEEN 1980 AND 1985 GROUP BY T2.forename, T2.surname ORDER BY AVG(CAST(T1.duration AS INTERVAL))  LIMIT 3`
- q989 (formula_1/moderate) F1=0.00 — reference SQL failed (BIRD-side bug): (sqlalchemy.exc.InvalidRequestError) A value is required for bind parameter '__'
[
  - **Q**: Who is the champion of the Canadian Grand Prix in 2008? Indicate his finish time.
  - **Hint**: Only the time of the champion shows in the format of "hour: minutes: seconds.millionsecond";
  - **Generated**: `SELECT d.forename AS driver_forename,
       d.surname AS driver_surname,
       r.time AS finish_time
FROM races ra
JOIN results r ON ra.raceid = r.raceid
JOIN drivers d ON r.driverid = d.driverid
WHERE ra.name ILIKE 'Canadian Grand Prix'
  AND ra.year = 2008
  AND r.position = 1;`
  - **Reference**: `SELECT T1.time FROM results AS T1 INNER JOIN races AS T2 ON T1.raceId = T2.raceId WHERE T2.name = 'Canadian Grand Prix' AND T2.year = 2008 AND T1.time LIKE '_:%:__.___'`
- q990 (formula_1/challenging) F1=0.00 — reference SQL failed (BIRD-side bug): (sqlalchemy.exc.InvalidRequestError) A value is required for bind parameter '__'
[
  - **Q**: What is the constructor reference name of the champion in the 2009 Singapore Grand Prix? Please give its website.
  - **Hint**: the time of the champion shows in the format of "minutes: seconds.millionsecond" in which Max(time); constructor reference name refers to constructorRef; website refers to url
  - **Generated**: `SELECT c.constructorref AS constructor_reference_name,
       c.url AS constructor_website_url,
       r.time AS champion_time
FROM races ra
JOIN results r ON ra.raceid = r.raceid
JOIN constructors c ON r.constructorid = c.constructorid
WHERE ra.year = 2009
  AND ra.name ILIKE '%Singapore Grand Prix`
  - **Reference**: `SELECT T3.constructorRef, T3.url FROM results AS T1 INNER JOIN races AS T2 ON T1.raceId = T2.raceId INNER JOIN constructors AS T3 ON T1.constructorId = T3.constructorId WHERE T2.name = 'Singapore Grand Prix' AND T2.year = 2009 AND T1.time LIKE '_:%:__.___'`
- q994 (formula_1/challenging) F1=1.00 — EX=0, F1=1.00 | actual=1 / expected=1 rows
  - **Q**: Which constructor scored most points from Monaco Grand Prix between 1980 and 2010? List the score, name and nationality of this team.
  - **Hint**: Monaco Grand Priz refers to the race; race in year between 1980 and 2010
  - **Generated**: `SELECT c.name AS constructor_name,
       c.nationality AS constructor_nationality,
       SUM(cr.points) AS total_points
FROM constructors c
JOIN constructorresults cr ON c.constructorid = cr.constructorid
JOIN races r ON cr.raceid = r.raceid
WHERE r.name ILIKE 'Monaco Grand Prix'
  AND r.year BETW`
  - **Reference**: `SELECT SUM(T1.points), T2.name, T2.nationality FROM constructorResults AS T1 INNER JOIN constructors AS T2 ON T1.constructorId = T2.constructorId INNER JOIN races AS T3 ON T3.raceid = T1.raceid WHERE T3.name = 'Monaco Grand Prix' AND T3.year BETWEEN 1980 AND 2010 GROUP BY T2.name, T2.nationality ORD`
- q1001 (formula_1/challenging) F1=0.00 — EX=0, F1=0.00 | actual=0 / expected=1 rows
  - **Q**: What is full name of the racer who ranked 1st in the 3rd qualifying race held in the Marina Bay Street Circuit in 2008?
  - **Hint**: Ranked 1st in the 3rd qualifying race refer to MIN(q3); 2008 is the year of race; full name of racer = forename, surname
  - **Generated**: `SELECT d.forename || ' ' || d.surname AS driver_full_name
FROM drivers d
JOIN qualifying q ON d.driverid = q.driverid
JOIN races r ON q.raceid = r.raceid
JOIN circuits c ON r.circuitid = c.circuitid
WHERE q.position = 1
  AND r.round = 3
  AND c.name ILIKE 'Marina Bay Street Circuit'
  AND r.year = `
  - **Reference**: `SELECT T2.forename, T2.surname FROM qualifying AS T1 INNER JOIN drivers AS T2 ON T1.driverId = T2.driverId INNER JOIN races AS T3 ON T1.raceid = T3.raceid WHERE q3 IS NOT NULL AND T3.year = 2008 AND T3.circuitId IN (SELECT circuitId FROM circuits WHERE name = 'Marina Bay Street Circuit') ORDER BY CA`
- q1002 (formula_1/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: As of the present, what is the full name of the youngest racer? Indicate her nationality and the name of the race to which he/she first joined.
  - **Hint**: full name refers to forename+surname; Youngest racer = MAX(dob)
  - **Generated**: `SELECT CONCAT(d.forename, ' ', d.surname) AS racer_full_name,
       d.nationality AS racer_nationality,
       r.name AS first_joined_race_name
FROM drivers d
JOIN results res ON d.driverid = res.driverid
JOIN races r ON res.raceid = r.raceid
WHERE d.driverid =
    (SELECT d2.driverid
     FROM dri`
  - **Reference**: `SELECT T1.forename, T1.surname, T1.nationality, T3.name FROM drivers AS T1 INNER JOIN driverStandings AS T2 ON T1.driverId = T2.driverId INNER JOIN races AS T3 ON T2.raceId = T3.raceId WHERE T1.dob notnull ORDER BY T1.dob DESC LIMIT 1`
- q1011 (formula_1/challenging) F1=0.03 — EX=0, F1=0.03 | actual=20 / expected=20 rows
  - **Q**: Which top 20 driver created the shortest lap time ever record in a Formula_1 race? Please give them full names.
  - **Hint**: shortest lap time refers to MIN(time); the time format for the shortest lap time is 'MM:SS.mmm' or 'M:SS.mmm'; full name of the driver refers to forename, surname
  - **Generated**: `SELECT d.forename AS driver_forename,
       d.surname AS driver_surname,
       MIN(lt.milliseconds) AS shortest_lap_milliseconds
FROM laptimes lt
JOIN drivers d ON lt.driverid = d.driverid
GROUP BY d.driverid,
         d.forename,
         d.surname
ORDER BY shortest_lap_milliseconds ASC
LIMIT 20;`
  - **Reference**: `WITH lap_times_in_seconds AS (SELECT driverId, (CASE WHEN SPLIT_PART(time, ':', 1) <> '' THEN CAST(SPLIT_PART(time, ':', 1) AS float) * 60 ELSE 0 END + CASE WHEN SPLIT_PART(SPLIT_PART(time, ':', 2), '.', 1) <> '' THEN CAST(SPLIT_PART(SPLIT_PART(time, ':', 2), '.', 1) AS float) ELSE 0 END + CASE WHEN`
- q1014 (formula_1/challenging) F1=0.29 — EX=0, F1=0.29 | actual=2 / expected=1 rows
  - **Q**: Please list the lap records for the circuits in Italy.
  - **Hint**: lap record means the fastest time recorded which refers to time
  - **Generated**: `SELECT c.name AS circuit_name,
       d.forename AS driver_forename,
       d.surname AS driver_surname,
       lt.time AS fastest_lap_time,
       lt.milliseconds AS fastest_lap_milliseconds
FROM circuits c
JOIN races r ON c.circuitid = r.circuitid
JOIN laptimes lt ON r.raceid = lt.raceid
JOIN driv`
  - **Reference**: `WITH fastest_lap_times AS (SELECT T1.raceId, T1.FastestLapTime, (CAST(SPLIT_PART(T1.FastestLapTime, ':', 1) AS REAL) * 60) + (CAST(SPLIT_PART(SPLIT_PART(T1.FastestLapTime, ':', 2), '.', 1) AS REAL)) + (CAST(SPLIT_PART(T1.FastestLapTime, '.', 2) AS REAL) / 1000) AS time_in_seconds FROM results AS T1 `
- q726 (superhero/moderate) F1=0.06 — EX=0, F1=0.06 | actual=387 / expected=387 rows
  - **Q**: Rank heroes published by Marvel Comics by their height in descending order.
  - **Hint**: name refers to superhero_name; the tallest hero refers to MAX(height_cm); published by Marvel Comics refers to publisher_name = 'Marvel Comics'
  - **Generated**: `SELECT s.superhero_name AS hero_name,
       s.height_cm AS hero_height_cm
FROM superhero s
JOIN publisher p ON s.publisher_id = p.id
WHERE p.publisher_name ILIKE 'Marvel Comics'
ORDER BY s.height_cm DESC;`
  - **Reference**: `SELECT superhero_name, height_cm, RANK() OVER (ORDER BY height_cm DESC NULLS LAST) AS HeightRank FROM superhero INNER JOIN publisher ON superhero.publisher_id = publisher.id WHERE publisher.publisher_name = 'Marvel Comics'`
- q728 (superhero/moderate) F1=0.88 — EX=0, F1=0.88 | actual=19 / expected=19 rows
  - **Q**: Rank superheroes from Marvel Comics by their eye color popularity, starting with the most common color.
  - **Hint**: the superheroes from Marvel Comics refers to publisher_name = 'Marvel Comics'; most common color refers to COUNT(superhero.id) DESC;
  - **Generated**: `SELECT c.colour AS eye_color,
       COUNT(s.id) AS superhero_count,
       DENSE_RANK() OVER (
                          ORDER BY COUNT(s.id) DESC) AS popularity_rank
FROM superhero s
JOIN colour c ON s.eye_colour_id = c.id
JOIN publisher p ON s.publisher_id = p.id
WHERE p.publisher_name ILIKE 'Mar`
  - **Reference**: `SELECT colour.colour AS EyeColor, COUNT(superhero.id) AS Count, RANK() OVER (ORDER BY COUNT(superhero.id) DESC NULLS LAST) AS PopularityRank FROM superhero INNER JOIN colour ON superhero.eye_colour_id = colour.id INNER JOIN publisher ON superhero.publisher_id = publisher.id WHERE publisher.publisher`
- q736 (superhero/moderate) F1=0.00 — no SQL generated
  - **Q**: Who is the dumbest superhero?
  - **Hint**: the dumbest superhero refers to MIN(attribute_value) where attribute_name = 'Intelligence'
  - **Reference**: `SELECT T1.superhero_name FROM superhero AS T1 INNER JOIN hero_attribute AS T2 ON T1.id = T2.hero_id INNER JOIN attribute AS T3 ON T2.attribute_id = T3.id WHERE T3.attribute_name = 'Intelligence' ORDER BY T2.attribute_value NULLS FIRST LIMIT 1`
- q743 (superhero/challenging) F1=0.50 — EX=0, F1=0.50 | actual=1 / expected=1 rows
  - **Q**: What is the percentage of superheroes who act in their own self-interest or make decisions based on their own moral code? Indicate how many of the said superheroes were published by Marvel Comics.
  - **Hint**: published by Marvel Comics refers to publisher_name = 'Marvel Comics'; superheroes who act in their own self-interest or make decisions based on their own moral code refers to alignment = 'Bad'; calcu
  - **Generated**: `WITH total_superheroes AS
  (SELECT COUNT(id) AS total_count
   FROM superhero),
     bad_alignment_superheroes AS
  (SELECT COUNT(s.id) AS bad_alignment_count
   FROM superhero AS s
   JOIN alignment AS a ON s.alignment_id = a.id
   WHERE a.alignment ILIKE 'Bad'),
     marvel_bad_alignment_superher`
  - **Reference**: `SELECT (CAST(COUNT(*) AS REAL) * 100 / NULLIF((SELECT COUNT(*) FROM superhero), 0)), CAST(SUM(CASE WHEN T2.publisher_name = 'Marvel Comics' THEN 1 ELSE 0 END) AS REAL) FROM superhero AS T1 INNER JOIN publisher AS T2 ON T1.publisher_id = T2.id INNER JOIN alignment AS T3 ON T3.id = T1.alignment_id WHE`
- q744 (superhero/challenging) F1=0.67 — EX=0, F1=0.67 | actual=1 / expected=1 rows
  - **Q**: Between DC and Marvel Comics, which publisher has published more superheroes? Find the difference in the number of superheroes they have published.
  - **Hint**: DC refers to publisher_name = 'DC Comics'; Marvel Comics refers to publisher_name = 'Marvel Comics'; calculation = SUBTRACT(SUM(publisher_name = 'Marvel Comics'), SUM(publisher_name = 'DC Comics'))
  - **Generated**: `SELECT CASE
           WHEN SUM(CASE
                        WHEN p.publisher_name ILIKE 'Marvel Comics' THEN 1
                        ELSE 0
                    END) > SUM(CASE
                                   WHEN p.publisher_name ILIKE 'DC Comics' THEN 1
                                   ELSE`
  - **Reference**: `SELECT SUM(CASE WHEN T2.publisher_name = 'Marvel Comics' THEN 1 ELSE 0 END) - SUM(CASE WHEN T2.publisher_name = 'DC Comics' THEN 1 ELSE 0 END) FROM superhero AS T1 INNER JOIN publisher AS T2 ON T1.publisher_id = T2.id`
- q751 (superhero/moderate) F1=0.00 — EX=0, F1=0.00 | actual=5 / expected=5 rows
  - **Q**: List down at least five superpowers of male superheroes.
  - **Hint**: male refers to gender = 'Male'; superpowers refers to power_name;
  - **Generated**: `SELECT DISTINCT sp.power_name AS superpower_name
FROM superhero sh
JOIN gender g ON sh.gender_id = g.id
JOIN hero_power hp ON sh.id = hp.hero_id
JOIN superpower sp ON hp.power_id = sp.id
WHERE g.gender ILIKE 'Male'
LIMIT 5;`
  - **Reference**: `SELECT T3.power_name FROM superhero AS T1 INNER JOIN hero_power AS T2 ON T1.id = T2.hero_id INNER JOIN superpower AS T3 ON T3.id = T2.power_id INNER JOIN gender AS T4 ON T4.id = T1.gender_id WHERE T4.gender = 'Male' LIMIT 5`
- q753 (superhero/moderate) F1=0.00 — EX=0, F1=0.00 | actual=0 / expected=15 rows
  - **Q**: Among the superheroes with height from 170 to 190, list the names of the superheroes with no eye color.
  - **Hint**: height from 170 to 190 refers to height_cm BETWEEN 170 AND 190; no eye color refers to colour = 'No Colour'
  - **Generated**: `SELECT s.superhero_name AS superhero_name
FROM superhero s
WHERE s.height_cm BETWEEN 170 AND 190
  AND s.eye_colour_id IS NULL;`
  - **Reference**: `SELECT DISTINCT T1.superhero_name FROM superhero AS T1 INNER JOIN colour AS T2 ON T1.eye_colour_id = T2.id WHERE T1.height_cm BETWEEN 170 AND 190 AND T2.colour = 'No Colour'`
- q760 (superhero/challenging) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: In superheroes with height between 150 to 180, what is the percentage of heroes published by Marvel Comics?
  - **Hint**: height between 150 to 180 refers to height_cm BETWEEN 150 AND 180; heroes published by Marvel Comics refers to publisher_name = 'Marvel Comics'; calculation = MULTIPLY(DIVIDE(SUM(publisher.id = 13)), 
  - **Generated**: `SELECT ROUND(CAST(SUM(CASE
                          WHEN p.publisher_name ILIKE 'Marvel Comics' THEN 1
                          ELSE 0
                      END) AS NUMERIC) * 100 / COUNT(s.id), 2) AS marvel_comics_percentage
FROM superhero s
JOIN publisher p ON s.publisher_id = p.id
WHERE s.heigh`
  - **Reference**: `SELECT CAST(COUNT(CASE WHEN T2.publisher_name = 'Marvel Comics' THEN 1 ELSE NULL END) AS REAL) * 100 / NULLIF(COUNT(T1.id), 0) FROM superhero AS T1 INNER JOIN publisher AS T2 ON T1.publisher_id = T2.id WHERE T1.height_cm BETWEEN 150 AND 180`
- q769 (superhero/challenging) F1=0.67 — EX=0, F1=0.67 | actual=1 / expected=1 rows
  - **Q**: Which superhero has the most durability published by Dark Horse Comics?
  - **Hint**: which superhero refers to superhero_name; most durability refers to MAX(attribute_value) WHERE attribute_name = 'durability'; published by Dark Horse Comics refers to publisher_name = 'Dark Horse Comi
  - **Generated**: `SELECT s.superhero_name AS superhero_name,
       ha.attribute_value AS durability_value
FROM superhero AS s
JOIN publisher AS p ON s.publisher_id = p.id
JOIN hero_attribute AS ha ON s.id = ha.hero_id
JOIN attribute AS a ON ha.attribute_id = a.id
WHERE p.publisher_name ILIKE 'Dark Horse Comics'
  AN`
  - **Reference**: `SELECT T1.superhero_name FROM superhero AS T1 INNER JOIN hero_attribute AS T2 ON T1.id = T2.hero_id INNER JOIN attribute AS T3 ON T3.id = T2.attribute_id INNER JOIN publisher AS T4 ON T4.id = T1.publisher_id WHERE T4.publisher_name = 'Dark Horse Comics' AND T3.attribute_name = 'Durability' ORDER BY `
- q772 (superhero/challenging) F1=0.00 — EX=0, F1=0.00 | actual=5 / expected=5 rows
  - **Q**: List the eyes, hair and skin colour of all female superheroes published by Dark Horse Comics.
  - **Hint**: eyes refers to eye_colour_id; hair refers to hair_colour_id; skin colour refers to skin_colour_id; female superheroes refers to gender = 'Female'; published by Dark Horse Comics refers to publisher_na
  - **Generated**: `SELECT s.superhero_name AS superhero_name,
       ec.colour AS eye_colour,
       hc.colour AS hair_colour,
       sc.colour AS skin_colour
FROM superhero AS s
JOIN gender AS g ON s.gender_id = g.id
JOIN publisher AS p ON s.publisher_id = p.id
LEFT JOIN colour AS ec ON s.eye_colour_id = ec.id
LEFT J`
  - **Reference**: `SELECT T1.eye_colour_id, T1.hair_colour_id, T1.skin_colour_id FROM superhero AS T1 INNER JOIN publisher AS T2 ON T2.id = T1.publisher_id INNER JOIN gender AS T3 ON T3.id = T1.gender_id WHERE T2.publisher_name = 'Dark Horse Comics' AND T3.gender = 'Female'`
- q775 (superhero/challenging) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What is the percentage of blue female superheroes among all female superheroes?
  - **Hint**: percentage = MULTIPLY(DIVIDE(SUM(colour = 'Blue' WHERE gender = 'Female'), COUNT(gender = 'Female')), 100); blue refers to the color = 'Blue' WHERE skin_colour_id = colour.id; female refers to gender 
  - **Generated**: `SELECT ROUND(CAST(SUM(CASE
                          WHEN c.colour ILIKE 'Blue' THEN 1
                          ELSE 0
                      END) AS NUMERIC) * 100.0 / COUNT(s.id), 2) AS blue_female_superhero_pct
FROM superhero s
JOIN gender g ON s.gender_id = g.id
JOIN colour c ON s.skin_colour_id`
  - **Reference**: `SELECT CAST(COUNT(CASE WHEN T3.colour = 'Blue' THEN T1.id ELSE NULL END) AS REAL) * 100 / NULLIF(COUNT(T1.id), 0) FROM superhero AS T1 INNER JOIN gender AS T2 ON T1.gender_id = T2.id INNER JOIN colour AS T3 ON T1.skin_colour_id = T3.id WHERE T2.gender = 'Female'`
- q788 (superhero/challenging) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: How many percent of female heroes were published by Marvel Comics?
  - **Hint**: percent = MULTIPLY(DIVIDE(SUM(gender = 'Female' WHERE publisher_name = 'Marvel Comics'), COUNT(publisher_name = 'Marvel Comics')), 100); female heroes refers to gender = 'Female'; Marvel Comics refers
  - **Generated**: `WITH female_heroes AS
  (SELECT s.id AS hero_id,
          p.publisher_name
   FROM superhero s
   JOIN gender g ON s.gender_id = g.id
   LEFT JOIN publisher p ON s.publisher_id = p.id
   WHERE g.gender ILIKE 'Female'),
     total_female_count AS
  (SELECT COUNT(hero_id) AS total_count
   FROM femal`
  - **Reference**: `SELECT CAST(COUNT(CASE WHEN T2.publisher_name = 'Marvel Comics' THEN 1 ELSE NULL END) AS REAL) * 100 / NULLIF(COUNT(T1.id), 0) FROM superhero AS T1 INNER JOIN publisher AS T2 ON T1.publisher_id = T2.id INNER JOIN gender AS T3 ON T1.gender_id = T3.id WHERE T3.gender = 'Female'`
- q791 (superhero/simple) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Calculate the average height for all superhero.
  - **Hint**: average = DIVIDE(SUM(height_cm), COUNT(all heros));
  - **Generated**: `SELECT AVG(s.height_cm) AS average_height_cm
FROM superhero AS s;`
  - **Reference**: `SELECT CAST(SUM(height_cm) AS REAL) / NULLIF(COUNT(id), 0) FROM superhero`
- q794 (superhero/moderate) F1=0.67 — EX=0, F1=0.67 | actual=1 / expected=1 rows
  - **Q**: Which hero was the fastest?
  - **Hint**: which hero refers to superhero_name; fastest refers to MAX(attribute_value) WHERE attribute_name = 'Speed';
  - **Generated**: `SELECT s.superhero_name AS superhero_name,
       ha.attribute_value AS speed_value
FROM superhero s
JOIN hero_attribute ha ON s.id = ha.hero_id
JOIN attribute a ON ha.attribute_id = a.id
WHERE a.attribute_name ILIKE 'Speed'
ORDER BY ha.attribute_value DESC
LIMIT 1;`
  - **Reference**: `SELECT T1.superhero_name FROM superhero AS T1 INNER JOIN hero_attribute AS T2 ON T1.id = T2.hero_id INNER JOIN attribute AS T3 ON T2.attribute_id = T3.id WHERE T3.attribute_name = 'Speed' ORDER BY T2.attribute_value DESC NULLS LAST LIMIT 1`
- q800 (superhero/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Calculate the percentage of superheroes with blue eyes.
  - **Hint**: percentage = MULTIPLY(DIVIDE(SUM(superhero_name WHERE color = 'Blue'), COUNT(superhero_name)), 100.0); blue eyes refers to color = 'Blue' and color.id =  eye_colour_id = 7;
  - **Generated**: `SELECT ROUND((CAST(COUNT(CASE
                             WHEN c.id = 7 THEN s.id
                         END) AS NUMERIC) * 100.0) / COUNT(s.id), 2) AS blue_eyed_superhero_percentage
FROM superhero s
JOIN colour c ON s.eye_colour_id = c.id;`
  - **Reference**: `SELECT CAST(COUNT(CASE WHEN T2.colour = 'Blue' THEN 1 ELSE NULL END) AS REAL) * 100 / NULLIF(COUNT(T1.id), 0) FROM superhero AS T1 INNER JOIN colour AS T2 ON T1.eye_colour_id = T2.id`
- q801 (superhero/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Find the ratio between male superheroes and female superheroes.
  - **Hint**: ratio = DIVIDE(SUM(gender_id = 1) / SUM(gender_id = 2)); male superheroes refers to gender = 'Female'; female superheroes refers to gender = 'Male';
  - **Generated**: `SELECT CAST(SUM(CASE
                    WHEN s.gender_id = 1 THEN 1
                    ELSE 0
                END) AS NUMERIC) / SUM(CASE
                                           WHEN s.gender_id = 2 THEN 1
                                           ELSE 0
                                       `
  - **Reference**: `SELECT CAST(COUNT(CASE WHEN T2.gender = 'Male' THEN T1.id ELSE NULL END) AS REAL) / NULLIF(COUNT(CASE WHEN T2.gender = 'Female' THEN T1.id ELSE NULL END), 0) FROM superhero AS T1 INNER JOIN gender AS T2 ON T1.gender_id = T2.id`
- q829 (superhero/challenging) F1=0.40 — EX=0, F1=0.40 | actual=1 / expected=1 rows
  - **Q**: Which publisher created more superheroes: DC or Marvel Comics? Find the difference in the number of superheroes.
  - **Hint**: DC refers to publisher_name = 'DC Comics'; Marvel Comics refers to publisher_name = 'Marvel Comics'; difference = SUBTRACT(SUM(publisher_name = 'DC Comics'), SUM(publisher_name = 'Marvel Comics'));
  - **Generated**: `SELECT SUM(CASE
               WHEN p.publisher_name ILIKE 'DC Comics' THEN 1
               ELSE 0
           END) AS dc_superhero_count,
       SUM(CASE
               WHEN p.publisher_name ILIKE 'Marvel Comics' THEN 1
               ELSE 0
           END) AS marvel_superhero_count,
       (SUM(CA`
  - **Reference**: `SELECT SUM(CASE WHEN T2.publisher_name = 'DC Comics' THEN 1 ELSE 0 END) - SUM(CASE WHEN T2.publisher_name = 'Marvel Comics' THEN 1 ELSE 0 END) FROM superhero AS T1 INNER JOIN publisher AS T2 ON T1.publisher_id = T2.id`
- q531 (codebase_community/simple) F1=0.50 — EX=0, F1=0.50 | actual=2 / expected=1 rows
  - **Q**: Which user has a higher reputation, Harlan or Jarrod Dixon?
  - **Hint**: "Harlan" and "Jarrod Dixon" are both DisplayName; highest reputation refers to Max(Reputation)
  - **Generated**: `SELECT displayname AS user_display_name,
       reputation AS user_reputation
FROM users
WHERE displayname ILIKE 'Harlan'
  OR displayname ILIKE 'Jarrod Dixon'
ORDER BY reputation DESC;`
  - **Reference**: `SELECT DisplayName FROM users WHERE DisplayName IN ('Harlan', 'Jarrod Dixon') AND Reputation = (SELECT MAX(Reputation) FROM users WHERE DisplayName IN ('Harlan', 'Jarrod Dixon'))`
- q533 (codebase_community/simple) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: How many users last accessed the website after 2014/9/1?
  - **Hint**: last accessed after 2014/9/1 refers to LastAccessDate > '2014-09-01'
  - **Generated**: `SELECT COUNT(u.id) AS user_count
FROM users u
WHERE u.lastaccessdate > '2014-09-01';`
  - **Reference**: `SELECT COUNT(Id) FROM users WHERE DATE(LastAccessDate) > '2014-09-01'`
- q539 (codebase_community/simple) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Who is the owner of the post "Eliciting priors from experts"?
  - **Hint**: "Eliciting priors from experts" is the Title of post; owner refers to DisplayName
  - **Generated**: `SELECT p.ownerdisplayname AS post_owner_display_name
FROM posts AS p
WHERE p.title ILIKE 'Eliciting priors from experts';`
  - **Reference**: `SELECT T2.DisplayName FROM posts AS T1 INNER JOIN users AS T2 ON T1.OwnerUserId = T2.Id WHERE T1.Title = 'Eliciting priors from experts'`
- q537 (codebase_community/simple) F1=0.67 — EX=0, F1=0.67 | actual=1 / expected=1 rows
  - **Q**: How many posts does the user csgillespie own?
  - **Hint**: "csgillespie" is the DisplayName of user
  - **Generated**: `SELECT u.displayname AS user_display_name,
       COUNT(p.id) AS post_count
FROM users AS u
JOIN posts AS p ON u.id = p.owneruserid
WHERE u.displayname ILIKE 'csgillespie'
GROUP BY u.displayname;`
  - **Reference**: `SELECT COUNT(T1.id) FROM posts AS T1 INNER JOIN users AS T2 ON T1.OwnerUserId = T2.Id WHERE T2.DisplayName = 'csgillespie'`
- q549 (codebase_community/simple) F1=0.00 — EX=0, F1=0.00 | actual=100 / expected=1 rows
  - **Q**: From which post is the tag "bayesian" excerpted from? Please give the body of the post.
  - **Hint**: "bayesian" is the TagName; excerpt from refers to ExcerptPostId
  - **Generated**: `SELECT p.body AS post_body
FROM posts AS p
WHERE p.tags ILIKE '%<bayesian>%'
LIMIT 100;`
  - **Reference**: `SELECT T2.Body FROM tags AS T1 INNER JOIN posts AS T2 ON T2.Id = T1.ExcerptPostId WHERE T1.TagName = 'bayesian'`
- q557 (codebase_community/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Among the posts with a score of over 5, what is the percentage of them being owned by an elder user?
  - **Hint**: score of over 5 refers to Score > 5; elder user refers to Age > 65; percentage = Divide (Count(Id where Age>65), Count(Id)) * 100
  - **Generated**: `SELECT (SUM(CASE
                WHEN u.age > 60 THEN 1
                ELSE 0
            END)::numeric * 100.0) / COUNT(p.id) AS elder_owned_post_percentage
FROM posts AS p
JOIN users AS u ON p.owneruserid = u.id
WHERE p.score > 5;`
  - **Reference**: `SELECT CAST(SUM(CASE WHEN T2.Age > 65 THEN 1 ELSE 0 END) AS REAL) * 100 / NULLIF(COUNT(T1.Id), 0) FROM posts AS T1 INNER JOIN users AS T2 ON T1.OwnerUserId = T2.Id WHERE T1.Score > 5`
- q584 (codebase_community/moderate) F1=0.00 — EX=0, F1=0.00 | actual=14254 / expected=8 rows
  - **Q**: Write all the comments left by users who edited the post titled 'Why square the difference instead of taking the absolute value in standard deviation?'
  - **Hint**: "Why square the difference instead of taking the absolute value in standard deviation?" is the Title of post;
  - **Generated**: `SELECT DISTINCT c.id AS comment_id,
                c.postid AS commented_post_id,
                c.score AS comment_score,
                c.text AS comment_text,
                c.creationdate AS comment_creation_date,
                c.userid AS comment_user_id,
                c.userdisplayname`
  - **Reference**: `SELECT T2.Comment FROM posts AS T1 INNER JOIN postHistory AS T2 ON T1.Id = T2.PostId WHERE T1.Title = 'Why square the difference instead of taking the absolute value in standard deviation?'`
- q586 (codebase_community/challenging) F1=0.00 — no SQL generated
  - **Q**: Which user added a bounty amount of 50 to the post title mentioning variance?
  - **Hint**: bounty amount of 50 refers to BountyAmount = 50; user refers to DisplayName; title mentioning variance refers to Title include 'variance'
  - **Reference**: `SELECT T3.DisplayName, T1.Title FROM posts AS T1 INNER JOIN votes AS T2 ON T1.Id = T2.PostId INNER JOIN users AS T3 ON T3.Id = T2.UserId WHERE T2.BountyAmount = 50 AND T1.Title LIKE '%variance%'`
- q587 (codebase_community/moderate) F1=0.21 — EX=0, F1=0.21 | actual=4 / expected=9 rows
  - **Q**: Calculate the average view count of each post tagged as 'humor' and list the title and the comment of each post.
  - **Hint**: tagged as  'humor' refers to tag = '<humor>'; comment of the post refers to Text; average view count = AVG(ViewCount)
  - **Generated**: `SELECT p.title AS post_title,
       p.body AS post_comment,
       AVG(p.viewcount) AS average_view_count
FROM posts AS p
WHERE p.tags ILIKE '%<humor>%'
GROUP BY p.title,
         p.body;`
  - **Reference**: `SELECT AVG(T2.ViewCount) AS AverageViewCount, T2.Title, T1.Text FROM comments AS T1 INNER JOIN posts AS T2 ON T2.Id = T1.PostId WHERE T2.Tags = '<humor>' GROUP BY T2.Title, T1.Text`
- q595 (codebase_community/moderate) F1=0.00 — EX=0, F1=0.00 | actual=0 / expected=94 rows
  - **Q**: Which user have only one post history per post and having at least 1000 views?
  - **Hint**: having at least 1000 view refers to Views > = 1000; user refers to UserId
  - **Generated**: `SELECT u.id AS user_id,
       u.displayname AS user_display_name,
       u.views AS user_views
FROM users u
JOIN
  (SELECT ph.userid
   FROM posthistory ph
   GROUP BY ph.userid
   HAVING COUNT(*) = COUNT(DISTINCT ph.postid)) AS user_single_post_history ON u.id = user_single_post_history.userid
WHE`
  - **Reference**: `SELECT T2.UserId FROM users AS T1 INNER JOIN postHistory AS T2 ON T1.Id = T2.UserId INNER JOIN posts AS T3 ON T2.PostId = T3.Id WHERE T3.ViewCount >= 1000 GROUP BY T2.UserId HAVING COUNT(DISTINCT T2.PostHistoryTypeId) = 1`
- q598 (codebase_community/challenging) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What is the percentage difference of student badges given during 2010 and 2011?
  - **Hint**: student badges refers to badge's name = 'Student'; during 2010 refers to Year(Date) = 2010; during 2011 refers to Year(Date) = 2011; percentage difference = Subtract (Divide(Count(Name where Year(Date
  - **Generated**: `WITH student_badge_counts AS
  (SELECT SUM(CASE
                  WHEN EXTRACT(YEAR
                               FROM b.date) = 2010 THEN 1
                  ELSE 0
              END) AS count_2010,
          SUM(CASE
                  WHEN EXTRACT(YEAR
                               FROM b.date) `
  - **Reference**: `SELECT CAST(SUM(CASE WHEN TO_CHAR(CAST(Date AS TIMESTAMP), 'YYYY') = '2010' THEN 1 ELSE 0 END) AS REAL) * 100 / NULLIF(COUNT(Id), 0) - CAST(SUM(CASE WHEN TO_CHAR(CAST(Date AS TIMESTAMP), 'YYYY') = '2011' THEN 1 ELSE 0 END) AS REAL) * 100 / NULLIF(COUNT(Id), 0) FROM badges WHERE Name = 'Student'`
- q629 (codebase_community/simple) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Calculate the ratio of votes in 2010 and 2011.
  - **Hint**: DIVIDE(COUNT(Id where YEAR(CreationDate) = 2010), COUNT(Id where YEAR(CreationDate) = 2011)) FROM votes;
  - **Generated**: `SELECT ROUND(CAST(SUM(CASE
                          WHEN EXTRACT(YEAR
                                       FROM v.creationdate) = 2010 THEN 1
                          ELSE 0
                      END) AS NUMERIC) / NULLIF(SUM(CASE
                                                        WHEN EXTR`
  - **Reference**: `SELECT CAST(SUM(CASE WHEN TO_CHAR(CAST(CreationDate AS TIMESTAMP), 'YYYY') = '2010' THEN 1 ELSE 0 END) AS REAL) / NULLIF(SUM(CASE WHEN TO_CHAR(CAST(CreationDate AS TIMESTAMP), 'YYYY') = '2011' THEN 1 ELSE 0 END), 0) FROM votes`
- q633 (codebase_community/moderate) F1=0.67 — EX=0, F1=0.67 | actual=1 / expected=1 rows
  - **Q**: Which post by slashnick has the most answers count? State the post ID.
  - **Hint**: most answers count refers to MAX(AnswerCount); post by slashnick refers to DisplayName = 'slashnick';
  - **Generated**: `SELECT p.id AS post_id,
       p.answercount AS answer_count
FROM posts AS p
JOIN users AS u ON p.owneruserid = u.id
WHERE u.displayname ILIKE 'slashnick'
ORDER BY p.answercount DESC
LIMIT 1;`
  - **Reference**: `SELECT T2.PostId FROM users AS T1 INNER JOIN postHistory AS T2 ON T1.Id = T2.UserId INNER JOIN posts AS T3 ON T2.PostId = T3.Id WHERE T1.DisplayName = 'slashnick' ORDER BY T3.AnswerCount DESC NULLS LAST LIMIT 1`
- q634 (codebase_community/challenging) F1=0.50 — EX=0, F1=0.50 | actual=1 / expected=1 rows
  - **Q**: Among posts by Harvey Motulsky and Noah Snyder, which one has higher popularity?
  - **Hint**: Has higher popularity means the post has higher view count ; calculation = MAX(SUM(ViewCount)) where DisplayName = 'Harvey Motulsky' OR DisplayName = 'Noah Snyder';
  - **Generated**: `SELECT p.title AS post_title,
       u.displayname AS owner_display_name,
       p.viewcount AS post_view_count
FROM posts p
JOIN users u ON p.owneruserid = u.id
WHERE u.displayname ILIKE 'Harvey Motulsky'
  OR u.displayname ILIKE 'Noah Snyder'
ORDER BY p.viewcount DESC
LIMIT 1;`
  - **Reference**: `SELECT T1.DisplayName FROM users AS T1 INNER JOIN postHistory AS T2 ON T1.Id = T2.UserId INNER JOIN posts AS T3 ON T2.PostId = T3.Id WHERE T1.DisplayName = 'Harvey Motulsky' OR T1.DisplayName = 'Noah Snyder' GROUP BY T1.DisplayName ORDER BY SUM(T3.ViewCount) DESC NULLS LAST LIMIT 1`
- q637 (codebase_community/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=5 rows
  - **Q**: State all the tags used by Mark Meckes in his posts that doesn't have comments.
  - **Hint**: used by Mark Meckes refers to DisplayName = 'Mark Meckes'; Doen't have comments refers to CommentCount = 0;
  - **Generated**: `SELECT DISTINCT TRIM(UNNEST(STRING_TO_ARRAY(TRIM(p.tags, '<>'), '><'))) AS post_tag
FROM users u
JOIN posts p ON u.id = p.owneruserid
WHERE u.displayname ILIKE 'Mark Meckes'
  AND p.commentcount = 0;`
  - **Reference**: `SELECT T3.Tags FROM users AS T1 INNER JOIN postHistory AS T2 ON T1.Id = T2.UserId INNER JOIN posts AS T3 ON T3.Id = T2.PostId WHERE T1.DisplayName = 'Mark Meckes' AND T3.CommentCount = 0`
- q639 (codebase_community/challenging) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Based on posts posted by Community, calculate the percentage of posts that use the R language.
  - **Hint**: DIVIDE(COUNT(PostId WHERE TagName = 'r')), (COUNT(PostId WHERE DisplayName = 'Community')) as percentage; R language refers to tagname = 'r'
  - **Generated**: `SELECT ROUND((SUM(CASE
                      WHEN p.tags ILIKE '%<r>%' THEN 1
                      ELSE 0
                  END) * 100.0) / COUNT(p.id), 2) AS r_language_post_percentage
FROM posts AS p
WHERE p.communityowneddate IS NOT NULL;`
  - **Reference**: `SELECT CAST(SUM(CASE WHEN T3.TagName = 'r' THEN 1 ELSE 0 END) AS REAL) * 100 / NULLIF(COUNT(T1.Id), 0) FROM users AS T1 INNER JOIN postHistory AS T2 ON T1.Id = T2.UserId INNER JOIN tags AS T3 ON T3.ExcerptPostId = T2.PostId WHERE T1.DisplayName = 'Community'`
- q640 (codebase_community/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Calculate the difference in view count from post posted by Mornington and view count from posts posted by Amos.
  - **Hint**: calculation = SUBTRACT(SUM(ViewCount where DisplayName = 'Mornington'), SUM(ViewCount where DisplayName = 'Amos'));
  - **Generated**: `SELECT SUM(CASE
               WHEN u.displayname ILIKE 'Mornington' THEN p.viewcount
               ELSE 0
           END) - SUM(CASE
                          WHEN u.displayname ILIKE 'Amos' THEN p.viewcount
                          ELSE 0
                      END) AS view_count_difference
FROM `
  - **Reference**: `SELECT SUM(CASE WHEN T1.DisplayName = 'Mornington' THEN T3.ViewCount ELSE 0 END) - SUM(CASE WHEN T1.DisplayName = 'Amos' THEN T3.ViewCount ELSE 0 END) AS diff FROM users AS T1 INNER JOIN postHistory AS T2 ON T1.Id = T2.UserId INNER JOIN posts AS T3 ON T3.Id = T2.PostId`
- q665 (codebase_community/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What is the average monthly number of links created in 2010 for posts that have no more than 2 answers?
  - **Hint**: calculation = DIVIDE(COUNT(Id where YEAR(CreationDate) = 2010 and AnswerCount < = 2), 12)
  - **Generated**: `SELECT AVG(monthly_link_count) AS avg_monthly_links_created
FROM
  (SELECT EXTRACT(MONTH
                  FROM pl.creationdate) AS month_number,
          COUNT(pl.id) AS monthly_link_count
   FROM postlinks pl
   JOIN posts p ON pl.postid = p.id
   WHERE EXTRACT(YEAR
                 FROM pl.creat`
  - **Reference**: `SELECT CAST(COUNT(T1.Id) AS REAL) / NULLIF(12, 0) FROM postLinks AS T1 INNER JOIN posts AS T2 ON T1.PostId = T2.Id WHERE T2.AnswerCount <= 2 AND TO_CHAR(CAST(T1.CreationDate AS TIMESTAMP), 'YYYY') = '2010'`
- q672 (codebase_community/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Among the users located in United Kingdom, how many users whose post have a total favorite amount of 4 or more?
  - **Hint**: favorite amount of 4 or more refers to FavoriteCount > = 4; Location = 'United Kingdom';
  - **Generated**: `SELECT COUNT(sub.user_id) AS user_count
FROM
  (SELECT u.id AS user_id
   FROM users AS u
   JOIN posts AS p ON u.id = p.owneruserid
   WHERE u.location ILIKE '%United Kingdom%'
   GROUP BY u.id
   HAVING SUM(p.favoritecount) >= 4) AS sub;`
  - **Reference**: `SELECT COUNT(T1.Id) FROM users AS T1 INNER JOIN posts AS T2 ON T1.Id = T2.OwnerUserId WHERE T1.Location = 'United Kingdom' AND T2.FavoriteCount >= 4`
- q678 (codebase_community/simple) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Which post by Harvey Motulsky has the most views? Please give the id and title of this post.
  - **Hint**: DisplayName = 'Harvey Motulsky'; the most views refer to MAX(ViewCount);
  - **Generated**: `SELECT p.id AS post_id,
       p.title AS post_title
FROM posts p
JOIN users u ON p.owneruserid = u.id
WHERE u.displayname ILIKE 'Harvey Motulsky'
ORDER BY p.viewcount DESC
LIMIT 1;`
  - **Reference**: `SELECT T2.Id, T2.Title FROM users AS T1 INNER JOIN posts AS T2 ON T1.Id = T2.OwnerUserId WHERE T1.DisplayName = 'Harvey Motulsky' ORDER BY T2.ViewCount DESC NULLS LAST LIMIT 1`
- q682 (codebase_community/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Which is the most valuable post in 2010? Please give its id and the owner's display name.
  - **Hint**: the most valuable post in 2015 refers to MAX(FavoriteCount) where year(CreationDate) = 2010;
  - **Generated**: `SELECT p.id AS post_id,
       u.displayname AS owner_display_name,
       p.favoritecount AS favorite_count
FROM posts p
JOIN users u ON p.owneruserid = u.id
WHERE EXTRACT(YEAR
              FROM p.creaiondate) = 2010
ORDER BY p.favoritecount DESC
LIMIT 1;`
  - **Reference**: `SELECT T2.OwnerUserId, T1.DisplayName FROM users AS T1 INNER JOIN posts AS T2 ON T1.Id = T2.OwnerUserId WHERE TO_CHAR(CAST(T1.CreationDate AS TIMESTAMP), 'YYYY') = '2010' ORDER BY T2.FavoriteCount DESC NULLS LAST LIMIT 1`
- q683 (codebase_community/moderate) F1=0.00 — no SQL generated
  - **Q**: What is the percentage of posts whose owners had a reputation of over 1000 in 2011?
  - **Hint**: percentage = DIVIDE(COUNT(Id where YEAR(CreationDate) = 2011 and Reputation > 1000), COUNT(Id) ) * 100;
  - **Reference**: `SELECT CAST(SUM(CASE WHEN TO_CHAR(CAST(T2.CreaionDate AS TIMESTAMP), 'YYYY') = '2011' AND T1.Reputation > 1000 THEN 1 ELSE 0 END) AS REAL) * 100 / NULLIF(COUNT(T1.Id), 0) FROM users AS T1 INNER JOIN posts AS T2 ON T1.Id = T2.OwnerUserId`
- q694 (codebase_community/moderate) F1=0.00 — EX=0, F1=0.00 | actual=10 / expected=10 rows
  - **Q**: Provide the text of the latest 10 comments to the post with the title 'Analysing wind data with R' and the display name of the user who left it.
  - **Hint**: the latest comment refers to MAX(CreationDate);
  - **Generated**: `SELECT c.text AS comment_text,
       c.userdisplayname AS user_display_name
FROM comments c
JOIN posts p ON c.postid = p.id
WHERE p.title ILIKE 'Analysing wind data with R'
ORDER BY c.creationdate DESC
LIMIT 10;`
  - **Reference**: `SELECT T3.Text, T1.DisplayName FROM users AS T1 INNER JOIN posts AS T2 ON T1.Id = T2.OwnerUserId INNER JOIN comments AS T3 ON T2.Id = T3.PostId WHERE T2.Title = 'Analysing wind data with R' ORDER BY T1.CreationDate DESC NULLS LAST LIMIT 10`
- q701 (codebase_community/challenging) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Among all the posts posted by the most influential user, identify the percentage with a score above 50.
  - **Hint**: The higher reputation the user has the more influence; percentage = DIVIDE(COUNT(stats_posts.Id where Score > 50 and MAX(Reputation))), COUNT(stats_posts.Id where MAX(Reputation));
  - **Generated**: `SELECT CAST(SUM(CASE
                    WHEN p.score > 50 THEN 1
                    ELSE 0
                END) AS NUMERIC) * 100.0 / COUNT(p.id) AS percentage_posts_score_above_50
FROM posts p
WHERE p.owneruserid =
    (SELECT u.id
     FROM users u
     ORDER BY u.reputation DESC
     LIMIT 1);`
  - **Reference**: `SELECT CAST(SUM(CASE WHEN T2.Score > 50 THEN 1 ELSE 0 END) AS REAL) * 100 / NULLIF(COUNT(T1.Id), 0) FROM users AS T1 INNER JOIN posts AS T2 ON T1.Id = T2.OwnerUserId INNER JOIN (SELECT MAX(Reputation) AS max_reputation FROM users) AS T3 ON T1.Reputation = T3.max_reputation`
- q707 (codebase_community/moderate) F1=0.33 — EX=0, F1=0.33 | actual=1 / expected=1 rows
  - **Q**: Among the posts with views ranging from 100 to 150, what is the comment with the highest score?
  - **Hint**: views ranging from 100 to 150 refers to ViewCount BETWEEN 100 and 150; comment with the highest score refers to Text where MAX(Score);
  - **Generated**: `SELECT c.id AS comment_id,
       c.text AS comment_text,
       c.score AS comment_score,
       p.id AS post_id,
       p.viewcount AS post_view_count
FROM comments c
JOIN posts p ON c.postid = p.id
WHERE p.viewcount >= 100
  AND p.viewcount <= 150
ORDER BY c.score DESC
LIMIT 1;`
  - **Reference**: `SELECT Text FROM comments WHERE PostId IN (SELECT Id FROM posts WHERE ViewCount BETWEEN 100 AND 150) ORDER BY Score DESC NULLS LAST LIMIT 1`
- q710 (codebase_community/simple) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: In posts with 1 comment, how many of the comments have 0 score?
  - **Hint**: in posts with 1 comment refers to CommentCount = 1;
  - **Generated**: `SELECT COUNT(c.id) AS zero_score_comment_count
FROM posts p
JOIN comments c ON p.id = c.postid
WHERE p.commentcount = 1
  AND c.score = 0;`
  - **Reference**: `SELECT COUNT(T1.id) FROM comments AS T1 INNER JOIN posts AS T2 ON T1.PostId = T2.Id WHERE T2.CommentCount = 1 AND T2.Score = 0`
- q716 (codebase_community/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Among the comments with scores between 5 to 10, what is the percentage of the users with 0 up votes?
  - **Hint**: percentage = DIVIDE(COUNT(UserId where UpVotes = 0 and Score BETWEEN 5 and 10))*100, (COUNT(UserId where Score BETWEEN 5 and 10));
  - **Generated**: `WITH eligible_comment_users AS
  (SELECT DISTINCT c.userid
   FROM comments c
   WHERE c.score BETWEEN 5 AND 10)
SELECT ROUND((CAST(SUM(CASE
                           WHEN u.upvotes = 0 THEN 1
                           ELSE 0
                       END) AS NUMERIC) * 100.0) / COUNT(ecu.userid), 2)`
  - **Reference**: `SELECT CAST(SUM(CASE WHEN T1.UpVotes = 0 THEN 1 ELSE 0 END) AS REAL) * 100 / NULLIF(COUNT(T1.Id), 0) AS per FROM users AS T1 INNER JOIN comments AS T2 ON T1.Id = T2.UserId WHERE T2.Score BETWEEN 5 AND 10`
- q340 (card_games/simple) F1=0.40 — EX=0, F1=0.40 | actual=25061 / expected=25061 rows
  - **Q**: Which are the cards that have incredibly powerful foils.
  - **Hint**: incredibly poweful foils refers to cardKingdomFoilId is not null AND cardKingdomId is not null
  - **Generated**: `SELECT c.id AS card_id,
       c.name AS card_name,
       c.cardkingdomfoilid AS card_kingdom_foil_id,
       c.cardkingdomid AS card_kingdom_id
FROM cards AS c
WHERE c.cardkingdomfoilid IS NOT NULL
  AND c.cardkingdomid IS NOT NULL;`
  - **Reference**: `SELECT id FROM cards WHERE NOT cardKingdomFoilId IS NULL AND NOT cardKingdomId IS NULL`
- q341 (card_games/simple) F1=0.02 — EX=0, F1=0.02 | actual=72 / expected=67 rows
  - **Q**: What are the borderless cards available without powerful foils?
  - **Hint**: borderless' refers to borderColor; poweful foils refers to cardKingdomFoilId paired with cardKingdomId AND cardKingdomId is not null
  - **Generated**: `SELECT id AS card_id,
       name AS card_name,
       artist AS card_artist,
       asciiname AS card_asciiname,
       availability AS card_availability,
       bordercolor AS card_border_color,
       cardkingdomfoilid AS card_kingdom_foil_id,
       cardkingdomid AS card_kingdom_id,
       color`
  - **Reference**: `SELECT id FROM cards WHERE borderColor = 'borderless' AND (cardKingdomId IS NULL OR cardKingdomId IS NULL)`
- q344 (card_games/moderate) F1=0.00 — EX=0, F1=0.00 | actual=5 / expected=5 rows
  - **Q**: List all the mythic rarity print cards banned in gladiator format.
  - **Hint**: mythic rarity printing refers to rarity = 'mythic'; card banned refers to status = 'Banned'; in gladiator format refers to format = 'gladiator';
  - **Generated**: `SELECT c.name AS card_name
FROM cards AS c
JOIN legalities AS l ON c.uuid = l.uuid
WHERE c.rarity ILIKE 'mythic'
  AND l.format ILIKE 'gladiator'
  AND l.status ILIKE 'banned';`
  - **Reference**: `SELECT DISTINCT T1.id FROM cards AS T1 INNER JOIN legalities AS T2 ON T1.uuid = T2.uuid WHERE T2.format = 'gladiator' AND T2.status = 'Banned' AND T1.rarity = 'mythic'`
- q345 (card_games/moderate) F1=0.00 — EX=0, F1=0.00 | actual=5465 / expected=3 rows
  - **Q**: For artifact type of cards that do not have multiple faces on the same card, state its legalities status for vintage play format.
  - **Hint**: Artifact type of cards refers to types = 'Artifact'; card does not have multiple faces on the same card refers to side is NULL'; vintage play format refers to format = 'vintage';
  - **Generated**: `SELECT c.name AS card_name,
       l.status AS vintage_legality_status
FROM cards c
JOIN legalities l ON c.uuid = l.uuid
WHERE c.type ILIKE '%Artifact%'
  AND c.layout NOT IN ('split',
                       'flip',
                       'transform',
                       'double-faced',
         `
  - **Reference**: `SELECT DISTINCT T2.status FROM cards AS T1 INNER JOIN legalities AS T2 ON T1.uuid = T2.uuid WHERE T1.type = 'Artifact' AND T2.format = 'vintage' AND T1.side IS NULL`
- q347 (card_games/moderate) F1=0.00 — EX=0, F1=0.00 | actual=0 / expected=23 rows
  - **Q**: Find all cards illustrated by Stephen Daniel and describe the text of the ruling of these cards. State if these cards have missing or degraded properties and values.
  - **Hint**: cards have missing or degraded properties and value refers to hasContentWarning = 1; 'Stephen Daniele' is artist; Find all cards refers to return card id
  - **Generated**: `SELECT c.id AS card_id,
       r.text AS ruling_text,
       c.hascontentwarning AS has_content_warning
FROM cards AS c
JOIN rulings AS r ON c.uuid = r.uuid
WHERE c.artist ILIKE 'Stephen Daniele'
  AND c.hascontentwarning = 1;`
  - **Reference**: `SELECT T1.id, T2.text, T1.hasContentWarning FROM cards AS T1 INNER JOIN rulings AS T2 ON T1.uuid = T2.uuid WHERE T1.artist = 'Stephen Daniele'`
- q349 (card_games/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Name the card and artist with the most ruling information. Also state if the card is a promotional printing.
  - **Hint**: with the most ruling information refers to Max(count(rulings.uuid)); the card is the promotional printing refers to isPromo = 1;
  - **Generated**: `SELECT c.name AS card_name,
       c.artist AS artist_name,
       CASE
           WHEN c.ispromo = 1 THEN TRUE
           ELSE FALSE
       END AS is_promotional_printing,
       COUNT(r.uuid) AS ruling_count
FROM rulings AS r
JOIN cards AS c ON r.uuid = c.uuid
GROUP BY c.name,
         c.artist,
 `
  - **Reference**: `SELECT T1.name, T1.artist, T1.isPromo FROM cards AS T1 INNER JOIN rulings AS T2 ON T1.uuid = T2.uuid WHERE T1.isPromo = 1 AND T1.artist = (SELECT artist FROM cards WHERE isPromo = 1 GROUP BY artist HAVING COUNT(DISTINCT uuid) = (SELECT MAX(count_uuid) FROM (SELECT COUNT(DISTINCT uuid) AS count_uuid `
- q352 (card_games/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Calculate the percentage of the cards availabe in Chinese Simplified.
  - **Hint**: Chinese Simplified' is the language; percentage = Divide(Sum(id where language = 'Chinese Simplified'), Count(id)) *100
  - **Generated**: `SELECT ROUND((COUNT(DISTINCT CASE
                                 WHEN st.language ILIKE 'Chinese Simplified' THEN c.id
                                 ELSE NULL
                             END) * 100.0) / COUNT(DISTINCT c.id), 2) AS chinese_simplified_cards_percentage
FROM cards c
LEFT JOIN set_`
  - **Reference**: `SELECT CAST(SUM(CASE WHEN T2.language = 'Chinese Simplified' THEN 1 ELSE 0 END) AS REAL) * 100 / NULLIF(COUNT(T1.id), 0) FROM cards AS T1 INNER JOIN foreign_data AS T2 ON T1.uuid = T2.uuid`
- q366 (card_games/simple) F1=0.00 — no SQL generated
  - **Q**: What is the rule of playing card "Benalish Knight"?
  - **Hint**: Benalish Knight' is the name of card; rule of playing card refers to format;
  - **Reference**: `SELECT T2.format FROM cards AS T1 INNER JOIN legalities AS T2 ON T1.uuid = T2.uuid WHERE T1.name = 'Benalish Knight'`
- q368 (card_games/simple) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What is the percentage of borderless cards?
  - **Hint**: borderless card refers to borderColor = 'borderless'; percentage = Divide(Count (id) where borderColor = 'borderless', Count(id)) *100
  - **Generated**: `SELECT ROUND(CAST(SUM(CASE
                          WHEN c.bordercolor ILIKE 'borderless' THEN 1
                          ELSE 0
                      END) AS NUMERIC) * 100 / COUNT(c.id), 2) AS borderless_cards_percentage
FROM cards c;`
  - **Reference**: `SELECT CAST(SUM(CASE WHEN borderColor = 'borderless' THEN 1 ELSE 0 END) AS REAL) * 100 / NULLIF(COUNT(id), 0) FROM cards`
- q371 (card_games/challenging) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What is the percentage of cards whose language is French among the Story Spotlight cards?
  - **Hint**: Story Spotlight card refers to isStorySpotlight = 1; French is the language; Percentage = Divide(Count(id) where language = 'French' and isStorySpotlight = 1, Count(id) where isStorySpotlight = 1)*100
  - **Generated**: `SELECT ROUND((COUNT(DISTINCT CASE
                                 WHEN fd.language ILIKE 'French' THEN c.uuid
                                 ELSE NULL
                             END) * 100.0) / COUNT(DISTINCT c.uuid), 2) AS french_story_spotlight_cards_pct
FROM cards AS c
LEFT JOIN foreign_data`
  - **Reference**: `SELECT CAST(SUM(CASE WHEN T2.language = 'French' THEN 1 ELSE 0 END) AS REAL) * 100 / NULLIF(COUNT(T1.id), 0) FROM cards AS T1 INNER JOIN foreign_data AS T2 ON T1.uuid = T2.uuid WHERE T1.isStorySpotlight = 1`
- q383 (card_games/simple) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: How many of the banned cards are white border?
  - **Hint**: banned card refers to status = 'Banned'; white border refers to borderColor = 'white';
  - **Generated**: `SELECT COUNT(DISTINCT c.id) AS white_border_banned_card_count
FROM cards c
JOIN legalities l ON c.uuid = l.uuid
WHERE l.status ILIKE 'Banned'
  AND c.bordercolor ILIKE 'white';`
  - **Reference**: `SELECT COUNT(T1.id) FROM cards AS T1 INNER JOIN legalities AS T2 ON T1.uuid = T2.uuid WHERE T2.status = 'Banned' AND T1.borderColor = 'white'`
- q391 (card_games/moderate) F1=0.00 — no SQL generated
  - **Q**: Among the Artifact cards, which are black color and comes with foreign languague translation?
  - **Hint**: Artifact card refers to originalType = 'Artifact'; black color refers to colors = 'B'; foreign language refers to language in foreign_data
  - **Reference**: `SELECT DISTINCT T1.name FROM cards AS T1 INNER JOIN foreign_data AS T2 ON T1.uuid = T2.uuid WHERE T1.originalType = 'Artifact' AND T1.colors = 'B'`
- q402 (card_games/moderate) F1=0.00 — EX=0, F1=0.00 | actual=104 / expected=1 rows
  - **Q**: What is the percentage of Story Spotlight cards that do not have a text box? List them by their ID.
  - **Hint**: Story Spotlight cards that do not have a text box refers to isStorylight = 1 and isTextless = 0; Percentage = DIVIDE(SUM(count(id) where isStorySpotlight = 1 AND isTextless = 0 ), SUM(count(id))) * 10
  - **Generated**: `WITH card_counts AS
  (SELECT SUM(CASE
                  WHEN c.isstoryspotlight = 1
                       AND c.istextless = 0 THEN 1
                  ELSE 0
              END) AS cards_no_textbox_count,
          NULLIF(SUM(CASE
                         WHEN c.isstoryspotlight = 1 THEN 1
       `
  - **Reference**: `SELECT CAST(SUM(CASE WHEN isTextless = 0 AND isStorySpotlight = 1 THEN 1 ELSE 0 END) AS REAL) * 100 / NULLIF(COUNT(id), 0) FROM cards`
- q408 (card_games/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: How many unknown power cards contain info about the triggered ability
  - **Hint**: unknown power cards refers to power is null or power = '*';contain info about the triggered ability refers to text contains 'triggered ability'
  - **Generated**: `SELECT COUNT(c.id) AS card_count
FROM cards AS c
WHERE (c.power IS NULL
       OR c.power = '*')
  AND c.text ILIKE '%triggered ability%';`
  - **Reference**: `SELECT Count(DISTINCT T1.id) FROM cards AS T1 INNER JOIN rulings AS T2 ON T1.uuid = T2.uuid WHERE (T1.power IS NULL OR T1.power = '*') AND T2.text LIKE '%triggered ability%'`
- q412 (card_games/moderate) F1=0.00 — EX=0, F1=0.00 | actual=0 / expected=50 rows
  - **Q**: What is the foreign name of the card in French of type Creature, normal layout and black border color, by artist Matthew D. Wilson?
  - **Hint**: in French refers to language = 'French'; black border color refers to borderColor = 'black'
  - **Generated**: `SELECT fd.name AS foreign_card_name
FROM cards c
JOIN foreign_data fd ON c.uuid = fd.uuid
WHERE c.type ILIKE 'Creature'
  AND c.layout ILIKE 'normal'
  AND c.bordercolor ILIKE 'black'
  AND c.artist ILIKE 'Matthew D. Wilson'
  AND fd.language ILIKE 'French';`
  - **Reference**: `SELECT name FROM foreign_data WHERE uuid IN (SELECT uuid FROM cards WHERE types = 'Creature' AND layout = 'normal' AND borderColor = 'black' AND artist = 'Matthew D. Wilson') AND language = 'French'`
- q416 (card_games/challenging) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What percentage of cards without power are in French?
  - **Hint**: in French refers to language = 'French'; cards without power refers to power IS NULL OR power = '*'; percentage = DIVIDE(COUNT(language = 'French' and power is NULL or power = '*'), COUNT( power is NU
  - **Generated**: `SELECT CAST(SUM(CASE
                    WHEN fd.language ILIKE 'French' THEN 1
                    ELSE 0
                END) AS NUMERIC) * 100 / COUNT(c.uuid) AS french_cards_without_power_pct
FROM cards c
JOIN foreign_data fd ON c.uuid = fd.uuid
WHERE (c.power IS NULL
       OR c.power = '');`
  - **Reference**: `SELECT CAST(SUM(CASE WHEN T2.language = 'French' THEN 1 ELSE 0 END) AS REAL) * 100 / NULLIF(COUNT(T1.id), 0) FROM cards AS T1 INNER JOIN foreign_data AS T2 ON T1.uuid = T2.uuid WHERE T1.power IS NULL OR T1.power = '*'`
- q424 (card_games/simple) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What proportion of cards do not have a text box with a normal layout?
  - **Hint**: do not have a text box refers to isTextless = 1; proportion refers to DIVIDE(COUNT(Textless = 1 and layout = 'normal'),COUNT(Textless))*100
  - **Generated**: `SELECT ROUND(CAST(SUM(CASE
                          WHEN NOT ((c.text IS NOT NULL
                                     AND c.text != '')
                                    AND c.layout ILIKE 'normal') THEN 1
                          ELSE 0
                      END) AS NUMERIC) * 100.0 / COUNT(c.`
  - **Reference**: `SELECT CAST(SUM(CASE WHEN isTextless = 1 AND layout = 'normal' THEN 1 ELSE 0 END) AS REAL) * 100 / NULLIF(COUNT(*), 0) FROM cards`
- q427 (card_games/moderate) F1=0.00 — EX=0, F1=0.00 | actual=0 / expected=10 rows
  - **Q**: What languages are available in the set known as Archenemy on the magic card market and having the code ARC?
  - **Hint**: known as Archenemy refers to mcmName = 'Archenemy'; having the code ARC refers to setCode = 'ARC'
  - **Generated**: `SELECT DISTINCT fd.language AS available_language
FROM
SETS s
JOIN cards c ON s.code = c.setcode
JOIN foreign_data fd ON c.uuid = fd.uuid
WHERE s.mcmname ILIKE 'Archenemy'
  AND s.code ILIKE 'ARC';`
  - **Reference**: `SELECT T2.language FROM sets AS T1 INNER JOIN set_translations AS T2 ON T1.code = T2.setCode WHERE T1.mcmName = 'Archenemy' AND T2.setCode = 'ARC'`
- q440 (card_games/simple) F1=0.00 — EX=0, F1=0.00 | actual=0 / expected=1 rows
  - **Q**: Which foreign language used by "A Pedra Fellwar"?
  - **Hint**: "A Pedra Fellwar" refers to name = 'A Pedra Fellwar'
  - **Generated**: `SELECT DISTINCT fd.language AS foreign_language
FROM cards c
JOIN foreign_data fd ON c.uuid = fd.uuid
WHERE c.name ILIKE 'A Pedra Fellwar';`
  - **Reference**: `SELECT DISTINCT language FROM foreign_data WHERE name = 'A Pedra Fellwar'`
- q459 (card_games/moderate) F1=0.67 — EX=0, F1=0.67 | actual=1 / expected=1 rows
  - **Q**: Which card costs more converted mana, "Serra Angel" or "Shrine Keeper"?
  - **Hint**: "Serra Angel" refers to name = 'Serra Angel'; "Shrine Keeper" refers to name = 'Shrine Keeper'; card costs more converted mana when the value of convertedManaCost is greater
  - **Generated**: `SELECT c.name AS card_name,
       c.convertedmanacost AS converted_mana_cost
FROM cards c
WHERE c.name ILIKE 'Serra Angel'
  OR c.name ILIKE 'Shrine Keeper'
ORDER BY c.convertedmanacost DESC
LIMIT 1;`
  - **Reference**: `SELECT name FROM cards WHERE name IN ('Serra Angel', 'Shrine Keeper') ORDER BY convertedManaCost DESC NULLS LAST LIMIT 1`
- q465 (card_games/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: For the set of cards with "Ancestor's Chosen" in it, is there a Korean version of it?
  - **Hint**: set of cards with "Ancestor''s Chosen" in it refers to name = 'Ancestor''s Chosen'; Korean version refers to language = 'Korean'
  - **Generated**: `SELECT CASE
           WHEN EXISTS
                  (SELECT 1
                   FROM cards c
                   JOIN foreign_data fd ON c.uuid = fd.uuid
                   WHERE c.name ILIKE 'Ancestor''s Chosen'
                     AND fd.language ILIKE 'Korean') THEN TRUE
           ELSE FALSE
 `
  - **Reference**: `SELECT CASE WHEN SUM(CASE WHEN T2.language = 'Korean' AND NOT T2.translation IS NULL THEN 1 ELSE 0 END) > 0 THEN 'YES' ELSE 'NO' END FROM cards AS T1 INNER JOIN set_translations AS T2 ON T2.setCode = T1.setCode WHERE T1.name = 'Ancestor''s Chosen'`
- q466 (card_games/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Among the cards in the set "Hauptset Zehnte Edition", how many of them are designed by Adam Rex?
  - **Hint**: card set "Hauptset Zehnte Edition" refers to translation = 'Hauptset Zehnte Edition'; designed by Adam refers to artist = 'Adam Rex'
  - **Generated**: `SELECT COUNT(c.id) AS card_count
FROM cards c
JOIN
SETS s ON c.setcode = s.code
WHERE s.name ILIKE 'Hauptset Zehnte Edition'
  AND c.artist ILIKE 'Adam Rex';`
  - **Reference**: `SELECT COUNT(T1.id) FROM cards AS T1 INNER JOIN set_translations AS T2 ON T2.setCode = T1.setCode WHERE T2.translation = 'Hauptset Zehnte Edition' AND T1.artist = 'Adam Rex'`
- q469 (card_games/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=15 rows
  - **Q**: Did the set of cards with "Angel of Mercy" appear on Magic: The Gathering Online?
  - **Hint**: card set "Angel of Mercy" refers to name = 'Angel of Mercy'; appear on Magic: The Gathering Online refers to mtgoCode is NOT NULL and vice versa
  - **Generated**: `SELECT EXISTS
  (SELECT 1
   FROM cards c
   WHERE c.name ILIKE 'Angel of Mercy'
     AND c.availability ILIKE '%mtgo%') AS is_available_on_mtgo;`
  - **Reference**: `SELECT CASE WHEN NOT T2.mtgoCode IS NULL THEN 'YES' ELSE 'NO' END FROM cards AS T1 INNER JOIN sets AS T2 ON T2.code = T1.setCode WHERE T1.name = 'Angel of Mercy'`
- q472 (card_games/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Among the sets in the block "Ice Age", how many of them have an Italian translation?
  - **Hint**: sets in the block "Ice Age" refers to block = 'Ice Age'; Italian translation refers to language = 'Italian' and translation is not null
  - **Generated**: `SELECT COUNT(DISTINCT s.code) AS italian_translated_set_count
FROM
SETS s
JOIN set_translations st ON s.code = st.setcode
WHERE s.block ILIKE 'Ice Age'
  AND st.language ILIKE 'Italian';`
  - **Reference**: `SELECT COUNT(DISTINCT T1.id) FROM sets AS T1 INNER JOIN set_translations AS T2 ON T2.setCode = T1.code WHERE T1.block = 'Ice Age' AND T2.language = 'Italian' AND NOT T2.translation IS NULL`
- q473 (card_games/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=5 rows
  - **Q**: Is the set of cards with Adarkar Valkyrie only available outside the United States?
  - **Hint**: card set Adarkar Valkyrie refers to name = 'Adarkar Valkyrie'; isForeignOnly = 1 means only available outside the United States;
  - **Generated**: `SELECT CASE
           WHEN NOT EXISTS
                  (SELECT 1
                   FROM cards c
                   JOIN
                   SETS s ON c.setcode = s.code
                   WHERE c.name ILIKE 'Adarkar Valkyrie'
                     AND s.isforeignonly = 0) THEN TRUE
           ELSE `
  - **Reference**: `SELECT CASE WHEN isForeignOnly = 1 THEN 'YES' ELSE 'NO' END FROM cards AS T1 INNER JOIN sets AS T2 ON T2.code = T1.setCode WHERE T1.name = 'Adarkar Valkyrie'`
- q479 (card_games/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Among the cards with converted mana cost higher than 5 in the set Coldsnap, how many of them have unknown power?
  - **Hint**: card set Coldsnap refers to name = 'Coldsnap'; converted mana cost higher than 5 refers to convertedManaCost > 5; unknown power refers to power = '*' or T1.power is null
  - **Generated**: `SELECT COUNT(c.id) AS unknown_power_card_count
FROM cards c
JOIN
SETS s ON c.setcode = s.code
WHERE s.name ILIKE 'Coldsnap'
  AND c.convertedmanacost > 5
  AND (c.power IS NULL
       OR c.power = '');`
  - **Reference**: `SELECT SUM(CASE WHEN T1.power = '*' OR T1.power IS NULL THEN 1 ELSE 0 END) FROM cards AS T1 INNER JOIN sets AS T2 ON T2.code = T1.setCode WHERE T2.name = 'Coldsnap' AND T1.convertedManaCost > 5`
- q483 (card_games/moderate) F1=0.00 — EX=0, F1=0.00 | actual=185 / expected=149 rows
  - **Q**: Please list the Italian text ruling of all the cards in the set Coldsnap.
  - **Hint**: card set Coldsnap refers to name = 'Coldsnap'; Italian refers to language = 'Italian'
  - **Generated**: `SELECT fd.name AS card_name_italian,
       fd.text AS card_text_italian,
       r.text AS ruling_text,
       r.date AS ruling_date
FROM cards AS c
JOIN
SETS AS s ON c.setcode = s.code
JOIN foreign_data AS fd ON c.uuid = fd.uuid
JOIN rulings AS r ON c.uuid = r.uuid
WHERE s.name ILIKE 'Coldsnap'
  A`
  - **Reference**: `SELECT DISTINCT T1.text FROM foreign_data AS T1 INNER JOIN cards AS T2 ON T2.uuid = T1.uuid INNER JOIN sets AS T3 ON T3.code = T2.setCode WHERE T3.name = 'Coldsnap' AND T1.language = 'Italian'`
- q484 (card_games/moderate) F1=0.00 — EX=0, F1=0.00 | actual=12 / expected=155 rows
  - **Q**: Please list the Italian names of the cards in the set Coldsnap with the highest converted mana cost.
  - **Hint**: card set Coldsnap refers to name = 'Coldsnap'; Italian refers to language = 'Italian'; highest converted mana cost refers to MAX(convertedManaCost)
  - **Generated**: `SELECT fd.name AS italian_card_name
FROM cards c
JOIN foreign_data fd ON c.uuid = fd.uuid
WHERE c.setcode =
    (SELECT s.code
     FROM
     SETS s
     WHERE s.name ILIKE 'Coldsnap')
  AND fd.language ILIKE 'Italian'
  AND c.convertedmanacost =
    (SELECT MAX(c2.convertedmanacost)
     FROM cards`
  - **Reference**: `SELECT T2.name FROM foreign_data AS T1 INNER JOIN cards AS T2 ON T2.uuid = T1.uuid INNER JOIN sets AS T3 ON T3.code = T2.setCode WHERE T3.name = 'Coldsnap' AND T1.language = 'Italian' ORDER BY T2.convertedManaCost DESC NULLS LAST`
- q486 (card_games/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What is the percentage of the cards with a converted mana cost of 7 in the set Coldsnap?
  - **Hint**: converted mana cost of 7 refers to convertedManaCost = 7; card set Coldsnap refers to name = 'Coldsnap'; percentage = DIVIDE(SUM(convertedManaCost = 7), SUM(convertedManaCost))*100
  - **Generated**: `SELECT ROUND((CAST(SUM(CASE
                           WHEN c.convertedmanacost = 7 THEN 1
                           ELSE 0
                       END) AS NUMERIC) * 100.0) / COUNT(c.id), 2) AS percentage_cards_cmc_7
FROM cards c
JOIN
SETS s ON c.setcode = s.code
WHERE s.name ILIKE 'Coldsnap';`
  - **Reference**: `SELECT CAST(SUM(CASE WHEN T1.convertedManaCost = 7 THEN 1 ELSE 0 END) AS REAL) * 100 / NULLIF(COUNT(T1.id), 0) FROM cards AS T1 INNER JOIN sets AS T2 ON T2.code = T1.setCode WHERE T2.name = 'Coldsnap'`
- q529 (card_games/moderate) F1=0.00 — EX=0, F1=0.00 | actual=0 / expected=121 rows
  - **Q**: Find and list the names of sets which doesn't have Japanese translation but have Korean translation.
  - **Hint**: names of sets refers to name; doesn't have Japanese translation refers to language not like '%Japanese%'; have Korean translation refers to language = 'Korean'
  - **Generated**: `SELECT s.name AS set_name
FROM
SETS s
WHERE s.code IN
    (SELECT st.setcode
     FROM set_translations st
     WHERE st.language = 'Korean')
  AND s.code NOT IN
    (SELECT st2.setcode
     FROM set_translations st2
     WHERE st2.language = 'Japanese');`
  - **Reference**: `SELECT name FROM sets WHERE code IN (SELECT setCode FROM set_translations WHERE language = 'Korean' AND NOT language LIKE '%Japanese%')`
- q530 (card_games/moderate) F1=0.00 — EX=0, F1=0.00 | actual=0 / expected=83 rows
  - **Q**: List all the frame styles and cards Allen Williams worked on and find any banned cards if there are any.
  - **Hint**: frame styles refers to frameVersion; cards Allen Williams worked on refers to artist = 'Allen Williams'; banned cards refers to status = 'Banned'
  - **Generated**: `SELECT c.frameversion AS card_frame_version,
       c.name AS card_name
FROM cards c
JOIN legalities l ON c.uuid = l.uuid
WHERE c.artist ILIKE 'Allen Williams'
  AND l.status ILIKE 'Banned';`
  - **Reference**: `SELECT DISTINCT T1.frameVersion, T1.name, CASE WHEN T2.status = 'Banned' THEN T1.name ELSE 'NO' END FROM cards AS T1 INNER JOIN legalities AS T2 ON T1.uuid = T2.uuid WHERE T1.artist = 'Allen Williams'`
- q195 (toxicology/simple) F1=0.67 — EX=0, F1=0.67 | actual=1 / expected=1 rows
  - **Q**: What is the most common bond type?
  - **Hint**: most common bond type refers MAX(COUNT(bond_type))
  - **Generated**: `SELECT b.bond_type AS bond_type,
       COUNT(b.bond_type) AS bond_type_count
FROM bond b
GROUP BY b.bond_type
ORDER BY bond_type_count DESC
LIMIT 1;`
  - **Reference**: `SELECT T.bond_type FROM (SELECT bond_type, COUNT(bond_id) FROM bond GROUP BY bond_type ORDER BY COUNT(bond_id) DESC NULLS LAST LIMIT 1) AS T`
- q197 (toxicology/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Calculate the average number of oxygen atoms in single-bonded molecules.
  - **Hint**: single-bonded molecules refers to bond_type = '-' ; average number of oxygen atom = AVG(element = 'o')
  - **Generated**: `SELECT AVG(oxygen_atom_count) AS avg_oxygen_atoms_in_single_bonded_molecules
FROM
  (SELECT sbm.molecule_id,
          COUNT(a.atom_id) AS oxygen_atom_count
   FROM
     (SELECT DISTINCT b.molecule_id
      FROM bond b
      WHERE b.molecule_id NOT IN
          (SELECT b2.molecule_id
           FROM`
  - **Reference**: `SELECT AVG(oxygen_count) FROM (SELECT T1.molecule_id, COUNT(T1.element) AS oxygen_count FROM atom AS T1 INNER JOIN bond AS T2 ON T1.molecule_id = T2.molecule_id WHERE T2.bond_type = '-' AND T1.element = 'o' GROUP BY T1.molecule_id) AS oxygen_counts`
- q198 (toxicology/challenging) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: On average how many carcinogenic molecules are single bonded?
  - **Hint**: carcinogenic molecules refers to label = '+'; single-bonded refers to bond_type = '-'; average = DIVIDE(SUM(bond_type = '-'), COUNT(atom_id))
  - **Generated**: `SELECT AVG(single_bond_count) AS avg_single_bonds_per_carcinogenic_molecule
FROM
  (SELECT m.molecule_id,
          COUNT(b.bond_id) AS single_bond_count
   FROM molecule m
   JOIN bond b ON m.molecule_id = b.molecule_id
   WHERE m.label = '+'
     AND b.bond_type = '-'
   GROUP BY m.molecule_id) AS`
  - **Reference**: `SELECT AVG(single_bond_count) FROM (SELECT T3.molecule_id, COUNT(T1.bond_type) AS single_bond_count FROM bond AS T1 INNER JOIN atom AS T2 ON T1.molecule_id = T2.molecule_id INNER JOIN molecule AS T3 ON T3.molecule_id = T2.molecule_id WHERE T1.bond_type = '-' AND T3.label = '+' GROUP BY T3.molecule_i`
- q201 (toxicology/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What is the percentage of carbon in double-bond molecules?
  - **Hint**: carbon refers to element = 'c'; double-bond molecules refers to bond_type = '='; percentage = DIVIDE(SUM(element = 'c'), COUNT(atom_id))
  - **Generated**: `SELECT (SUM(CASE
                WHEN a.element ILIKE 'c' THEN 1
                ELSE 0
            END)::numeric * 100.0) / COUNT(a.atom_id) AS carbon_percentage
FROM atom a
WHERE a.molecule_id IN
    (SELECT b.molecule_id
     FROM bond b
     WHERE b.bond_type = '=');`
  - **Reference**: `SELECT CAST(COUNT(DISTINCT CASE WHEN T1.element = 'c' THEN T1.atom_id ELSE NULL END) AS REAL) * 100 / NULLIF(COUNT(DISTINCT T1.atom_id), 0) FROM atom AS T1 INNER JOIN bond AS T2 ON T1.molecule_id = T2.molecule_id WHERE T2.bond_type = '='`
- q207 (toxicology/challenging) F1=0.00 — no SQL generated
  - **Q**: What elements are in a double type bond?
  - **Hint**: double type bond refers to bond_type = '=';
  - **Reference**: `SELECT DISTINCT T1.element FROM atom AS T1 INNER JOIN bond AS T2 ON T1.molecule_id = T2.molecule_id INNER JOIN connected AS T3 ON T1.atom_id = T3.atom_id WHERE T2.bond_type = '='`
- q208 (toxicology/moderate) F1=0.67 — EX=0, F1=0.67 | actual=1 / expected=1 rows
  - **Q**: Which type of label is the most numerous in atoms with hydrogen?
  - **Hint**: with hydrogen refers to element = 'h'; label most numerous in atoms refers to MAX(COUNT(label)); 
  - **Generated**: `SELECT m.label AS molecule_label,
       COUNT(m.label) AS label_count
FROM molecule AS m
JOIN
  (SELECT DISTINCT atom.molecule_id
   FROM atom
   WHERE atom.element ILIKE 'H') AS hydrogen_molecules ON m.molecule_id = hydrogen_molecules.molecule_id
GROUP BY m.label
ORDER BY label_count DESC
LIMIT 1;`
  - **Reference**: `SELECT T.label FROM (SELECT T2.label, COUNT(T2.molecule_id) FROM atom AS T1 INNER JOIN molecule AS T2 ON T1.molecule_id = T2.molecule_id WHERE T1.element = 'h' GROUP BY T2.label ORDER BY COUNT(T2.molecule_id) DESC NULLS LAST LIMIT 1) AS t`
- q212 (toxicology/challenging) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Which element is the least numerous in non-carcinogenic molecules?
  - **Hint**: label = '-' means molecules are non-carcinogenic; least numerous refers to MIN(COUNT(element));
  - **Generated**: `SELECT a.element AS least_numerous_element,
       COUNT(a.element) AS element_count
FROM atom a
JOIN molecule m ON a.molecule_id = m.molecule_id
WHERE m.label = '-'
GROUP BY a.element
ORDER BY element_count ASC
LIMIT 1;`
  - **Reference**: `SELECT T.element FROM (SELECT T1.element, COUNT(DISTINCT T1.molecule_id) FROM atom AS T1 INNER JOIN molecule AS T2 ON T1.molecule_id = T2.molecule_id WHERE T2.label = '-' GROUP BY T1.element ORDER BY COUNT(DISTINCT T1.molecule_id) ASC NULLS FIRST LIMIT 1) AS t`
- q215 (toxicology/challenging) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: How many atoms with iodine and with sulfur type elements are there in single bond molecules?
  - **Hint**: with iodine element refer to element = 'i'; with sulfur element refers to element = 's'; single type bond refers to bond_type = '-'; Should consider the distinct atoms when counting;
  - **Generated**: `SELECT COUNT(DISTINCT combined_atoms.atom_id_final) AS distinct_atom_count
FROM
  (SELECT a1.atom_id AS atom_id_final
   FROM atom AS a1
   JOIN connected AS c ON a1.atom_id = c.atom_id
   JOIN bond AS b ON c.bond_id = b.bond_id
   WHERE b.bond_type = '-'
     AND a1.element IN ('i',
               `
  - **Reference**: `SELECT COUNT(DISTINCT CASE WHEN T1.element = 'i' THEN T1.atom_id ELSE NULL END) AS iodine_nums, COUNT(DISTINCT CASE WHEN T1.element = 's' THEN T1.atom_id ELSE NULL END) AS sulfur_nums FROM atom AS T1 INNER JOIN connected AS T2 ON T1.atom_id = T2.atom_id INNER JOIN bond AS T3 ON T2.bond_id = T3.bond_`
- q218 (toxicology/challenging) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What percentage of carcinogenic-type molecules does not contain fluorine?
  - **Hint**: label = '+' mean molecules are carcinogenic; contain fluorine refers to element = 'f'; percentage = DIVIDE(SUM(element = 'f') * 100, COUNT(molecule_id)) where label = '+'; Should consider the distinct
  - **Generated**: `SELECT ROUND(CAST(COUNT(DISTINCT CASE
                                     WHEN NOT EXISTS
                                            (SELECT 1
                                             FROM atom a
                                             WHERE a.molecule_id = m.molecule_id
                 `
  - **Reference**: `SELECT CAST(COUNT(DISTINCT CASE WHEN T1.element <> 'f' THEN T2.molecule_id ELSE NULL END) AS REAL) * 100 / NULLIF(COUNT(DISTINCT T2.molecule_id), 0) FROM atom AS T1 INNER JOIN molecule AS T2 ON T1.molecule_id = T2.molecule_id WHERE T2.label = '+'`
- q219 (toxicology/challenging) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What is the percentage of carcinogenic molecules in triple type bonds?
  - **Hint**: label = '+' mean molecules are carcinogenic; triple bond refers to bond_type = '#'; percentage = DIVIDE(SUM(bond_type = '#') * 100, COUNT(bond_id)) as percent where label = '+'
  - **Generated**: `SELECT ROUND(CAST(SUM(CASE
                          WHEN b.bond_type = '#' THEN 1
                          ELSE 0
                      END) AS NUMERIC) * 100.0 / COUNT(b.bond_id), 2) AS carcinogenic_triple_bond_percentage
FROM bond b
JOIN molecule m ON b.molecule_id = m.molecule_id
WHERE m.label `
  - **Reference**: `SELECT CAST(COUNT(DISTINCT CASE WHEN T2.label = '+' THEN T2.molecule_id ELSE NULL END) AS REAL) * 100 / NULLIF(COUNT(DISTINCT T2.molecule_id), 0) FROM atom AS T1 INNER JOIN molecule AS T2 ON T1.molecule_id = T2.molecule_id INNER JOIN bond AS T3 ON T2.molecule_id = T3.molecule_id WHERE T3.bond_type =`
- q220 (toxicology/challenging) F1=0.00 — no SQL generated
  - **Q**: Please list top three elements of the toxicology of the molecule TR000 in alphabetical order.
  - **Hint**: TR000 is the molecule id;
  - **Reference**: `SELECT DISTINCT T.element FROM atom AS T WHERE T.molecule_id = 'TR000' ORDER BY T.element NULLS FIRST LIMIT 3`
- q231 (toxicology/challenging) F1=0.67 — EX=0, F1=0.67 | actual=1 / expected=1 rows
  - **Q**: Which bond type accounted for the majority of the bonds found in molecule TR010 and state whether or not this molecule is carcinogenic?
  - **Hint**: TR010 is the molecule id; majority of the bond found refers to MAX(COUNT(bond_type)); 
  - **Generated**: `WITH most_frequent_bond AS
  (SELECT b.bond_type,
          COUNT(*) AS bond_type_count
   FROM bond AS b
   WHERE b.molecule_id = 'TR010'
   GROUP BY b.bond_type
   ORDER BY bond_type_count DESC
   LIMIT 1)
SELECT mfb.bond_type AS majority_bond_type,
       CASE
           WHEN m.label = '+' THEN '`
  - **Reference**: `SELECT T.bond_type FROM (SELECT T1.bond_type, COUNT(T1.molecule_id) FROM bond AS T1 WHERE T1.molecule_id = 'TR010' GROUP BY T1.bond_type ORDER BY COUNT(T1.molecule_id) DESC NULLS LAST LIMIT 1) AS T`
- q234 (toxicology/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: How many bonds which involved atom 12 does molecule TR009 have?
  - **Hint**: TR009 is the molecule id;  involved atom 12 refers to atom_id = 'TR009_12' or atom_id2 = 'TR009_12'
  - **Generated**: `SELECT COUNT(DISTINCT c.bond_id) AS bond_count
FROM bond b
JOIN connected c ON b.bond_id = c.bond_id
WHERE b.molecule_id ILIKE 'TR009'
  AND (c.atom_id ILIKE 'TR009_12'
       OR c.atom_id2 ILIKE 'TR009_12');`
  - **Reference**: `SELECT COUNT(T2.bond_id) FROM bond AS T1 INNER JOIN connected AS T2 ON T1.bond_id = T2.bond_id WHERE T1.molecule_id = 'TR009' AND T2.atom_id = T1.molecule_id || '_1' OR T2.atom_id2 = T1.molecule_id || '_2'`
- q236 (toxicology/moderate) F1=0.22 — EX=0, F1=0.22 | actual=2 / expected=2 rows
  - **Q**: What are the bond type and the atoms of the bond ID of TR001_6_9?
  - **Hint**: atoms refer to atom_id or atom_id2
  - **Generated**: `SELECT b.bond_type AS bond_type,
       a1.element AS atom1_element,
       a2.element AS atom2_element
FROM bond b
JOIN connected c ON b.bond_id = c.bond_id
JOIN atom a1 ON c.atom_id = a1.atom_id
JOIN atom a2 ON c.atom_id2 = a2.atom_id
WHERE b.bond_id ILIKE 'TR001_6_9';`
  - **Reference**: `SELECT T1.bond_type, T2.atom_id, T2.atom_id2 FROM bond AS T1 INNER JOIN connected AS T2 ON T1.bond_id = T2.bond_id WHERE T2.bond_id = 'TR001_6_9'`
- q242 (toxicology/moderate) F1=0.00 — EX=0, F1=0.00 | actual=0 / expected=75 rows
  - **Q**: Among all the atoms from 21 to 25, list all the molecules that are carcinogenic.
  - **Hint**: atoms from 21 to 25 refers to SUBSTR(atom_id, 7, 2) between '21' and '25'; label = '+' mean molecules are carcinogenic
  - **Generated**: `SELECT DISTINCT m.molecule_id AS molecule_id
FROM molecule m
JOIN atom a ON m.molecule_id = a.molecule_id
WHERE m.label = '+'
  AND a.atom_id BETWEEN '21' AND '25';`
  - **Reference**: `SELECT DISTINCT T2.molecule_id FROM atom AS T1 INNER JOIN molecule AS T2 ON T1.molecule_id = T2.molecule_id WHERE RIGHT(T1.atom_id, 2) BETWEEN '21' AND '25' AND T2.label = '+'`
- q243 (toxicology/moderate) F1=0.67 — EX=0, F1=0.67 | actual=6 / expected=6 rows
  - **Q**: What are the bonds that have phosphorus and nitrogen as their atom elements?
  - **Hint**: have phosphorus as atom elements refers to element = 'p'; have nitrogen as atom elements refers to element = 'n'
  - **Generated**: `SELECT DISTINCT b.bond_id AS bond_id,
                b.bond_type AS bond_type
FROM bond AS b
JOIN connected AS c ON b.bond_id = c.bond_id
JOIN atom AS a1 ON c.atom_id = a1.atom_id
JOIN atom AS a2 ON c.atom_id2 = a2.atom_id
WHERE (a1.element ILIKE 'P'
       AND a2.element ILIKE 'N')
  OR (a1.elemen`
  - **Reference**: `SELECT T2.bond_id FROM atom AS T1 INNER JOIN connected AS T2 ON T1.atom_id = T2.atom_id WHERE T2.bond_id IN (SELECT T3.bond_id FROM connected AS T3 INNER JOIN atom AS T4 ON T3.atom_id = T4.atom_id WHERE T4.element = 'p') AND T1.element = 'n'`
- q245 (toxicology/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What is the average number of bonds the atoms with the element iodine have?
  - **Hint**: atoms with the element iodine refers to element = 'i'; average = DIVIDE(COUND(bond_id), COUNT(atom_id)) where element = 'i'
  - **Generated**: `SELECT AVG(bond_counts.bond_count) AS avg_bonds_per_iodine_atom
FROM
  (SELECT a.atom_id,
          COUNT(c.bond_id) AS bond_count
   FROM atom a
   LEFT JOIN connected c ON a.atom_id = c.atom_id
   OR a.atom_id = c.atom_id2
   WHERE a.element ILIKE 'iodine'
   GROUP BY a.atom_id) AS bond_counts;`
  - **Reference**: `SELECT CAST(COUNT(T2.bond_id) AS REAL) / NULLIF(COUNT(T1.atom_id), 0) FROM atom AS T1 INNER JOIN connected AS T2 ON T1.atom_id = T2.atom_id WHERE T1.element = 'i'`
- q247 (toxicology/challenging) F1=0.25 — EX=0, F1=0.25 | actual=5 / expected=3 rows
  - **Q**: List all the elements of atoms that can not bond with any other atoms.
  - **Hint**:  atoms cannot bond with other atoms means atom_id NOT in connected table;
  - **Generated**: `SELECT DISTINCT a.element AS element_name
FROM atom AS a
WHERE a.atom_id NOT IN
    (SELECT c.atom_id
     FROM connected AS c)
  AND a.atom_id NOT IN
    (SELECT c2.atom_id2
     FROM connected AS c2);`
  - **Reference**: `SELECT DISTINCT T.element FROM atom AS T WHERE NOT T.element IN (SELECT DISTINCT T1.element FROM atom AS T1 INNER JOIN connected AS T2 ON T1.atom_id = T2.atom_id)`
- q248 (toxicology/simple) F1=0.25 — EX=0, F1=0.25 | actual=4 / expected=4 rows
  - **Q**: What are the atoms of the triple bond with the molecule "TR041"?
  - **Hint**: TR041 is the molecule id; triple bond refers to bond_type = '#';
  - **Generated**: `SELECT a1.atom_id AS atom_id,
       a1.element AS atom_element
FROM molecule AS m
JOIN bond AS b ON m.molecule_id = b.molecule_id
JOIN connected AS c ON b.bond_id = c.bond_id
JOIN atom AS a1 ON c.atom_id = a1.atom_id
WHERE m.molecule_id ILIKE 'TR041'
  AND b.bond_type = '#'
UNION
SELECT a2.atom_id `
  - **Reference**: `SELECT T2.atom_id, T2.atom_id2 FROM atom AS T1 INNER JOIN connected AS T2 ON T1.atom_id = T2.atom_id INNER JOIN bond AS T3 ON T2.bond_id = T3.bond_id WHERE T3.bond_type = '#' AND T3.molecule_id = 'TR041'`
- q249 (toxicology/challenging) F1=0.00 — EX=0, F1=0.00 | actual=0 / expected=2 rows
  - **Q**: What are the elements of the atoms of TR144_8_19?
  - **Hint**: TR144_8_19 is the bond id; 
  - **Generated**: `SELECT a.element AS atom_element
FROM atom a
WHERE a.molecule_id ILIKE 'TR144_8_19';`
  - **Reference**: `SELECT T2.element FROM connected AS T1 INNER JOIN atom AS T2 ON T1.atom_id = T2.atom_id WHERE T1.bond_id = 'TR144_8_19'`
- q253 (toxicology/challenging) F1=0.00 — no SQL generated
  - **Q**: List the elements of all the triple bonds.
  - **Hint**: triple bond refers to bond_type = '#';
  - **Reference**: `SELECT DISTINCT T3.element FROM bond AS T1 INNER JOIN connected AS T2 ON T1.bond_id = T2.bond_id INNER JOIN atom AS T3 ON T2.atom_id = T3.atom_id WHERE T1.bond_type = '#'`
- q263 (toxicology/challenging) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What is the composition of element chlorine in percentage among the single bond molecules?
  - **Hint**: element chlorine refers to element = 'cl'; single bond refers to bond_type = '-'; percentage = DIVIDE(SUM(element = 'cl'), COUNT(atom_id)) as percent where bond_type = '-'
  - **Generated**: `SELECT ROUND(CAST(SUM(CASE
                          WHEN a.element ILIKE 'cl' THEN 1
                          ELSE 0
                      END) AS NUMERIC) * 100 / COUNT(a.atom_id), 2) AS chlorine_percentage
FROM atom a
JOIN bond b ON a.molecule_id = b.molecule_id
WHERE b.bond_type = '-';`
  - **Reference**: `SELECT CAST(COUNT(CASE WHEN T.element = 'cl' THEN T.atom_id ELSE NULL END) AS REAL) * 100 / NULLIF(COUNT(T.atom_id), 0) FROM (SELECT T1.atom_id, T1.element FROM atom AS T1 INNER JOIN molecule AS T2 ON T1.molecule_id = T2.molecule_id INNER JOIN bond AS T3 ON T2.molecule_id = T3.molecule_id WHERE T3.b`
- q268 (toxicology/challenging) F1=0.67 — EX=0, F1=0.67 | actual=2 / expected=2 rows
  - **Q**: What are the elements for bond id TR001_10_11?
  - **Hint**: TR001_10_11 is the bond id;
  - **Generated**: `SELECT DISTINCT a1.element AS element_1,
                a2.element AS element_2
FROM bond b
JOIN connected c ON b.bond_id = c.bond_id
JOIN atom a1 ON c.atom_id = a1.atom_id
JOIN atom a2 ON c.atom_id2 = a2.atom_id
WHERE b.bond_id ILIKE 'TR001_10_11';`
  - **Reference**: `SELECT T2.element FROM connected AS T1 INNER JOIN atom AS T2 ON T1.atom_id = T2.atom_id WHERE T1.bond_id = 'TR001_10_11'`
- q273 (toxicology/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What is the percentage of element chlorine in carcinogenic molecules?
  - **Hint**: chlorine refers to element = 'cl'; label = '+' mean molecules are carcinogenic; percentage = DIVIDE(SUM(element = 'pb'); COUNT(molecule_id)) as percentage where label = '+'
  - **Generated**: `SELECT (SUM(CASE
                WHEN a.element ILIKE 'cl' THEN 1
                ELSE 0
            END)::numeric * 100.0) / NULLIF(COUNT(a.atom_id), 0) AS cl_element_percentage
FROM molecule AS m
JOIN atom AS a ON m.molecule_id = a.molecule_id
WHERE m.label ILIKE '+';`
  - **Reference**: `SELECT CAST(COUNT(CASE WHEN T1.element = 'cl' THEN T1.element ELSE NULL END) AS REAL) * 100 / NULLIF(COUNT(T1.element), 0) FROM atom AS T1 INNER JOIN molecule AS T2 ON T1.molecule_id = T2.molecule_id WHERE T2.label = '+'`
- q281 (toxicology/challenging) F1=0.00 — EX=0, F1=0.00 | actual=9 / expected=8 rows
  - **Q**: Tally the toxicology element of the 4th atom of each molecule that was carcinogenic.
  - **Hint**: label = '+' means molecules are carcinogenic; 4th atom of each molecule refers to substr(atom_id, 7, 1) = '4'; 
  - **Generated**: `SELECT a.element AS toxicology_element,
       COUNT(a.element) AS element_count
FROM atom a
JOIN molecule m ON a.molecule_id = m.molecule_id
WHERE m.label = '+'
  AND SUBSTR(a.atom_id, 7, 1) = '4'
GROUP BY a.element
ORDER BY element_count DESC;`
  - **Reference**: `SELECT DISTINCT T1.element FROM atom AS T1 INNER JOIN molecule AS T2 ON T1.molecule_id = T2.molecule_id WHERE T2.label = '+' AND RIGHT(T1.atom_id, 1) = '4' AND LENGTH(T1.atom_id) = 7`
- q282 (toxicology/challenging) F1=0.50 — EX=0, F1=0.50 | actual=1 / expected=1 rows
  - **Q**: What is the ratio of Hydrogen elements in molecule ID TR006? List the ratio with its label.
  - **Hint**: hydrogen refers to element = 'h'; ratio = DIVIDE(SUM(element = 'h'), count(element)) where molecule_id = 'TR006' ; label = '+' mean molecules are carcinogenic; label = '-' means molecules are non-carc
  - **Generated**: `SELECT m.label AS molecule_label,
       CAST(SUM(CASE
                    WHEN a.element = 'h' THEN 1
                    ELSE 0
                END) AS DECIMAL(10, 4)) / COUNT(a.element) AS hydrogen_ratio
FROM atom AS a
JOIN molecule AS m ON a.molecule_id = m.molecule_id
WHERE a.molecule_id = 'TR0`
  - **Reference**: `WITH SubQuery AS (SELECT DISTINCT T1.atom_id, T1.element, T1.molecule_id, T2.label FROM atom AS T1 INNER JOIN molecule AS T2 ON T1.molecule_id = T2.molecule_id WHERE T2.molecule_id = 'TR006') SELECT CAST(COUNT(CASE WHEN element = 'h' THEN atom_id ELSE NULL END) AS REAL) / NULLIF(COUNT(atom_id), 0) A`
- q327 (toxicology/moderate) F1=0.50 — EX=0, F1=0.50 | actual=186 / expected=186 rows
  - **Q**: Which non-carcinogenic molecules consisted more than 5 atoms?
  - **Hint**: label = '-' means molecules are non-carcinogenic; molecules consisted more than 5 atoms refers to COUNT(molecule_id) > 5
  - **Generated**: `SELECT m.molecule_id AS molecule_id,
       m.label AS molecule_label,
       COUNT(a.atom_id) AS atom_count
FROM molecule m
JOIN atom a ON m.molecule_id = a.molecule_id
WHERE m.label = '-'
GROUP BY m.molecule_id,
         m.label
HAVING COUNT(a.atom_id) > 5;`
  - **Reference**: `SELECT T.molecule_id FROM (SELECT T1.molecule_id, COUNT(T2.atom_id) FROM molecule AS T1 INNER JOIN atom AS T2 ON T1.molecule_id = T2.molecule_id WHERE T1.label = '-' GROUP BY T1.molecule_id HAVING COUNT(T2.atom_id) > 5) AS t`
- q17 (california_schools/simple) F1=0.86 — EX=0, F1=0.86 | actual=58 / expected=58 rows
  - **Q**: Rank schools by their average score in Writing where the score is greater than 499, showing their charter numbers.
  - **Hint**: Valid charter number means the number is not null
  - **Generated**: `SELECT s.school AS school_name,
       s.charternum AS charter_number,
       ss.avgscrwrite AS average_writing_score,
       RANK() OVER (
                    ORDER BY ss.avgscrwrite DESC) AS writing_score_rank
FROM schools AS s
JOIN satscores AS ss ON s.cdscode = ss.cds
WHERE ss.avgscrwrite > 499
`
  - **Reference**: `SELECT CharterNum, AvgScrWrite, RANK() OVER (ORDER BY AvgScrWrite DESC NULLS LAST) AS WritingScoreRank FROM schools AS T1 INNER JOIN satscores AS T2 ON T1.CDSCode = T2.cds WHERE T2.AvgScrWrite > 499 AND NOT CharterNum IS NULL`
- q23 (california_schools/moderate) F1=0.50 — EX=0, F1=0.50 | actual=1239 / expected=1239 rows
  - **Q**: List the names of schools with more than 30 difference in enrollements between K-12 and ages 5-17? Please also give the full street adress of the schools.
  - **Hint**: Diffrence in enrollement = `Enrollment (K-12)` - `Enrollment (Ages 5-17)`
  - **Generated**: `SELECT s.school AS school_name,
       CONCAT_WS(', ', s.street, s.city, s.zip) AS full_street_address
FROM frpm AS f
JOIN schools AS s ON f.cdscode = s.cdscode
WHERE (f."Enrollment (K-12)" - f."Enrollment (Ages 5-17)") > 30;`
  - **Reference**: `SELECT T1.School, T1.Street FROM schools AS T1 INNER JOIN frpm AS T2 ON T1.CDSCode = T2.CDSCode WHERE T2."Enrollment (K-12)" - T2."Enrollment (Ages 5-17)" > 30`
- q24 (california_schools/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1084 / expected=1167 rows
  - **Q**: Give the names of the schools with the percent eligible for free meals in K-12 is more than 0.1 and test takers whose test score is greater than or equal to 1500?
  - **Hint**: Percent eligible for free meals = Free Meal Count (K-12) / Total (Enrollment (K-12)
  - **Generated**: `SELECT DISTINCT s.school AS school_name
FROM schools AS s
JOIN frpm AS f ON s.cdscode = f.cdscode
JOIN satscores AS sat ON s.cdscode = sat.cds
WHERE f."Percent (%) Eligible Free (K-12)" > 0.1
  AND sat.numge1500 >= 1;`
  - **Reference**: `SELECT T2."School Name" FROM satscores AS T1 INNER JOIN frpm AS T2 ON T1.cds = T2.CDSCode WHERE CAST(T2."Free Meal Count (K-12)" AS REAL) / NULLIF(T2."Enrollment (K-12)", 0) > 0.1 AND T1.NumGE1500 > 0`
- q25 (california_schools/moderate) F1=0.06 — EX=0, F1=0.06 | actual=59 / expected=6 rows
  - **Q**: Name schools in Riverside which the average of average math score for SAT is grater than 400, what is the funding type of these schools?
  - **Hint**: Average of average math = sum(average math scores) / count(schools).
  - **Generated**: `SELECT sch.school AS school_name,
       sch.fundingtype AS funding_type
FROM schools sch
JOIN satscores s ON sch.cdscode = s.cds
WHERE sch.county ILIKE 'Riverside'
  AND s.rtype = 'S'
GROUP BY sch.cdscode,
         sch.school,
         sch.fundingtype
HAVING AVG(s.avgscrmath) > 400;`
  - **Reference**: `SELECT T1.sname, T2."Charter Funding Type" FROM satscores AS T1 INNER JOIN frpm AS T2 ON T1.cds = T2.CDSCode WHERE T2."District Name" LIKE 'Riverside%' GROUP BY T1.sname, T2."Charter Funding Type" HAVING CAST(SUM(T1.AvgScrMath) AS REAL) / NULLIF(COUNT(T1.cds), 0) > 400`
- q26 (california_schools/moderate) F1=0.00 — EX=0, F1=0.00 | actual=0 / expected=5 rows
  - **Q**: State the names and full communication address of high schools in Monterey which has more than 800 free or reduced price meals for ages 15-17?
  - **Hint**: Full communication address should include Street, City, State and zip code if any.
  - **Generated**: `SELECT s.school AS school_name,
       CONCAT_WS(', ', s.street, s.city, s.state, s.zip) AS full_communication_address
FROM frpm AS f
JOIN schools AS s ON f.cdscode = s.cdscode
WHERE s.city ILIKE 'Monterey'
  AND s.eilname ILIKE 'High School'
  AND f."FRPM Count (Ages 5-17)" > 800;`
  - **Reference**: `SELECT T1."School Name", T2.Street, T2.City, T2.State, T2.Zip FROM frpm AS T1 INNER JOIN schools AS T2 ON T1.CDSCode = T2.CDSCode WHERE T2.County = 'Monterey' AND T1."Free Meal Count (Ages 5-17)" > 800 AND T1."School Type" = 'High Schools (Public)'`
- q27 (california_schools/moderate) F1=0.02 — EX=0, F1=0.02 | actual=813 / expected=8574 rows
  - **Q**: What is the average score in writing for the schools that were opened after 1991 or closed before 2000? List the school names along with the score. Also, list the communication number of the schools i
  - **Hint**: Communication number refers to phone number.
  - **Generated**: `SELECT s.school AS school_name,
       AVG(ss.avgscrwrite) AS avg_writing_score,
       s.phone AS school_phone_number
FROM schools AS s
JOIN satscores AS ss ON s.cdscode = ss.cds
WHERE EXTRACT(YEAR
              FROM s.opendate) > 1991
  OR EXTRACT(YEAR
             FROM s.closeddate) < 2000
GROUP `
  - **Reference**: `SELECT T2.School, T1.AvgScrWrite, T2.Phone FROM schools AS T2 LEFT JOIN satscores AS T1 ON T2.CDSCode = T1.cds WHERE TO_CHAR(CAST(T2.OpenDate AS TIMESTAMP), 'YYYY') > '1991' OR TO_CHAR(CAST(T2.ClosedDate AS TIMESTAMP), 'YYYY') < '2000'`
- q28 (california_schools/challenging) F1=0.10 — EX=0, F1=0.10 | actual=49 / expected=57 rows
  - **Q**: Consider the average difference between K-12 enrollment and 15-17 enrollment of schools that are locally funded, list the names and DOC type of schools which has a difference above this average.
  - **Hint**: Difference between K-12 enrollment and 15-17 enrollment can be computed by `Enrollment (K-12)` - `Enrollment (Ages 5-17)`
  - **Generated**: `WITH locally_funded_schools_diff AS
  (SELECT f.cdscode,
          f."Enrollment (K-12)" - f."Enrollment (Ages 5-17)" AS enrollment_difference
   FROM frpm AS f
   WHERE f."Charter Funding Type" ILIKE 'Locally funded'),
     avg_enrollment_difference AS
  (SELECT AVG(enrollment_difference) AS averag`
  - **Reference**: `SELECT T2.School, T2.DOC FROM frpm AS T1 INNER JOIN schools AS T2 ON T1.CDSCode = T2.CDSCode WHERE T2.FundingType = 'Locally funded' AND (T1."Enrollment (K-12)" - T1."Enrollment (Ages 5-17)") > (SELECT AVG(T3."Enrollment (K-12)" - T3."Enrollment (Ages 5-17)") FROM frpm AS T3 INNER JOIN schools AS T4`
- q31 (california_schools/moderate) F1=0.00 — EX=0, F1=0.00 | actual=0 / expected=2 rows
  - **Q**: What is the eligible free rate of the 10th and 11th schools with the highest enrolment for students in grades 1 through 12?
  - **Hint**: K-12 refers to students in grades 1 through 12; Eligible free rate for K-12 = `Free Meal Count (K-12)` / `Enrollment (K-12)`
  - **Generated**: `SELECT s.school AS school_name,
       f."Percent (%) Eligible Free (K-12)" AS eligible_free_rate_k12
FROM frpm AS f
JOIN schools AS s ON f.cdscode = s.cdscode
WHERE f."Academic Year" = '2014-2015'
  AND f."Enrollment (K-12)" IS NOT NULL
  AND f."Percent (%) Eligible Free (K-12)" IS NOT NULL
  AND f`
  - **Reference**: `SELECT CAST("Free Meal Count (K-12)" AS REAL) / NULLIF("Enrollment (K-12)", 0) FROM frpm ORDER BY "Enrollment (K-12)" DESC NULLS LAST LIMIT 2 OFFSET 9`
- q32 (california_schools/moderate) F1=0.00 — EX=0, F1=0.00 | actual=5 / expected=5 rows
  - **Q**: What is the eligible free or reduced price meal rate for the top 5 schools in grades 1-12 with the highest free or reduced price meal count of the schools with the ownership code 66?
  - **Hint**: grades 1-12 means K-12; Eligible free or reduced price meal rate for K-12 = `FRPM Count (K-12)` / `Enrollment (K-12)`
  - **Generated**: `SELECT s.school AS school_name,
       CAST((CASE
                 WHEN f."Enrollment (K-12)" > 0 THEN (f."FRPM Count (K-12)" * 100.0) / f."Enrollment (K-12)"
                 ELSE 0.0
             END) AS DECIMAL(10, 2)) AS eligible_frpm_rate_k12
FROM frpm AS f
JOIN schools AS s ON f.cdscode = s.cd`
  - **Reference**: `SELECT CAST(T1."FRPM Count (K-12)" AS REAL) / NULLIF(T1."Enrollment (K-12)", 0) FROM frpm AS T1 INNER JOIN schools AS T2 ON T1.CDSCode = T2.CDSCode WHERE T2.SOC::integer = 66 ORDER BY T1."FRPM Count (K-12)" DESC NULLS LAST LIMIT 5`
- q37 (california_schools/moderate) F1=0.25 — EX=0, F1=0.25 | actual=1 / expected=1 rows
  - **Q**: What is the complete address of the school with the lowest excellence rate? Indicate the Street, City, Zip and State.
  - **Hint**: Execellence Rate = NumGE1500 / NumTstTakr; complete address has Street, City, State, Zip code
  - **Generated**: `SELECT s.street AS school_street,
       s.city AS school_city,
       s.zip AS school_zip,
       s.state AS school_state
FROM satscores ss
JOIN schools s ON ss.cds = s.cdscode
WHERE ss.numtsttakr IS NOT NULL
  AND ss.numtsttakr > 0
  AND ss.numge1500 IS NOT NULL
ORDER BY (CAST(ss.numge1500 AS REAL`
  - **Reference**: `SELECT T2.Street, T2.City, T2.State, T2.Zip FROM satscores AS T1 INNER JOIN schools AS T2 ON T1.cds = T2.CDSCode ORDER BY CAST(T1.NumGE1500 AS REAL) / NULLIF(T1.NumTstTakr, 0) ASC NULLS FIRST LIMIT 1`
- q36 (california_schools/challenging) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Under whose administration is the school with the highest number of students scoring 1500 or more on the SAT? Indicate their full names.
  - **Hint**: full name means first name, last name; There are at most 3 administrators for each school; SAT Scores are greater or equal to 1500 refers to NumGE1500
  - **Generated**: `WITH max_sat_score_school AS
  (SELECT s.cds AS school_cdscode
   FROM satscores AS s
   WHERE s.numge1500 IS NOT NULL
   ORDER BY s.numge1500 DESC
   LIMIT 1)
SELECT TRIM(CONCAT_WS(' ', sch.admfname1, sch.admlname1)) AS administrator_full_name
FROM schools AS sch
JOIN max_sat_score_school AS mss ON`
  - **Reference**: `SELECT T2.AdmFName1, T2.AdmLName1, T2.AdmFName2, T2.AdmLName2, T2.AdmFName3, T2.AdmLName3 FROM satscores AS T1 INNER JOIN schools AS T2 ON T1.cds = T2.CDSCode ORDER BY T1.NumGE1500 DESC NULLS LAST LIMIT 1`
- q41 (california_schools/simple) F1=0.00 — EX=0, F1=0.00 | actual=4 / expected=34 rows
  - **Q**: List the names of virtual schools that are among the top 5 in their respective counties based on average reading scores.
  - **Hint**: Exclusively virtual refers to Virtual = 'F'; respective counties means PARTITION BY County
  - **Generated**: `WITH RankedSchools AS
  (SELECT s.school AS school_name,
          s.county AS county_name,
          ss.avgscrread AS average_reading_score,
          RANK() OVER (PARTITION BY s.county
                       ORDER BY ss.avgscrread DESC) AS county_rank
   FROM schools s
   JOIN satscores ss ON s.cd`
  - **Reference**: `SELECT School FROM (SELECT T2.School, T1.AvgScrRead, RANK() OVER (PARTITION BY T2.County ORDER BY T1.AvgScrRead DESC NULLS LAST) AS rnk FROM satscores AS T1 INNER JOIN schools AS T2 ON T1.cds = T2.CDSCode WHERE T2.Virtual = 'F') AS ranked_schools WHERE rnk <= 5`
- q46 (california_schools/simple) F1=0.40 — EX=0, F1=0.40 | actual=3 / expected=1 rows
  - **Q**: Which state special schools have the highest number of enrollees from grades 1 through 12?
  - **Hint**: State Special Schools refers to DOC = 31; Grades 1 through 12 means K-12
  - **Generated**: `SELECT s.school AS school_name,
       frpm."Enrollment (K-12)" AS k12_enrollment
FROM schools s
JOIN frpm ON s.cdscode = frpm.cdscode
WHERE s.doc = '31'
ORDER BY frpm."Enrollment (K-12)" DESC
LIMIT 100;`
  - **Reference**: `SELECT T2.School FROM frpm AS T1 INNER JOIN schools AS T2 ON T1.CDSCode = T2.CDSCode WHERE T2.DOC = '31' ORDER BY T1."Enrollment (K-12)" DESC LIMIT 1`
- q47 (california_schools/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What is the monthly average number of schools that opened in Alameda County under the jurisdiction of the Elementary School District in 1980?
  - **Hint**: Elementary School District refers to DOC = 52; Monthly average number of schools that opened in 1980 = count(schools that opened in 1980) / 12
  - **Generated**: `SELECT CAST(COUNT(DISTINCT s.cdscode) AS REAL) / 12 AS monthly_avg_schools_opened
FROM schools AS s
WHERE s.county ILIKE 'Alameda County'
  AND s.doc = '52'
  AND EXTRACT(YEAR
              FROM s.opendate) = 1980;`
  - **Reference**: `SELECT CAST(COUNT(School) AS REAL) / NULLIF(12, 0) FROM schools WHERE DOC = '52' AND County = 'Alameda' AND EXTRACT(YEAR FROM OpenDate) = 1980`
- q48 (california_schools/moderate) F1=0.00 — no SQL generated
  - **Q**: What is the ratio of merged Unified School District schools in Orange County to merged Elementary School District schools?
  - **Hint**: Elementary School District refers to DOC = 52; Unified School District refers to DOC = 54.
  - **Reference**: `SELECT CAST(SUM(CASE WHEN DOC::integer = 54 THEN 1 ELSE 0 END) AS REAL) / NULLIF(SUM(CASE WHEN DOC::integer = 52 THEN 1 ELSE 0 END), 0) FROM schools WHERE StatusType = 'Merged' AND County = 'Orange'`
- q50 (california_schools/simple) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What is the postal street address for the school with the 7th highest Math average? Indicate the school's name.
  - **Hint**: Postal street and mailing street are synonyms.
  - **Generated**: `SELECT s.school AS school_name,
       s.mailstreet AS postal_street_address
FROM schools s
JOIN satscores ss ON s.cdscode = ss.cds
WHERE ss.rtype = 'S'
  AND ss.avgscrmath IS NOT NULL
ORDER BY ss.avgscrmath DESC
OFFSET 6
LIMIT 1;`
  - **Reference**: `SELECT T2.MailStreet, T2.School FROM satscores AS T1 INNER JOIN schools AS T2 ON T1.cds = T2.CDSCode ORDER BY T1.AvgScrMath DESC NULLS LAST LIMIT 1 OFFSET 6`
- q72 (california_schools/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=2 rows
  - **Q**: How many students from the ages of 5 to 17 are enrolled at the State Special School school in Fremont for the 2014-2015 academic year?
  - **Hint**: State Special School means EdOpsCode = 'SSS'
  - **Generated**: `SELECT SUM(f."Enrollment (Ages 5-17)") AS total_enrollment_ages_5_17
FROM frpm f
JOIN schools s ON f.cdscode = s.cdscode
WHERE f."Academic Year" = '2014-2015'
  AND s.edopscode ILIKE 'SSS'
  AND s.city ILIKE 'Fremont';`
  - **Reference**: `SELECT T1."Enrollment (Ages 5-17)" FROM frpm AS T1 INNER JOIN schools AS T2 ON T1.CDSCode = T2.CDSCode WHERE T2.EdOpsCode = 'SSS' AND T2.City = 'Fremont' AND T1."Academic Year" = '2014-2015'`
- q77 (california_schools/moderate) F1=0.00 — EX=0, F1=0.00 | actual=0 / expected=2 rows
  - **Q**: Which schools served a grade span of Kindergarten to 9th grade in the county of Los Angeles and what is its Percent (%) Eligible FRPM (Ages 5-17)?
  - **Hint**: Percent (%) Eligible FRPM (Ages 5-17) can be acquired by `FRPM Count (Ages 5-17)` / `Enrollment (Ages 5-17)` * 100
  - **Generated**: `SELECT frpm."School Name" AS school_name,
       frpm."Percent (%) Eligible FRPM (Ages 5-17)" AS percent_eligible_frpm_ages_5_17
FROM frpm
WHERE frpm."Low Grade" = 'K'
  AND frpm."High Grade" = '9'
  AND frpm."County Name" ILIKE 'Los Angeles'
  AND frpm."Academic Year" = '2014-2015';`
  - **Reference**: `SELECT T2.School, T1."FRPM Count (Ages 5-17)" * 100 / NULLIF(T1."Enrollment (Ages 5-17)", 0) FROM frpm AS T1 INNER JOIN schools AS T2 ON T1.CDSCode = T2.CDSCode WHERE T2.County = 'Los Angeles' AND T2.GSserved = 'K-9'`
- q82 (california_schools/simple) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What is the grade span offered in the school with the highest longitude?
  - **Hint**: the highest longitude refers to the school with the maximum absolute longitude value.
  - **Generated**: `SELECT s.gsoffered AS grade_span_offered
FROM schools AS s
ORDER BY s.longitude DESC
LIMIT 1;`
  - **Reference**: `SELECT GSoffered FROM schools ORDER BY ABS(longitude) DESC NULLS LAST LIMIT 1`
- q83 (california_schools/challenging) F1=0.00 — EX=0, F1=0.00 | actual=455 / expected=1 rows
  - **Q**: Of the schools that offers a magnet program serving a grade span of Kindergarten to 8th grade, how many offers Multiple Provision Types? List the number of cities that offers a Kindergarten to 8th gra
  - **Hint**: Kindergarten to 8th grade refers to K-8; 'Offers a magnet program' means Magnet = 1; Multiple Provision Types refers to `NSLP Provision Status` = 'Multiple Provision Types'
  - **Generated**: `WITH magnet_k8_nslp_schools AS
  (SELECT COUNT(DISTINCT s.cdscode) AS magnet_k8_nslp_school_total_count
   FROM schools s
   JOIN frpm f ON s.cdscode = f.cdscode
   WHERE s.magnet = 1
     AND s.gsserved = 'K-8'
     AND f."NSLP Provision Status" = 'Multiple Provision Types'),
     k8_schools_by_cit`
  - **Reference**: `SELECT T2.City, COUNT(T2.CDSCode) FROM frpm AS T1 INNER JOIN schools AS T2 ON T1.CDSCode = T2.CDSCode WHERE T2.Magnet = 1 AND T2.GSoffered = 'K-8' AND T1."NSLP Provision Status" = 'Multiple Provision Types' GROUP BY T2.City`
- q85 (california_schools/moderate) F1=0.00 — no SQL generated
  - **Q**: What is the Percent (%) Eligible Free (K-12) in the school administered by an administrator whose first name is Alusine. List the district code of the school.
  - **Hint**: Percent (%) Eligible Free (K-12) = `Free Meal Count (K-12)` / `Enrollment (K-12)` * 100%
  - **Reference**: `SELECT T1."Free Meal Count (K-12)" * 100 / NULLIF(T1."Enrollment (K-12)", 0), T1."District Code" FROM frpm AS T1 INNER JOIN schools AS T2 ON T1.CDSCode = T2.CDSCode WHERE T2.AdmFName1 = 'Alusine'`
- q87 (california_schools/challenging) F1=0.00 — EX=0, F1=0.00 | actual=0 / expected=1 rows
  - **Q**: What are the valid e-mail addresses of the administrator of the school located in the San Bernardino county, City of San Bernardino City Unified that opened between 1/1/2009 to 12/31/2010 whose school
  - **Hint**: Intermediate/Middle Schools refers to SOC = 62; Unified School refers to DOC = 54; years between 2009 and 2010 can refer to 'between 1/1/2009 to 12/31/2010'
  - **Generated**: `SELECT s.admemail1 AS administrator_email
FROM schools s
WHERE s.county ILIKE 'San Bernardino'
  AND s.city ILIKE 'San Bernardino City Unified'
  AND s.opendate BETWEEN '2009-01-01' AND '2010-12-31'
  AND s.soc = '62'
  AND s.doc = '54'
  AND s.admemail1 IS NOT NULL
  AND s.admemail1 != ''
UNION ALL`
  - **Reference**: `SELECT T2.AdmEmail1, T2.AdmEmail2 FROM frpm AS T1 INNER JOIN schools AS T2 ON T1.CDSCode = T2.CDSCode WHERE T2.County = 'San Bernardino' AND T2.City = 'San Bernardino' AND T2.DOC::integer = 54 AND EXTRACT(YEAR FROM T2.OpenDate) BETWEEN 2009 AND 2010 AND T2.SOC::integer = 62`
- q92 (financial/simple) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: List out the no. of districts that have female average salary is more than 6000 but less than 10000?
  - **Hint**: A11 refers to average salary; Female mapps to gender = 'F'
  - **Generated**: `WITH FemaleDistrictAvgSalary AS
  (SELECT c.district_id,
          AVG(t.amount) AS avg_female_salary
   FROM client AS c
   JOIN disp AS d ON c.client_id = d.client_id
   JOIN ACCOUNT AS a ON d.account_id = a.account_id
   JOIN trans AS t ON a.account_id = t.account_id
   WHERE c.gender = 'F'
     `
  - **Reference**: `SELECT COUNT(DISTINCT T2.district_id) FROM client AS T1 INNER JOIN district AS T2 ON T1.district_id = T2.district_id WHERE T1.gender = 'F' AND T2.A11 BETWEEN 6000 AND 10000`
- q94 (financial/challenging) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: List out the account numbers of female clients who are oldest and has lowest average salary, calculate the gap between this lowest average salary with the highest average salary?
  - **Hint**: Female means gender = 'F'; A11 refers to average salary; Gap = highest average salary - lowest average salary; If the person A's birthdate > B's birthdate, it means that person B is order than person 
  - **Generated**: `WITH FemaleClientAccounts AS
  (SELECT c.client_id,
          c.birth_date,
          d.a11 AS district_avg_salary,
          a.account_id
   FROM client AS c
   JOIN disp AS dp ON c.client_id = dp.client_id
   JOIN ACCOUNT AS a ON dp.account_id = a.account_id
   JOIN district AS d ON c.district_id `
  - **Reference**: `SELECT T1.account_id, (SELECT MAX(A11) - MIN(A11) FROM district) FROM account AS T1 INNER JOIN district AS T2 ON T1.district_id = T2.district_id INNER JOIN disp AS T3 ON T1.account_id = T3.account_id INNER JOIN client AS T4 ON T3.client_id = T4.client_id WHERE T2.district_id = (SELECT district_id FR`
- q95 (financial/moderate) F1=0.00 — no SQL generated
  - **Q**: List out the account numbers of clients who are youngest and have highest average salary?
  - **Hint**: If the person A's birthdate < B's birthdate, it means that person B is younger than person A; A11 refers to average salary
  - **Reference**: `SELECT T1.account_id FROM account AS T1 INNER JOIN disp AS T2 ON T1.account_id = T2.account_id INNER JOIN client AS T3 ON T2.client_id = T3.client_id INNER JOIN district AS T4 ON T4.district_id = T1.district_id WHERE T2.client_id = (SELECT client_id FROM client ORDER BY birth_date DESC NULLS LAST LI`
- q98 (financial/moderate) F1=0.67 — EX=0, F1=0.67 | actual=1 / expected=1 rows
  - **Q**: Among the accounts who have approved loan date in 1997, list out the accounts that have the lowest approved amount and choose weekly issuance statement.
  - **Hint**: 'POPLATEK TYDNE' stands for weekly issuance
  - **Generated**: `SELECT a.account_id AS account_id,
       l.amount AS approved_amount
FROM loan l
JOIN ACCOUNT a ON l.account_id = a.account_id
WHERE EXTRACT(YEAR
              FROM l.date) = 1997
  AND l.status = 'A'
  AND a.frequency ILIKE 'POPLATEK TYDNE'
ORDER BY l.amount ASC
LIMIT 1;`
  - **Reference**: `SELECT T2.account_id FROM loan AS T1 INNER JOIN account AS T2 ON T1.account_id = T2.account_id WHERE TO_CHAR(CAST(T1.date AS TIMESTAMP), 'YYYY') = '1997' AND T2.frequency = 'POPLATEK TYDNE' ORDER BY T1.amount NULLS FIRST LIMIT 1`
- q99 (financial/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Among the accounts who have loan validity more than 12 months, list out the accounts that have the highest approved amount and have account opening date in 1993.
  - **Hint**: Loan validity more than 12 months refers to duration > 12
  - **Generated**: `WITH FilteredAccounts AS
  (SELECT l.account_id,
          l.amount
   FROM loan AS l
   JOIN ACCOUNT AS a ON l.account_id = a.account_id
   WHERE l.duration > 12
     AND l.status = 'A'
     AND EXTRACT(YEAR
                 FROM a.date) = 1993)
SELECT fa.account_id AS account_id,
       fa.amount `
  - **Reference**: `SELECT T1.account_id FROM loan AS T1 INNER JOIN account AS T2 ON T1.account_id = T2.account_id WHERE TO_CHAR(CAST(T2.date AS TIMESTAMP), 'YYYY') = '1993' AND T1.duration > 12 ORDER BY T1.amount DESC NULLS LAST LIMIT 1`
- q112 (financial/simple) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: For the female client who was born in 1976/1/29, which district did she opened her account?
  - **Hint**: Female refers to gender = 'F'; A2 refers to district names
  - **Generated**: `SELECT d.a3 AS district_name
FROM client AS c
JOIN district AS d ON c.district_id = d.district_id
WHERE c.gender = 'F'
  AND c.birth_date = '1976-01-29';`
  - **Reference**: `SELECT T1.A2 FROM district AS T1 INNER JOIN client AS T2 ON T1.district_id = T2.district_id WHERE T2.birth_date = '1976-01-29' AND T2.gender = 'F'`
- q115 (financial/challenging) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: For the branch which located in the south Bohemia with biggest number of inhabitants, what is the percentage of the male clients?
  - **Hint**: Percentage of the male clients = DIVIDE(COUNT(male clients), COUNT(clients)) * 100; Male refers to gender = 'M', A3 is the region name. A4 contains the information about inhabitants.
  - **Generated**: `SELECT (COUNT(CASE
                  WHEN c.gender = 'M' THEN c.client_id
                  ELSE NULL
              END) * 100.0) / COUNT(c.client_id) AS male_client_percentage
FROM client AS c
WHERE c.district_id =
    (SELECT d.district_id
     FROM district AS d
     WHERE d.a3 ILIKE 'south Bohem`
  - **Reference**: `SELECT CAST(SUM(CASE WHEN T1.gender = 'M' THEN 1 ELSE 0 END) AS REAL) * 100 / NULLIF(COUNT(T1.client_id), 0) FROM client AS T1 INNER JOIN district AS T2 ON T1.district_id = T2.district_id WHERE T2.A3 = 'south Bohemia' GROUP BY T2.A4 ORDER BY T2.A4 DESC LIMIT 1`
- q116 (financial/challenging) F1=0.00 — EX=0, F1=0.00 | actual=0 / expected=1 rows
  - **Q**: For the client whose loan was approved first in 1993/7/5, what is the increase rate of his/her account balance from 1993/3/22 to 1998/12/27?
  - **Hint**: Increase rate of his/her account balance = [(balance of date A - balance of date B) / balance of Date B] * 100%
  - **Generated**: `WITH TargetAccount AS
  (SELECT l.account_id
   FROM loan AS l
   WHERE l.date = '1993-07-05'
     AND l.status = 'A'
   ORDER BY l.loan_id ASC
   LIMIT 1),
     BalanceStart AS
  (SELECT t.balance AS start_balance
   FROM trans AS t
   JOIN TargetAccount ta ON t.account_id = ta.account_id
   WHERE `
  - **Reference**: `SELECT CAST((SUM(CASE WHEN T3.date = '1998-12-27' THEN T3.balance ELSE 0 END) - SUM(CASE WHEN T3.date = '1993-03-22' THEN T3.balance ELSE 0 END)) AS REAL) * 100 / NULLIF(SUM(CASE WHEN T3.date = '1993-03-22' THEN T3.balance ELSE 0 END), 0) FROM loan AS T1 INNER JOIN account AS T2 ON T1.account_id = T`
- q117 (financial/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What is the percentage of loan amount that has been fully paid with no issue.
  - **Hint**: Loan paid with no issue means contract finished, no problems; status = 'A' means contract finished, no problems; Percentage of accounts by condition = [(total(amount) & condition) / (total amount)] * 
  - **Generated**: `SELECT ROUND(CAST(SUM(CASE
                          WHEN T1.status = 'A' THEN T1.amount
                          ELSE 0
                      END) AS NUMERIC) * 100.0 / SUM(T1.amount), 2) AS fully_paid_no_issue_loan_amount_pct
FROM loan AS T1;`
  - **Reference**: `SELECT (CAST(SUM(CASE WHEN status = 'A' THEN amount ELSE 0 END) AS REAL) * 100) / NULLIF(SUM(amount), 0) FROM loan`
- q118 (financial/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: For loan amount less than USD100,000, what is the percentage of accounts that is still running with no issue.
  - **Hint**: Status = 'C' stands for running contract, ok so far; Percentage of accounts by condition = [(total(amount) & condition) / (total amount)] * 100.
  - **Generated**: `SELECT ROUND(CAST(SUM(CASE
                          WHEN l.status = 'C' THEN l.amount
                          ELSE 0
                      END) AS NUMERIC) * 100.0 / SUM(l.amount), 2) AS percentage_running_ok_under_100k_amount_pct
FROM loan l
WHERE l.amount < 100000;`
  - **Reference**: `SELECT CAST(SUM(CASE WHEN status = 'C' THEN 1 ELSE 0 END) AS REAL) * 100 / NULLIF(COUNT(account_id), 0) FROM loan WHERE amount < 100000`
- q125 (financial/challenging) F1=0.00 — no SQL generated
  - **Q**: For loans contracts which are still running where client are in debt, list the district of the and the state the percentage unemployment rate increment from year 1995 to 1996.
  - **Hint**: Unemployment increment rate in percentage = [(unemployment rate 2016 - unemployment rate 2015) / unemployment rate 2015] * 100; unemployment rate 2015 appears in the A12; unemployment rate 2016 appear
  - **Reference**: `SELECT CAST((T3.A13 - T3.A12) AS REAL) * 100 / NULLIF(T3.A12, 0) FROM loan AS T1 INNER JOIN account AS T2 ON T1.account_id = T2.account_id INNER JOIN district AS T3 ON T2.district_id = T3.district_id WHERE T1.status = 'D'`
- q128 (financial/moderate) F1=0.56 — EX=0, F1=0.56 | actual=9 / expected=9 rows
  - **Q**: List the top nine districts, by descending order, from the highest to the lowest, the number of female account holders.
  - **Hint**: A2 refers to districts; Female refers to gender = 'F'
  - **Generated**: `SELECT d.a2 AS district_name,
       COUNT(DISTINCT a.account_id) AS female_account_holder_count
FROM client c
JOIN disp dp ON c.client_id = dp.client_id
JOIN ACCOUNT a ON dp.account_id = a.account_id
JOIN district d ON a.district_id = d.district_id
WHERE c.gender = 'F'
GROUP BY d.a2
ORDER BY female`
  - **Reference**: `SELECT T2.A2, COUNT(T1.client_id) FROM client AS T1 INNER JOIN district AS T2 ON T1.district_id = T2.district_id WHERE T1.gender = 'F' GROUP BY T2.district_id, T2.A2 ORDER BY COUNT(T1.client_id) DESC NULLS LAST LIMIT 9`
- q136 (financial/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Between 1/1/1995 and 12/31/1997, how many loans in the amount of at least 250,000 per account that chose monthly statement issuance were approved?
  - **Hint**: Frequency = 'POPLATEK MESICNE' stands for monthly issurance
  - **Generated**: `SELECT COUNT(l.loan_id) AS approved_monthly_loans_count
FROM loan AS l
JOIN ACCOUNT AS a ON l.account_id = a.account_id
WHERE l.date BETWEEN '1995-01-01' AND '1997-12-31'
  AND l.amount >= 250000
  AND a.frequency ILIKE 'POPLATEK MESICNE'
  AND l.status ILIKE 'A';`
  - **Reference**: `SELECT COUNT(T1.account_id) FROM account AS T1 INNER JOIN loan AS T2 ON T1.account_id = T2.account_id WHERE T2.date BETWEEN '1995-01-01' AND '1997-12-31' AND T1.frequency = 'POPLATEK MESICNE' AND T2.amount >= 250000`
- q138 (financial/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: In the branch where the second-highest number of crimes were committed in 1995 occurred, how many male clients are there?
  - **Hint**: Male refers to gender = 'M'; A15 stands for no. of commited crimes 1995
  - **Generated**: `SELECT COUNT(c.client_id) AS male_client_count
FROM client c
WHERE c.gender ILIKE 'M'
  AND c.district_id =
    (SELECT d.district_id
     FROM district d
     ORDER BY d.a15 DESC
     OFFSET 1
     LIMIT 1);`
  - **Reference**: `SELECT COUNT(T1.client_id) FROM client AS T1 INNER JOIN district AS T2 ON T1.district_id = T2.district_id WHERE T1.gender = 'M' AND T2.A15 = (SELECT T3.A15 FROM district AS T3 ORDER BY T3.A15 DESC NULLS LAST LIMIT 1 OFFSET 1)`
- q129 (financial/moderate) F1=0.00 — no SQL generated
  - **Q**: Which are the top ten withdrawals (non-credit card) by district names for the month of January 1996?
  - **Hint**: Non-credit card withdraws refers to type = 'VYDAJ'; January 1996 can be found by date LIKE '1996-01%' in the database; A2 means district names
  - **Reference**: `SELECT DISTINCT T1.A2 FROM district AS T1 INNER JOIN account AS T2 ON T1.district_id = T2.district_id INNER JOIN trans AS T3 ON T2.account_id = T3.account_id WHERE T3.type = 'VYDAJ' AND CAST(T3.date AS TEXT) LIKE '1996-01%' ORDER BY T1.A2 ASC LIMIT 10`
- q145 (financial/moderate) F1=0.01 — EX=0, F1=0.01 | actual=660 / expected=4484 rows
  - **Q**: Who are the account holder identification numbers whose who have transactions on the credit card with the amount is less than the average, in 1998?
  - **Hint**: Operation = 'VYBER KARTOU' refers to credit card withdrawal
  - **Generated**: `SELECT DISTINCT t.account_id AS account_holder_identification_number
FROM trans t
WHERE t.operation ILIKE 'VYBER KARTOU'
  AND EXTRACT(YEAR
              FROM t.date) = 1998
  AND t.amount <
    (SELECT AVG(t2.amount)
     FROM trans t2
     WHERE t2.operation ILIKE 'VYBER KARTOU'
       AND EXTRACT`
  - **Reference**: `SELECT T1.account_id FROM trans AS T1 INNER JOIN account AS T2 ON T1.account_id = T2.account_id WHERE TO_CHAR(CAST(T1.date AS TIMESTAMP), 'YYYY') = '1998' AND T1.operation = 'VYBER KARTOU' AND T1.amount < (SELECT AVG(amount) FROM trans WHERE TO_CHAR(CAST(date AS TIMESTAMP), 'YYYY') = '1998')`
- q149 (financial/challenging) F1=0.00 — EX=0, F1=0.00 | actual=0 / expected=461 rows
  - **Q**: Please list the account types that are not eligible for loans, and the average income of residents in the district where the account is located exceeds $8000 but is no more than $9000.
  - **Hint**: A11 represents the average salary; Salary and income share the similar meanings; when the account type = 'OWNER', it's eligible for loans
  - **Generated**: `SELECT DISTINCT a.frequency AS account_type
FROM ACCOUNT AS a
JOIN district AS d ON a.district_id = d.district_id
WHERE d.a10 >= 8000
  AND d.a10 <= 9000;`
  - **Reference**: `SELECT T3.type FROM district AS T1 INNER JOIN account AS T2 ON T1.district_id = T2.district_id INNER JOIN disp AS T3 ON T2.account_id = T3.account_id WHERE T3.type <> 'OWNER' AND T1.A11 BETWEEN 8000 AND 9000`
- q152 (financial/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What is the average number of crimes committed in 1995 in regions where the number exceeds 4000 and the region has accounts that are opened starting from the year 1997?
  - **Hint**: A3 refers to region names; A15 stands for the average number of crimes commited in 1995.
  - **Generated**: `SELECT AVG(d.a15) AS average_crimes_1995
FROM district AS d
WHERE d.a15 > 4000
  AND d.district_id IN
    (SELECT DISTINCT a.district_id
     FROM ACCOUNT AS a
     WHERE EXTRACT(YEAR
                   FROM a.date) >= 1997);`
  - **Reference**: `SELECT AVG(T1.A15) FROM district AS T1 INNER JOIN account AS T2 ON T1.district_id = T2.district_id WHERE TO_CHAR(CAST(T2.date AS TIMESTAMP), 'YYYY') >= '1997' AND T1.A15 > 4000`
- q159 (financial/simple) F1=0.18 — EX=0, F1=0.18 | actual=140 / expected=140 rows
  - **Q**: List all the withdrawals in cash transactions that the client with the id 3356 makes.
  - **Hint**: operation = 'VYBER' refers to withdrawal in cash
  - **Generated**: `SELECT t.trans_id AS transaction_id,
       t.account_id AS account_id,
       t.date AS transaction_date,
       t.type AS transaction_type,
       t.operation AS operation_type,
       t.amount AS transaction_amount,
       t.balance AS account_balance,
       t.k_symbol AS k_symbol,
       t.bank`
  - **Reference**: `SELECT T4.trans_id FROM client AS T1 INNER JOIN disp AS T2 ON T1.client_id = T2.client_id INNER JOIN account AS T3 ON T2.account_id = T3.account_id INNER JOIN trans AS T4 ON T3.account_id = T4.account_id WHERE T1.client_id = 3356 AND T4.operation = 'VYBER'`
- q168 (financial/moderate) F1=0.00 — no SQL generated
  - **Q**: What percentage of clients who opened their accounts in the district with an average salary of over 10000 are women?
  - **Hint**: Female refers to gender = 'F'; Woman and female are closed; Average salary can be found in A11
  - **Reference**: `SELECT CAST(SUM(CASE WHEN T2.gender = 'F' THEN 1 ELSE 0 END) AS REAL) * 100 / NULLIF(COUNT(T2.client_id), 0) FROM district AS T1 INNER JOIN client AS T2 ON T1.district_id = T2.district_id WHERE T1.A11 > 10000`
- q169 (financial/challenging) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What was the growth rate of the total amount of loans across all accounts for a male client between 1996 and 1997?
  - **Hint**: Growth rate = (sum of amount_1997 - sum of amount_1996) / (sum of amount_1996) * 100%; Male refers to gender = 'M'
  - **Generated**: `WITH yearly_loan_amounts AS
  (SELECT EXTRACT(YEAR
                  FROM l.date) AS loan_year,
          SUM(l.amount) AS total_loan_amount
   FROM loan AS l
   JOIN ACCOUNT AS a ON l.account_id = a.account_id
   JOIN disp AS d ON a.account_id = d.account_id
   JOIN client AS c ON d.client_id = c.c`
  - **Reference**: `SELECT CAST((SUM(CASE WHEN TO_CHAR(CAST(T1.date AS TIMESTAMP), 'YYYY') = '1997' THEN T1.amount ELSE 0 END) - SUM(CASE WHEN TO_CHAR(CAST(T1.date AS TIMESTAMP), 'YYYY') = '1996' THEN T1.amount ELSE 0 END)) AS REAL) * 100 / NULLIF(SUM(CASE WHEN TO_CHAR(CAST(T1.date AS TIMESTAMP), 'YYYY') = '1996' THEN `
- q173 (financial/challenging) F1=0.67 — EX=0, F1=0.67 | actual=1 / expected=1 rows
  - **Q**: How often does account number 3 request an account statement to be released? What was the aim of debiting 3539 in total?
  - **Hint**: k_symbol refers to the purpose of payments
  - **Generated**: `SELECT T1.frequency
FROM ACCOUNT AS T1
WHERE T1.account_id = 3`
  - **Reference**: `SELECT T1.frequency, T2.k_symbol FROM account AS T1 INNER JOIN (SELECT account_id, k_symbol, SUM(amount) AS total_amount FROM "order" GROUP BY account_id, k_symbol) AS T2 ON T1.account_id = T2.account_id WHERE T1.account_id = 3 AND T2.total_amount = 3539`
- q186 (financial/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What percentage of male clients request for weekly statements to be issued?
  - **Hint**: Percentage of male clients = [count(male clients who requested weekly statements / count(clients who requested weekly statements)] * 100%; Male means gender = 'M'; 'POPLATEK TYDNE' stands for weekly i
  - **Generated**: `WITH male_clients AS
  (SELECT COUNT(DISTINCT client_id) AS total_male_clients
   FROM client
   WHERE gender = 'M'),
     male_weekly_statement_clients AS
  (SELECT COUNT(DISTINCT c.client_id) AS weekly_statement_male_clients
   FROM client c
   JOIN disp d ON c.client_id = d.client_id
   JOIN ACCO`
  - **Reference**: `SELECT CAST(SUM(CASE WHEN T1.gender = 'M' THEN 1 ELSE 0 END) AS REAL) * 100 / NULLIF(COUNT(T1.client_id), 0) FROM client AS T1 INNER JOIN district AS T3 ON T1.district_id = T3.district_id INNER JOIN account AS T2 ON T2.district_id = T3.district_id INNER JOIN disp AS T4 ON T1.client_id = T4.client_id`
- q189 (financial/moderate) F1=0.00 — EX=0, F1=0.00 | actual=0 / expected=1 rows
  - **Q**: Name the account numbers of female clients who are oldest and have lowest average salary?
  - **Hint**: Female refers to 'F' in the gender; A11 contains information about average salary
  - **Generated**: `SELECT a.account_id AS account_number
FROM client AS c
JOIN disp AS di ON c.client_id = di.client_id
JOIN ACCOUNT AS a ON di.account_id = a.account_id
JOIN district AS d ON c.district_id = d.district_id
WHERE c.gender = 'F'
  AND c.birth_date =
    (SELECT MIN(c2.birth_date)
     FROM client AS c2
 `
  - **Reference**: `SELECT T3.account_id FROM client AS T1 INNER JOIN district AS T2 ON T1.district_id = T2.district_id INNER JOIN account AS T3 ON T2.district_id = T3.district_id INNER JOIN disp AS T4 ON T1.client_id = T4.client_id AND T4.account_id = T3.account_id WHERE T1.gender = 'F' ORDER BY T1.birth_date ASC NULL`
- q194 (financial/moderate) F1=0.70 — EX=0, F1=0.70 | actual=88 / expected=88 rows
  - **Q**: Provide the IDs and age of the client with high level credit card, which is eligible for loans.
  - **Hint**: the credit card is high-level refers to card.type = 'gold'; eligible for loans refers to disp.type = 'OWNER'
  - **Generated**: `SELECT c.client_id AS client_id,
       EXTRACT(YEAR
               FROM AGE(CURRENT_DATE, c.birth_date)) AS client_age
FROM client c
JOIN disp d ON c.client_id = d.client_id
JOIN card ca ON d.disp_id = ca.disp_id
WHERE ca.type ILIKE 'gold'
  AND d.type ILIKE 'OWNER';`
  - **Reference**: `SELECT T1.client_id, EXTRACT(YEAR FROM CURRENT_TIMESTAMP) - EXTRACT(YEAR FROM T3.birth_date) AS age FROM disp AS T1 INNER JOIN card AS T2 ON T2.disp_id = T1.disp_id INNER JOIN client AS T3 ON T1.client_id = T3.client_id WHERE T2.type = 'gold' AND T1.type = 'OWNER'`