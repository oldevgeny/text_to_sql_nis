# BIRD Mini-Dev — 2026-05-11T12:34:48+00:00

## Configuration
- **run_id**: 20260511_120032
- **tier**: mid
- **tier_targets**: {'name': 'mid', 'total': 100, 'simple': 30, 'moderate': 50, 'challenging': 20, 'max_dbs': 11, 'per_db_cap': 10}
- **max_queries**: None
- **seed**: 42
- **models**: ['gemini-2.5-flash']
- **model_provider_map**: {'gemini-2.5-flash': 'google/gemini-2.5-flash'}
- **sampled_count**: 100
- **difficulty_histogram**: {'simple': 30, 'moderate': 50, 'challenging': 20}
- **db_histogram**: {'california_schools': 8, 'student_club': 7, 'formula_1': 13, 'card_games': 7, 'toxicology': 9, 'superhero': 11, 'thrombosis_prediction': 11, 'european_football_2': 11, 'codebase_community': 7, 'debit_card_specializing': 7, 'financial': 9}
- **question_ids**: [39, 1346, 978, 414, 424, 383, 1394, 239, 764, 791, 738, 1220, 1198, 1410, 971, 1035, 555, 549, 868, 50, 1483, 710, 248, 82, 1166, 227, 1493, 1133, 1484, 1134, 25, 723, 1480, 1135, 1387, 99, 192, 465, 1057, 963, 518, 1252, 897, 1201, 865, 1209, 740, 213, 273, 119, 825, 1102, 232, 473, 27, 1405, 637, 604, 1401, 85, 1479, 685, 1531, 928, 145, 1149, 1255, 136, 736, 758, 866, 892, 884, 1195, 796, 1098, 1148, 138, 1208, 89, 896, 1526, 788, 954, 1042, 62, 220, 1028, 149, 212, 701, 1014, 83, 173, 415, 1076, 1464, 1185, 249, 829]
- **started_at**: 2026-05-11T12:00:32+00:00
- **grader**: BIRD-official EX + Soft F1 (github.com/bird-bench/mini_dev/evaluation)
- **attribution_patches**: {'simple_schema': False, 'simple_prompt': False, 'full_schema': False}
- **finished_at**: 2026-05-11T12:34:48+00:00

## EX (Execution Accuracy) — BIRD-official metric

| Model | Simple | Moderate | Challenging | **Total** |
|---|---|---|---|---|
| gemini-2.5-flash | 50.00 (30) | 46.00 (50) | 20.00 (20) | 42.00 (100) |

## Soft F1 — BIRD-official partial-credit metric

| Model | Simple | Moderate | Challenging | **Total** |
|---|---|---|---|---|
| gemini-2.5-flash | 47.05 (30) | 49.23 (50) | 22.12 (20) | 43.15 (100) |

## Cost & token usage

| Model | Tokens (in / out) | Avg per Q (in / out) | Avg latency | Total cost |
|---|---|---|---|---|
| gemini-2.5-flash | 900236 / 319693 | 9002 / 3197 | 20.5s | $0.163 |

## EX by database

| DB | gemini-2.5-flash |
|---|---|
| california_schools | 12 (1/8) |
| card_games | 43 (3/7) |
| codebase_community | 43 (3/7) |
| debit_card_specializing | 29 (2/7) |
| european_football_2 | 27 (3/11) |
| financial | 33 (3/9) |
| formula_1 | 38 (5/13) |
| student_club | 57 (4/7) |
| superhero | 64 (7/11) |
| thrombosis_prediction | 64 (7/11) |
| toxicology | 44 (4/9) |

## All failures (EX=0)


### gemini-2.5-flash (58 failures)

- q50 (california_schools/simple) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What is the postal street address for the school with the 7th highest Math average? Indicate the school's name.
  - **Hint**: Postal street and mailing street are synonyms.
  - **Generated**: `SELECT T1.mailstreet,
       T1.mailcity,
       T1.mailzip,
       T1.mailstate,
       T1.school
FROM schools AS T1
JOIN satscores AS T2 ON T1.cdscode = T2.cds
ORDER BY T2.avgscrmath DESC
OFFSET 6
LIMIT 1`
  - **Reference**: `SELECT T2.MailStreet, T2.School FROM satscores AS T1 INNER JOIN schools AS T2 ON T1.cds = T2.CDSCode ORDER BY T1.AvgScrMath DESC NULLS LAST LIMIT 1 OFFSET 6`
- q82 (california_schools/simple) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What is the grade span offered in the school with the highest longitude?
  - **Hint**: the highest longitude refers to the school with the maximum absolute longitude value.
  - **Generated**: `SELECT T1.gsoffered
FROM schools AS T1
ORDER BY T1.longitude DESC
LIMIT 1`
  - **Reference**: `SELECT GSoffered FROM schools ORDER BY ABS(longitude) DESC NULLS LAST LIMIT 1`
- q25 (california_schools/moderate) F1=0.08 — EX=0, F1=0.08 | actual=80 / expected=6 rows
  - **Q**: Name schools in Riverside which the average of average math score for SAT is grater than 400, what is the funding type of these schools?
  - **Hint**: Average of average math = sum(average math scores) / count(schools).
  - **Generated**: `SELECT T1.school,
       T1.fundingtype
FROM schools AS T1
JOIN satscores AS T2 ON T1.cdscode = T2.cds
WHERE T1.county = 'Riverside'
GROUP BY T1.cdscode,
         T1.school,
         T1.fundingtype
HAVING AVG(T2.avgscrmath) > 400`
  - **Reference**: `SELECT T1.sname, T2."Charter Funding Type" FROM satscores AS T1 INNER JOIN frpm AS T2 ON T1.cds = T2.CDSCode WHERE T2."District Name" LIKE 'Riverside%' GROUP BY T1.sname, T2."Charter Funding Type" HAVING CAST(SUM(T1.AvgScrMath) AS REAL) / NULLIF(COUNT(T1.cds), 0) > 400`
- q27 (california_schools/moderate) F1=0.03 — EX=0, F1=0.03 | actual=813 / expected=8574 rows
  - **Q**: What is the average score in writing for the schools that were opened after 1991 or closed before 2000? List the school names along with the score. Also, list the communication number of the schools i
  - **Hint**: Communication number refers to phone number.
  - **Generated**: `SELECT T1.school,
       T2.avgscrwrite,
       T1.phone
FROM schools AS T1
JOIN satscores AS T2 ON T1.cdscode = T2.cds
WHERE EXTRACT(YEAR
              FROM T1.opendate) > 1991
  OR EXTRACT(YEAR
             FROM T1.closeddate) < 2000;`
  - **Reference**: `SELECT T2.School, T1.AvgScrWrite, T2.Phone FROM schools AS T2 LEFT JOIN satscores AS T1 ON T2.CDSCode = T1.cds WHERE TO_CHAR(CAST(T2.OpenDate AS TIMESTAMP), 'YYYY') > '1991' OR TO_CHAR(CAST(T2.ClosedDate AS TIMESTAMP), 'YYYY') < '2000'`
- q85 (california_schools/moderate) F1=1.00 — EX=0, F1=1.00 | actual=1 / expected=1 rows
  - **Q**: What is the Percent (%) Eligible Free (K-12) in the school administered by an administrator whose first name is Alusine. List the district code of the school.
  - **Hint**: Percent (%) Eligible Free (K-12) = `Free Meal Count (K-12)` / `Enrollment (K-12)` * 100%
  - **Generated**: `SELECT f."District Code",
       (f."Free Meal Count (K-12)" * 100.0) / NULLIF(f."Enrollment (K-12)", 0) AS "Percent (%) Eligible Free (K-12)"
FROM frpm AS f
JOIN schools AS s ON f.cdscode = s.cdscode
WHERE s.admfname1 = 'Alusine'
  OR s.admfname2 = 'Alusine'
  OR s.admfname3 = 'Alusine';`
  - **Reference**: `SELECT T1."Free Meal Count (K-12)" * 100 / NULLIF(T1."Enrollment (K-12)", 0), T1."District Code" FROM frpm AS T1 INNER JOIN schools AS T2 ON T1.CDSCode = T2.CDSCode WHERE T2.AdmFName1 = 'Alusine'`
- q62 (california_schools/challenging) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What is the total number of non-chartered schools in the county of Los Angeles with a percent (%) of eligible free meals for grades 1 through 12 that is less than 0.18%?
  - **Hint**: non-chartered schools refer to schools whose Charter = 0; K-12 means grades 1 through 12; percent of eligible free rate for K-12 = `Free Meal Count (K-12)` * 100 / `Enrollment (K-12)`
  - **Generated**: `SELECT COUNT(DISTINCT T1.cdscode)
FROM frpm AS T1
INNER JOIN schools AS T2 ON T1.cdscode = T2.cdscode
WHERE T2.county ILIKE 'Los Angeles'
  AND T2.charter = 0
  AND T1."Percent (%) Eligible Free (K-12)" < 0.18
  AND T1."Academic Year" = '2014-2015'`
  - **Reference**: `SELECT COUNT(T2.School) FROM frpm AS T1 INNER JOIN schools AS T2 ON T1.CDSCode = T2.CDSCode WHERE T2.County = 'Los Angeles' AND T2.Charter = 0 AND CAST(T1."Free Meal Count (K-12)" AS REAL) * 100 / NULLIF(T1."Enrollment (K-12)", 0) < 0.18`
- q83 (california_schools/challenging) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Of the schools that offers a magnet program serving a grade span of Kindergarten to 8th grade, how many offers Multiple Provision Types? List the number of cities that offers a Kindergarten to 8th gra
  - **Hint**: Kindergarten to 8th grade refers to K-8; 'Offers a magnet program' means Magnet = 1; Multiple Provision Types refers to `NSLP Provision Status` = 'Multiple Provision Types'
  - **Generated**: `SELECT COUNT(*)
FROM schools
WHERE magnet = 1
  AND gsserved = 'K-8'
  AND soc = 'Multiple Provision Types'`
  - **Reference**: `SELECT T2.City, COUNT(T2.CDSCode) FROM frpm AS T1 INNER JOIN schools AS T2 ON T1.CDSCode = T2.CDSCode WHERE T2.Magnet = 1 AND T2.GSoffered = 'K-8' AND T1."NSLP Provision Status" = 'Multiple Provision Types' GROUP BY T2.City`
- q1387 (student_club/moderate) F1=0.67 — EX=0, F1=0.67 | actual=1 / expected=4 rows
  - **Q**: Which student has been entrusted to manage the budget for the Yearly Kickoff?
  - **Hint**: name of students means the full name; full name refers to first_name, last_name;'Yearly Kickoff' is an event name;
  - **Generated**: `SELECT T4.first_name,
       T4.last_name
FROM event AS T1
JOIN budget AS T2 ON T1.event_id = T2.link_to_event
JOIN expense AS T3 ON T2.budget_id = T3.link_to_budget
JOIN member AS T4 ON T3.link_to_member = T4.member_id
WHERE T1.event_name ILIKE 'Yearly Kickoff'
LIMIT 1`
  - **Reference**: `SELECT T4.first_name, T4.last_name FROM event AS T1 INNER JOIN budget AS T2 ON T1.event_id = T2.link_to_event INNER JOIN expense AS T3 ON T2.budget_id = T3.link_to_budget INNER JOIN member AS T4 ON T3.link_to_member = T4.member_id WHERE T1.event_name = 'Yearly Kickoff'`
- q1405 (student_club/moderate) F1=0.80 — EX=0, F1=0.80 | actual=4 / expected=4 rows
  - **Q**: Calculate the amount budgeted for 'April Speaker' event. List all the budgeted categories for said event in an ascending order based on their amount budgeted.
  - **Hint**: 'April Speaker' is an event name; amount budgeted refers to SUM(amount); budget categories refers to category
  - **Generated**: `SELECT T1.category,
       T1.amount,
       SUM(T1.amount) OVER () AS total_budget
FROM budget AS T1
JOIN event AS T2 ON T1.link_to_event = T2.event_id
WHERE T2.event_name ILIKE 'April Speaker'
ORDER BY T1.amount ASC;`
  - **Reference**: `SELECT T2.category, SUM(T2.amount) FROM event AS T1 INNER JOIN budget AS T2 ON T1.event_id = T2.link_to_event WHERE T1.event_name = 'April Speaker' GROUP BY T2.category ORDER BY SUM(T2.amount) ASC`
- q1464 (student_club/challenging) F1=0.00 — EX=0, F1=0.00 | actual=0 / expected=2 rows
  - **Q**: Write the full names of students who received funds on the date of 9/9/2019 and include the amount received.
  - **Hint**: full name refers to first_name, last_name, amount of funds received refers to amount, received funds on date refers to date_received
  - **Generated**: `SELECT T1.first_name,
       T1.last_name,
       T2.amount
FROM member AS T1
JOIN income AS T2 ON T1.member_id = T2.link_to_member
WHERE T2.date_received = '9/9/2019'`
  - **Reference**: `SELECT DISTINCT T3.first_name, T3.last_name, T4.amount FROM event AS T1 INNER JOIN attendance AS T2 ON T1.event_id = T2.link_to_event INNER JOIN member AS T3 ON T3.member_id = T2.link_to_member INNER JOIN income AS T4 ON T4.link_to_member = T3.member_id WHERE T4.date_received = '2019-09-09'`
- q978 (formula_1/simple) F1=0.86 — EX=0, F1=0.86 | actual=2 / expected=2 rows
  - **Q**: How many times the circuits were held in Austria? Please give their location and coordinates.
  - **Hint**: location coordinates refers to (lat,lng); Austria refers to country = 'Austria';
  - **Generated**: `SELECT T1.location,
       T1.lat,
       T1.lng,
       COUNT(T2.raceid)
FROM circuits AS T1
JOIN races AS T2 ON T1.circuitid = T2.circuitid
WHERE T1.country ILIKE 'Austria'
GROUP BY T1.location,
         T1.lat,
         T1.lng`
  - **Reference**: `SELECT DISTINCT location, lat, lng FROM circuits WHERE country = 'Austria'`
- q963 (formula_1/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: How many French drivers who obtain the laptime less than 02:00.00?
  - **Hint**: lap time less than 02:00.00 refers to seconds < 120;
  - **Generated**: `SELECT COUNT(DISTINCT T1.driverid)
FROM drivers AS T1
JOIN laptimes AS T2 ON T1.driverid = T2.driverid
WHERE T1.nationality = 'French'
  AND T2.time < '02:00.00';`
  - **Reference**: `SELECT COUNT(T1.driverId) FROM drivers AS T1 INNER JOIN lapTimes AS T2 ON T1.driverId = T2.driverId WHERE T1.nationality = 'French' AND (EXTRACT(MINUTE FROM T2.time::INTERVAL) * 60 + EXTRACT(SECOND FROM T2.time::INTERVAL)) < 120`
- q897 (formula_1/moderate) F1=0.89 — EX=0, F1=0.89 | actual=1 / expected=1 rows
  - **Q**: Name the driver with the most winning. Mention his nationality and what is his maximum point scores.
  - **Hint**: Full name of the driver refers to drivers.forename and drivers.surname; the most winning refers to MAX(COUNT(wins)); average point scores refers to MAX(points);
  - **Generated**: `SELECT T1.forename,
       T1.surname,
       T1.nationality,
       MAX(T2.wins),
       MAX(T2.points)
FROM drivers AS T1
JOIN driverstandings AS T2 ON T1.driverid = T2.driverid
GROUP BY T1.driverid,
         T1.forename,
         T1.surname,
         T1.nationality
ORDER BY MAX(T2.wins) DESC
LIMI`
  - **Reference**: `SELECT T1.forename, T1.surname, T1.nationality, MAX(T2.points) FROM drivers AS T1 INNER JOIN driverStandings AS T2 ON T2.driverId = T1.driverId WHERE T2.wins >= 1 GROUP BY T1.forename, T1.surname, T1.nationality ORDER BY COUNT(T2.wins) DESC NULLS LAST LIMIT 1`
- q928 (formula_1/moderate) F1=0.50 — EX=0, F1=0.50 | actual=1 / expected=1 rows
  - **Q**: Which driver ranked the first in the Canadian Grand Prix in 2007? Please give his reference name.
  - **Hint**: reference name refers to driverRef; Canadian Grand Prix refers to races.name = 'Canadian Grand Prix';
  - **Generated**: `SELECT T1.driverref
FROM drivers AS T1
JOIN results AS T2 ON T1.driverid = T2.driverid
JOIN races AS T3 ON T2.raceid = T3.raceid
WHERE T3.name = 'Canadian Grand Prix'
  AND T3.year = 2007
  AND T2.rank = 1;`
  - **Reference**: `SELECT T3.forename, T3.surname, T3.driverRef FROM races AS T1 INNER JOIN results AS T2 ON T2.raceId = T1.raceId INNER JOIN drivers AS T3 ON T3.driverId = T2.driverId WHERE T1.name = 'Canadian Grand Prix' AND T2.rank = 1 AND T1.year = 2007`
- q866 (formula_1/moderate) F1=0.00 — EX=0, F1=0.00 | actual=0 / expected=9 rows
  - **Q**: Who was the player that got the lap time of 0:01:27 in the race No. 161? Show his introduction website.
  - **Hint**: player and driver are synonyms; the lap time of 0:0M:SS refers to lapTime.time LIKE 'M:SS%';race number refers to raceId; introduction website of the drivers refers to url;
  - **Generated**: `SELECT T3.forename,
       T3.surname,
       T3.url
FROM laptimes AS T1
JOIN races AS T2 ON T1.raceid = T2.raceid
JOIN drivers AS T3 ON T1.driverid = T3.driverid
WHERE T1.time = '0:01:27'
  AND T2.raceid = 161;`
  - **Reference**: `SELECT DISTINCT T2.forename, T2.surname, T2.url FROM lapTimes AS T1 INNER JOIN drivers AS T2 ON T2.driverId = T1.driverId WHERE T1.raceId = 161 AND T1.time LIKE '1:27%'`
- q892 (formula_1/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: State the driver with the most points scored. Find his full name with that points.
  - **Hint**: the most points scored refers to max(points); Full name of the driver refers to drivers.forename and drivers.surname;
  - **Generated**: `SELECT T1.forename,
       T1.surname,
       SUM(T2.points) AS total_points
FROM drivers AS T1
JOIN results AS T2 ON T1.driverid = T2.driverid
GROUP BY T1.driverid,
         T1.forename,
         T1.surname
ORDER BY total_points DESC
LIMIT 1`
  - **Reference**: `SELECT T3.forename, T3.surname, T2.points FROM races AS T1 INNER JOIN driverStandings AS T2 ON T2.raceId = T1.raceId INNER JOIN drivers AS T3 ON T3.driverId = T2.driverId ORDER BY T2.points DESC NULLS LAST LIMIT 1`
- q896 (formula_1/challenging) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Calculate the percentage whereby Hamilton was not at the 1st track of the the f1 circuit since 2010.
  - **Hint**: percentage = DIVIDE(COUNT(raceId) where surname = 'Hamilton' and position>1), (COUNT(raceId) where surname = 'Hamilton'); since 2010 refers to year >= 2010
  - **Generated**: `SELECT CAST(COUNT(CASE
                      WHEN T2.position > 1 THEN T2.raceid
                  END) AS REAL) * 100.0 / NULLIF(COUNT(T2.raceid), 0)
FROM drivers AS T1
INNER JOIN results AS T2 ON T1.driverid = T2.driverid
INNER JOIN races AS T3 ON T2.raceid = T3.raceid
WHERE T1.surname = 'Hamilton`
  - **Reference**: `SELECT CAST(COUNT(CASE WHEN T2.position <> 1 THEN T2.position END) AS REAL) * 100 / NULLIF(COUNT(T2.driverStandingsId), 0) FROM races AS T1 INNER JOIN driverStandings AS T2 ON T2.raceId = T1.raceId INNER JOIN drivers AS T3 ON T3.driverId = T2.driverId WHERE T3.surname = 'Hamilton' AND T1.year >= 201`
- q1014 (formula_1/challenging) F1=0.00 — EX=0, F1=0.00 | actual=2 / expected=1 rows
  - **Q**: Please list the lap records for the circuits in Italy.
  - **Hint**: lap record means the fastest time recorded which refers to time
  - **Generated**: `WITH ItalianCircuitLapRecords AS
  (SELECT c.circuitid,
          c.name AS circuit_name,
          lt.time,
          lt.milliseconds,
          ROW_NUMBER() OVER (PARTITION BY c.circuitid
                             ORDER BY lt.milliseconds ASC) AS rn
   FROM circuits AS c
   JOIN races AS r ON c`
  - **Reference**: `WITH fastest_lap_times AS (SELECT T1.raceId, T1.FastestLapTime, (CAST(SPLIT_PART(T1.FastestLapTime, ':', 1) AS REAL) * 60) + (CAST(SPLIT_PART(SPLIT_PART(T1.FastestLapTime, ':', 2), '.', 1) AS REAL)) + (CAST(SPLIT_PART(T1.FastestLapTime, '.', 2) AS REAL) / 1000) AS time_in_seconds FROM results AS T1 `
- q424 (card_games/simple) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What proportion of cards do not have a text box with a normal layout?
  - **Hint**: do not have a text box refers to isTextless = 1; proportion refers to DIVIDE(COUNT(Textless = 1 and layout = 'normal'),COUNT(Textless))*100
  - **Generated**: `SELECT CAST(COUNT(CASE
                      WHEN T1.layout != 'normal'
                           AND T1.text IS NULL THEN T1.id
                  END) AS REAL) / NULLIF(COUNT(T1.id), 0)
FROM cards AS T1;`
  - **Reference**: `SELECT CAST(SUM(CASE WHEN isTextless = 1 AND layout = 'normal' THEN 1 ELSE 0 END) AS REAL) * 100 / NULLIF(COUNT(*), 0) FROM cards`
- q465 (card_games/moderate) F1=0.00 — EX=0, F1=0.00 | actual=0 / expected=1 rows
  - **Q**: For the set of cards with "Ancestor's Chosen" in it, is there a Korean version of it?
  - **Hint**: set of cards with "Ancestor''s Chosen" in it refers to name = 'Ancestor''s Chosen'; Korean version refers to language = 'Korean'
  - **Generated**: `SELECT T1.name
FROM cards AS T1
INNER JOIN foreign_data AS T2 ON T1.uuid = T2.uuid
WHERE T1.name = 'Ancestor''s Chosen'
  AND T2.language = 'Korean'`
  - **Reference**: `SELECT CASE WHEN SUM(CASE WHEN T2.language = 'Korean' AND NOT T2.translation IS NULL THEN 1 ELSE 0 END) > 0 THEN 'YES' ELSE 'NO' END FROM cards AS T1 INNER JOIN set_translations AS T2 ON T2.setCode = T1.setCode WHERE T1.name = 'Ancestor''s Chosen'`
- q473 (card_games/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=5 rows
  - **Q**: Is the set of cards with Adarkar Valkyrie only available outside the United States?
  - **Hint**: card set Adarkar Valkyrie refers to name = 'Adarkar Valkyrie'; isForeignOnly = 1 means only available outside the United States;
  - **Generated**: `SELECT CASE
           WHEN EXISTS
                  (SELECT 1
                   FROM cards AS T1
                   JOIN
                   SETS AS T2 ON T1.setcode = T2.code
                   WHERE T1.name = 'Adarkar Valkyrie'
                     AND (T2.isforeignonly IS NULL
                  `
  - **Reference**: `SELECT CASE WHEN isForeignOnly = 1 THEN 'YES' ELSE 'NO' END FROM cards AS T1 INNER JOIN sets AS T2 ON T2.code = T1.setCode WHERE T1.name = 'Adarkar Valkyrie'`
- q415 (card_games/challenging) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What percentage of cards with format commander and legal status do not have a content warning?
  - **Hint**: do not have a content warning refers to hasContentWarning = 0; percentage refers to DIVIDE(COUNT(hasContentWarning = 0),COUNT(ID))*100 where format = 'commander' AND Status = 'legal';
  - **Generated**: `SELECT CAST(COUNT(CASE
                      WHEN c.hascontentwarning = 0 THEN c.id
                  END) AS REAL) * 100 / NULLIF(COUNT(c.id), 0)
FROM cards AS c
JOIN legalities AS l ON c.uuid = l.uuid
WHERE l.format = 'Commander'
  AND l.status = 'Legal';`
  - **Reference**: `SELECT CAST(SUM(CASE WHEN T1.hasContentWarning = 0 THEN 1 ELSE 0 END) AS REAL) * 100 / NULLIF(COUNT(T1.id), 0) FROM cards AS T1 INNER JOIN legalities AS T2 ON T1.uuid = T2.uuid WHERE T2.format = 'commander' AND T2.status = 'Legal'`
- q248 (toxicology/simple) F1=0.00 — EX=0, F1=0.00 | actual=0 / expected=4 rows
  - **Q**: What are the atoms of the triple bond with the molecule "TR041"?
  - **Hint**: TR041 is the molecule id; triple bond refers to bond_type = '#';
  - **Generated**: `SELECT T3.atom_id
FROM molecule AS T1
JOIN bond AS T2 ON T1.molecule_id = T2.molecule_id
JOIN connected AS T4 ON T2.bond_id = T4.bond_id
JOIN atom AS T3 ON T4.atom_id = T3.atom_id
WHERE T1.label = 'TR041'
  AND T2.bond_type = '#'
UNION DISTINCT
SELECT T3.atom_id
FROM molecule AS T1
JOIN bond AS T2 O`
  - **Reference**: `SELECT T2.atom_id, T2.atom_id2 FROM atom AS T1 INNER JOIN connected AS T2 ON T1.atom_id = T2.atom_id INNER JOIN bond AS T3 ON T2.bond_id = T3.bond_id WHERE T3.bond_type = '#' AND T3.molecule_id = 'TR041'`
- q227 (toxicology/simple) F1=0.00 — no SQL generated
  - **Q**: What is the percentage of molecules that are carcinogenic? Please provide your answer as a percentage with three decimal places.
  - **Hint**: label = '+' mean molecules are carcinogenic; percentage = DIVIDE(SUM(label = '+'), COUNT(molecule_id)) as percent
  - **Reference**: `SELECT ROUND(CAST((CAST(COUNT(CASE WHEN t.label = '+' THEN t.molecule_id ELSE NULL END) AS REAL) / NULLIF(COUNT(t.molecule_id), 0) * 100) AS NUMERIC), 3) AS percentage FROM molecule t`
- q220 (toxicology/challenging) F1=0.00 — no SQL generated
  - **Q**: Please list top three elements of the toxicology of the molecule TR000 in alphabetical order.
  - **Hint**: TR000 is the molecule id;
  - **Reference**: `SELECT DISTINCT T.element FROM atom AS T WHERE T.molecule_id = 'TR000' ORDER BY T.element NULLS FIRST LIMIT 3`
- q212 (toxicology/challenging) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Which element is the least numerous in non-carcinogenic molecules?
  - **Hint**: label = '-' means molecules are non-carcinogenic; least numerous refers to MIN(COUNT(element));
  - **Generated**: `SELECT T1.element
FROM atom AS T1
JOIN molecule AS T2 ON T1.molecule_id = T2.molecule_id
WHERE T2.label = '-'
GROUP BY T1.element
ORDER BY COUNT(T1.element) ASC
LIMIT 1`
  - **Reference**: `SELECT T.element FROM (SELECT T1.element, COUNT(DISTINCT T1.molecule_id) FROM atom AS T1 INNER JOIN molecule AS T2 ON T1.molecule_id = T2.molecule_id WHERE T2.label = '-' GROUP BY T1.element ORDER BY COUNT(DISTINCT T1.molecule_id) ASC NULLS FIRST LIMIT 1) AS t`
- q249 (toxicology/challenging) F1=0.00 — EX=0, F1=0.00 | actual=0 / expected=2 rows
  - **Q**: What are the elements of the atoms of TR144_8_19?
  - **Hint**: TR144_8_19 is the bond id; 
  - **Generated**: `SELECT T1.element
FROM atom AS T1
JOIN molecule AS T2 ON T1.molecule_id = T2.molecule_id
WHERE T2.molecule_id = 'TR144_8_19'`
  - **Reference**: `SELECT T2.element FROM connected AS T1 INNER JOIN atom AS T2 ON T1.atom_id = T2.atom_id WHERE T1.bond_id = 'TR144_8_19'`
- q791 (superhero/simple) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Calculate the average height for all superhero.
  - **Hint**: average = DIVIDE(SUM(height_cm), COUNT(all heros));
  - **Generated**: `SELECT AVG(height_cm)
FROM superhero;`
  - **Reference**: `SELECT CAST(SUM(height_cm) AS REAL) / NULLIF(COUNT(id), 0) FROM superhero`
- q736 (superhero/moderate) F1=0.00 — no SQL generated
  - **Q**: Who is the dumbest superhero?
  - **Hint**: the dumbest superhero refers to MIN(attribute_value) where attribute_name = 'Intelligence'
  - **Reference**: `SELECT T1.superhero_name FROM superhero AS T1 INNER JOIN hero_attribute AS T2 ON T1.id = T2.hero_id INNER JOIN attribute AS T3 ON T2.attribute_id = T3.id WHERE T3.attribute_name = 'Intelligence' ORDER BY T2.attribute_value NULLS FIRST LIMIT 1`
- q788 (superhero/challenging) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: How many percent of female heroes were published by Marvel Comics?
  - **Hint**: percent = MULTIPLY(DIVIDE(SUM(gender = 'Female' WHERE publisher_name = 'Marvel Comics'), COUNT(publisher_name = 'Marvel Comics')), 100); female heroes refers to gender = 'Female'; Marvel Comics refers
  - **Generated**: `SELECT (COUNT(CASE
                  WHEN T3.publisher_name ILIKE 'Marvel Comics' THEN T1.id
              END) * 100.0) / NULLIF(COUNT(T1.id), 0)
FROM superhero AS T1
JOIN gender AS T2 ON T1.gender_id = T2.id
JOIN publisher AS T3 ON T1.publisher_id = T3.id
WHERE T2.gender ILIKE 'Female';`
  - **Reference**: `SELECT CAST(COUNT(CASE WHEN T2.publisher_name = 'Marvel Comics' THEN 1 ELSE NULL END) AS REAL) * 100 / NULLIF(COUNT(T1.id), 0) FROM superhero AS T1 INNER JOIN publisher AS T2 ON T1.publisher_id = T2.id INNER JOIN gender AS T3 ON T1.gender_id = T3.id WHERE T3.gender = 'Female'`
- q829 (superhero/challenging) F1=0.67 — EX=0, F1=0.67 | actual=1 / expected=1 rows
  - **Q**: Which publisher created more superheroes: DC or Marvel Comics? Find the difference in the number of superheroes.
  - **Hint**: DC refers to publisher_name = 'DC Comics'; Marvel Comics refers to publisher_name = 'Marvel Comics'; difference = SUBTRACT(SUM(publisher_name = 'DC Comics'), SUM(publisher_name = 'Marvel Comics'));
  - **Generated**: `SELECT CASE
           WHEN SUM(CASE
                        WHEN p.publisher_name = 'DC Comics' THEN 1
                        ELSE 0
                    END) > SUM(CASE
                                   WHEN p.publisher_name = 'Marvel Comics' THEN 1
                                   ELSE 0
     `
  - **Reference**: `SELECT SUM(CASE WHEN T2.publisher_name = 'DC Comics' THEN 1 ELSE 0 END) - SUM(CASE WHEN T2.publisher_name = 'Marvel Comics' THEN 1 ELSE 0 END) FROM superhero AS T1 INNER JOIN publisher AS T2 ON T1.publisher_id = T2.id`
- q1166 (thrombosis_prediction/simple) F1=0.00 — EX=0, F1=0.00 | actual=0 / expected=1 rows
  - **Q**: What are the symptoms observed by the youngest patient to ever did a medical examination? Identify their diagnosis.
  - **Hint**: The larger the birthday value, the younger the person is, and vice versa; symptoms observed refers to the symptoms is not NULL
  - **Generated**: `SELECT T2.symptoms,
       T2.diagnosis
FROM patient AS T1
INNER JOIN examination AS T2 ON T1.id = T2.id
WHERE T2.symptoms IS NOT NULL
  AND T1.birthday =
    (SELECT MAX(birthday)
     FROM patient)
LIMIT 1;`
  - **Reference**: `SELECT T2.Symptoms, T1.Diagnosis FROM Patient AS T1 INNER JOIN Examination AS T2 ON T1.ID = T2.ID WHERE NOT T2.Symptoms IS NULL ORDER BY T1.Birthday DESC NULLS LAST LIMIT 1`
- q1252 (thrombosis_prediction/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Among the patients with a normal Ig G level, how many of them have symptoms?
  - **Hint**: normal Ig G level refers to IGG > 900 and IGG < 2000; have symptoms refers to Symptoms IS NOT NULL;
  - **Generated**: `SELECT COUNT(DISTINCT T1.id)
FROM patient AS T1
JOIN examination AS T2 ON T1.id = T2.id
WHERE T2."aCL IgG" > 900
  AND T2."aCL IgG" < 2000
  AND T2.symptoms IS NOT NULL`
  - **Reference**: `SELECT COUNT(T1.ID) FROM Patient AS T1 INNER JOIN Laboratory AS T2 ON T1.ID = T2.ID INNER JOIN Examination AS T3 ON T3.ID = T2.ID WHERE T2.IGG BETWEEN 900 AND 2000 AND NOT T3.Symptoms IS NULL`
- q1149 (thrombosis_prediction/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Are there more in-patient or outpatient who were male? What is the deviation in percentage?
  - **Hint**: male refers to SEX = 'M'; in-patient refers to Admission = '+'; outpatient refers to Admission = '-'; percentage = DIVIDE(COUNT(ID) where SEX = 'M' and Admission = '+', COUNT(ID) where SEX  = 'M' and 
  - **Generated**: `SELECT COUNT(CASE
                 WHEN p.admission = '+' THEN p.id
             END) AS in_patient_male_count,
       COUNT(CASE
                 WHEN p.admission = '-' THEN p.id
             END) AS out_patient_male_count,
       (COUNT(CASE
                  WHEN p.admission = '+' THEN p.id
     `
  - **Reference**: `SELECT CAST(SUM(CASE WHEN Admission = '+' THEN 1 ELSE 0 END) AS REAL) * 100 / NULLIF(SUM(CASE WHEN Admission = '-' THEN 1 ELSE 0 END), 0) FROM Patient WHERE SEX = 'M'`
- q1185 (thrombosis_prediction/challenging) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: For the patient who was born on 1959/2/18, what is the decrease rate for his/her total cholesterol from November to December in 1981?
  - **Hint**: born on 1959/2/18 refers to Birthday = '1959-02-18'; calculation = DIVISION(SUBTRACT(SUM(Birthday = '1959-02-18' and Date like '1981-11-%' THEN `T-CHO`), SUM(Birthday = '1959-02-18' and Date like '198
  - **Generated**: `WITH PatientCHO AS
  (SELECT laboratory.date,
          laboratory."T-CHO"
   FROM patient
   JOIN laboratory ON patient.id = laboratory.id
   WHERE patient.birthday = '1959-02-18'
     AND ((laboratory.date >= '1981-11-01'
           AND laboratory.date < '1981-12-01')
          OR (laboratory.date`
  - **Reference**: `SELECT CAST((SUM(CASE WHEN T2.date::text LIKE '1981-11-%' THEN T2."T-CHO" ELSE 0 END) - SUM(CASE WHEN T2.date::text LIKE '1981-12-%' THEN T2."T-CHO" ELSE 0 END)) AS REAL) / NULLIF(SUM(CASE WHEN T2.date::text LIKE '1981-12-%' THEN T2."T-CHO" ELSE 0 END), 0) FROM Patient AS T1 INNER JOIN Laboratory AS`
- q1133 (european_football_2/simple) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: How many football players born after the 1990s have the first name "Aaron"?
  - **Hint**: first name "Aaron" refers to player_name LIKE 'Aaron%'; born after the 1990s refers to birthday > '1990'
  - **Generated**: `SELECT COUNT(id)
FROM player
WHERE birthday > '1999-12-31'
  AND player_name ILIKE 'Aaron%';`
  - **Reference**: `SELECT COUNT(id) FROM Player WHERE birthday > '1990' AND player_name LIKE 'Aaron%'`
- q1134 (european_football_2/simple) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What is the difference between players 6 and 23's jumping scores?
  - **Hint**: difference between players 6 and 23's jumping scores refers to SUBTRACT(jumping AND id = 6,jumping AND id = 23)
  - **Generated**: `WITH PlayerLatestJumping AS
  (SELECT pa.player_api_id,
          pa.jumping,
          ROW_NUMBER() OVER (PARTITION BY pa.player_api_id
                             ORDER BY pa.date DESC) AS rn
   FROM player_attributes pa
   WHERE pa.player_api_id IN (6,
                              23))
SELECT A`
  - **Reference**: `SELECT SUM(CASE WHEN t1.id = 6 THEN t1.jumping ELSE 0 END) - SUM(CASE WHEN t1.id = 23 THEN t1.jumping ELSE 0 END) FROM Player_Attributes AS t1`
- q1135 (european_football_2/moderate) F1=0.00 — EX=0, F1=0.00 | actual=4 / expected=4 rows
  - **Q**: Please provide top four football players' IDs who are among the lowest potential players and prefer to use the right foot when attacking.
  - **Hint**: lowest potential players refers to MIN(potential); prefer to use the right foot when attacking refers to preferred_foot = 'right'
  - **Generated**: `SELECT T1.player_api_id
FROM player_attributes AS T1
WHERE T1.preferred_foot = 'right'
GROUP BY T1.player_api_id
ORDER BY MIN(T1.potential) ASC
LIMIT 4`
  - **Reference**: `SELECT id FROM Player_Attributes WHERE preferred_foot = 'right' ORDER BY potential ASC NULLS LAST LIMIT 4`
- q1057 (european_football_2/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Calculate the average home team goal in the 2010/2011 season in the country of Poland.
  - **Hint**: average home team goal = AVG(home_team_goal)= SUM(home_team_goal) / COUNT(DISTINCT Match.id) WHERE name = 'Poland' and season = '2010/2011';
  - **Generated**: `SELECT AVG(M.home_team_goal)
FROM MATCH AS M
JOIN country AS C ON M.country_id = C.id
WHERE M.season = '2010/2011'
  AND C.name = 'Poland';`
  - **Reference**: `SELECT CAST(SUM(t2.home_team_goal) AS REAL) / NULLIF(COUNT(t2.id), 0) FROM Country AS t1 INNER JOIN Match AS t2 ON t1.id = t2.country_id WHERE t1.name = 'Poland' AND t2.season = '2010/2011'`
- q1102 (european_football_2/moderate) F1=0.00 — EX=0, F1=0.00 | actual=0 / expected=1 rows
  - **Q**: For the players who had a 77 points overall rating on 2016/6/23, who was the oldest? Give the name of the player.
  - **Hint**: 77 points overall rating refers to overall_rating = 77; on 2016/6/23 refers to date LIKE '2016-06-23%'; The larger the birthday value, the younger the person is, and vice versa;
  - **Generated**: `SELECT T1.player_name
FROM player AS T1
INNER JOIN player_attributes AS T2 ON T1.player_api_id = T2.player_api_id
WHERE T2.overall_rating = 77
  AND T2.date = '2016-06-23'
ORDER BY T1.birthday ASC
LIMIT 1`
  - **Reference**: `SELECT t1.player_name FROM Player AS t1 INNER JOIN Player_Attributes AS t2 ON t1.player_api_id = t2.player_api_id WHERE SUBSTR(t2."date", 1, 10) = '2016-06-23' AND t2.overall_rating = 77 ORDER BY t1.birthday ASC NULLS FIRST LIMIT 1`
- q1148 (european_football_2/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What is the percentage of players that are under 180 cm who have an overall strength of more than 70?
  - **Hint**: percentage refers to DIVIDE(COUNT(height < 180 AND overall_rating > 70),COUNT(id)) * 100
  - **Generated**: `WITH TotalPlayers AS
  (SELECT COUNT(DISTINCT player_api_id) AS total_count
   FROM player),
     QualifiedPlayers AS
  (SELECT COUNT(DISTINCT p.player_api_id) AS qualified_count
   FROM player AS p
   JOIN player_attributes AS pa ON p.player_api_id = pa.player_api_id
   WHERE p.height < 180
     AN`
  - **Reference**: `SELECT CAST(COUNT(CASE WHEN t2.overall_rating > 70 AND t1.height < 180 THEN t1.id ELSE NULL END) AS REAL) * 100 / NULLIF(COUNT(t1.id), 0) AS percent FROM Player AS t1 INNER JOIN Player_Attributes AS t2 ON t1.player_api_id = t2.player_api_id`
- q1028 (european_football_2/challenging) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: In Scotland Premier League, which away team won the most during the 2010 season?
  - **Hint**: Final result should return the Team.team_long_name; Scotland Premier League refers to League.name = 'Scotland Premier League'; away team refers to away_team_api_id; away team that won the most refers 
  - **Generated**: `SELECT T4.team_long_name
FROM country AS T1
JOIN league AS T2 ON T1.id = T2.country_id
JOIN MATCH AS T3 ON T2.id = T3.league_id
JOIN team AS T4 ON T3.away_team_api_id = T4.team_api_id
WHERE T1.name = 'Scotland'
  AND T2.name = 'Scotland Premier League'
  AND T3.season = '2010/2011'
  AND T3.away_tea`
  - **Reference**: `SELECT teamInfo.team_long_name FROM League AS leagueData INNER JOIN Match AS matchData ON leagueData.id = matchData.league_id INNER JOIN Team AS teamInfo ON matchData.away_team_api_id = teamInfo.team_api_id WHERE leagueData.name = 'Scotland Premier League' AND matchData.season = '2009/2010' AND matc`
- q1076 (european_football_2/challenging) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What is the difference of the average ball control score between Abdou Diallo and Aaron Appindangoye
?
  - **Hint**: difference of the average ball control = SUBTRACT(AVG(ball_control WHERE player_name = 'Abdou Diallo'), AVG(ball_control WHERE player_name = 'Aaron Appindangoye')); AVG(ball_control WHERE player_name 
  - **Generated**: `SELECT ABS(AVG(CASE
                   WHEN T1.player_name = 'Abdou Diallo' THEN T2.ball_control
                   ELSE NULL
               END) - AVG(CASE
                              WHEN T1.player_name = 'Aaron Appindangoye' THEN T2.ball_control
                              ELSE NULL
         `
  - **Reference**: `SELECT CAST(SUM(CASE WHEN t1.player_name = 'Abdou Diallo' THEN t2.ball_control ELSE 0 END) AS REAL) / NULLIF(COUNT(CASE WHEN t1.player_name = 'Abdou Diallo' THEN t2.id ELSE NULL END), 0) - CAST(SUM(CASE WHEN t1.player_name = 'Aaron Appindangoye' THEN t2.ball_control ELSE 0 END) AS REAL) / NULLIF(COU`
- q555 (codebase_community/simple) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What is the average score of the posts owned by the user csgillespie?
  - **Hint**: "csgillespie" is the DisplayName of user; average score refers to AVG(Score)
  - **Generated**: `SELECT AVG(T1.score)
FROM posts AS T1
WHERE T1.ownerdisplayname = 'csgillespie'`
  - **Reference**: `SELECT AVG(T1.Score) FROM posts AS T1 INNER JOIN users AS T2 ON T1.OwnerUserId = T2.Id WHERE T2.DisplayName = 'csgillespie'`
- q549 (codebase_community/simple) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: From which post is the tag "bayesian" excerpted from? Please give the body of the post.
  - **Hint**: "bayesian" is the TagName; excerpt from refers to ExcerptPostId
  - **Generated**: `SELECT T1.body
FROM posts AS T1
WHERE T1.tags LIKE '%<bayesian>%'
LIMIT 1`
  - **Reference**: `SELECT T2.Body FROM tags AS T1 INNER JOIN posts AS T2 ON T2.Id = T1.ExcerptPostId WHERE T1.TagName = 'bayesian'`
- q710 (codebase_community/simple) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: In posts with 1 comment, how many of the comments have 0 score?
  - **Hint**: in posts with 1 comment refers to CommentCount = 1;
  - **Generated**: `SELECT COUNT(T1.id)
FROM comments AS T1
WHERE T1.score = 0
  AND T1.postid IN
    (SELECT postid
     FROM comments
     GROUP BY postid
     HAVING COUNT(id) = 1)`
  - **Reference**: `SELECT COUNT(T1.id) FROM comments AS T1 INNER JOIN posts AS T2 ON T1.PostId = T2.Id WHERE T2.CommentCount = 1 AND T2.Score = 0`
- q685 (codebase_community/moderate) F1=0.00 — EX=0, F1=0.00 | actual=0 / expected=1 rows
  - **Q**: Identify the total views on the post 'Computer Game Datasets'. Name the user who posted it last time.
  - **Hint**: total views refer to ViewCount; Name the user refers to DisplayName; post 'Computer Game Datasets' refers to Text = 'Computer Game Datasets';
  - **Generated**: `SELECT T1.viewcount,
       T2.displayname
FROM posts AS T1
JOIN users AS T2 ON T1.lasteditoruserid = T2.id
WHERE T1.title = 'Computer Game Datasets'`
  - **Reference**: `SELECT T2.ViewCount, T3.DisplayName FROM postHistory AS T1 INNER JOIN posts AS T2 ON T1.PostId = T2.Id INNER JOIN users AS T3 ON T2.LastEditorUserId = T3.Id WHERE T1.Text = 'Computer Game Datasets'`
- q1483 (debit_card_specializing/simple) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: How much did customer 6 consume in total between August and November 2013?
  - **Hint**: Between August And November 2013 refers to Between 201308 And 201311; The first 4 strings of the Date values in the yearmonth table can represent year; The 5th and 6th string of the date can refer to 
  - **Generated**: `SELECT SUM(consumption)
FROM yearmonth
WHERE customerid = 6
  AND date BETWEEN '2013-08' AND '2013-11';`
  - **Reference**: `SELECT SUM(Consumption) FROM yearmonth WHERE CustomerID = 6 AND Date BETWEEN '201308' AND '201311'`
- q1493 (debit_card_specializing/simple) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: In February 2012, what percentage of customers consumed more than 528.3?
  - **Hint**: February 2012 refers to '201202' in yearmonth.date; The first 4 strings of the Date values in the yearmonth table can represent year; The 5th and 6th string of the date can refer to month.
  - **Generated**: `SELECT (SUM(CASE
                WHEN T1.consumption > 528.3 THEN 1
                ELSE 0
            END) * 100.0) / NULLIF(COUNT(T1.customerid), 0)
FROM yearmonth AS T1
JOIN customers AS T2 ON T1.customerid = T2.customerid
WHERE T1.date = '2012-02';`
  - **Reference**: `SELECT CAST(SUM(CASE WHEN Consumption > 528.3 THEN 1 ELSE 0 END) AS REAL) * 100 / NULLIF(COUNT(CustomerID), 0) FROM yearmonth WHERE Date = '201202'`
- q1480 (debit_card_specializing/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: What was the gas consumption peak month for SME customers in 2013?
  - **Hint**: Year 2013 can be presented as Between 201301 And 201312; The first 4 strings of the Date values in the yearmonth table can represent year; The 5th and 6th string of the date can refer to month.
  - **Generated**: `SELECT T2.date
FROM customers AS T1
INNER JOIN yearmonth AS T2 ON T1.customerid = T2.customerid
WHERE T1.segment = 'SME'
  AND SUBSTRING(T2.date, 1, 4) = '2013'
ORDER BY T2.consumption DESC
LIMIT 1`
  - **Reference**: `SELECT SUBSTR(T2.Date, 5, 2) FROM customers AS T1 INNER JOIN yearmonth AS T2 ON T1.CustomerID = T2.CustomerID WHERE SUBSTR(T2.Date, 1, 4) = '2013' AND T1.Segment = 'SME' GROUP BY SUBSTR(T2.Date, 5, 2) ORDER BY SUM(T2.Consumption) DESC NULLS LAST LIMIT 1`
- q1479 (debit_card_specializing/moderate) F1=0.00 — no SQL generated
  - **Q**: Which year recorded the most consumption of gas paid in CZK?
  - **Hint**: The first 4 strings of the Date values in the yearmonth table can represent year.
  - **Reference**: `SELECT SUBSTR(T2.Date, 1, 4) FROM customers AS T1 INNER JOIN yearmonth AS T2 ON T1.CustomerID = T2.CustomerID WHERE T1.Currency = 'CZK' GROUP BY SUBSTR(T2.Date, 1, 4) ORDER BY SUM(T2.Consumption) DESC NULLS LAST LIMIT 1`
- q1531 (debit_card_specializing/moderate) F1=0.33 — EX=0, F1=0.33 | actual=1 / expected=1 rows
  - **Q**: Who is the top spending customer and how much is the average price per single item purchased by this customer? What currency was being used?
  - **Hint**: average price per single item = Total(price) / Total(amount)
  - **Generated**: `SELECT c.customerid,
       c.currency,
       SUM(t.price) / NULLIF(SUM(t.amount), 0) AS average_price_per_single_item
FROM customers AS c
JOIN transactions_1k AS t ON c.customerid = t.customerid
GROUP BY c.customerid,
         c.currency
ORDER BY SUM(t.price) DESC
LIMIT 1`
  - **Reference**: `SELECT T2.CustomerID, SUM(T2.Price / NULLIF(T2.Amount, 0)), T1.Currency FROM customers AS T1 INNER JOIN transactions_1k AS T2 ON T1.CustomerID = T2.CustomerID WHERE T2.CustomerID = (SELECT CustomerID FROM yearmonth ORDER BY Consumption DESC NULLS LAST LIMIT 1) GROUP BY T2.CustomerID, T1.Currency`
- q99 (financial/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Among the accounts who have loan validity more than 12 months, list out the accounts that have the highest approved amount and have account opening date in 1993.
  - **Hint**: Loan validity more than 12 months refers to duration > 12
  - **Generated**: `SELECT T1.account_id
FROM ACCOUNT AS T1
JOIN loan AS T2 ON T1.account_id = T2.account_id
WHERE T2.duration > 12
  AND EXTRACT(YEAR
              FROM T1.date) = 1993
  AND T2.status = 'A'
  AND T2.amount =
    (SELECT MAX(T2.amount)
     FROM ACCOUNT AS T1
     JOIN loan AS T2 ON T1.account_id = T2.`
  - **Reference**: `SELECT T1.account_id FROM loan AS T1 INNER JOIN account AS T2 ON T1.account_id = T2.account_id WHERE TO_CHAR(CAST(T2.date AS TIMESTAMP), 'YYYY') = '1993' AND T1.duration > 12 ORDER BY T1.amount DESC NULLS LAST LIMIT 1`
- q145 (financial/moderate) F1=0.01 — EX=0, F1=0.01 | actual=660 / expected=4484 rows
  - **Q**: Who are the account holder identification numbers whose who have transactions on the credit card with the amount is less than the average, in 1998?
  - **Hint**: Operation = 'VYBER KARTOU' refers to credit card withdrawal
  - **Generated**: `SELECT DISTINCT T1.account_id
FROM disp AS T1
JOIN trans AS T2 ON T1.account_id = T2.account_id
WHERE T2.operation = 'VYBER KARTOU'
  AND EXTRACT(YEAR
              FROM T2.date) = 1998
  AND T2.amount <
    (SELECT AVG(T3.amount)
     FROM trans AS T3
     WHERE T3.operation = 'VYBER KARTOU'
      `
  - **Reference**: `SELECT T1.account_id FROM trans AS T1 INNER JOIN account AS T2 ON T1.account_id = T2.account_id WHERE TO_CHAR(CAST(T1.date AS TIMESTAMP), 'YYYY') = '1998' AND T1.operation = 'VYBER KARTOU' AND T1.amount < (SELECT AVG(amount) FROM trans WHERE TO_CHAR(CAST(date AS TIMESTAMP), 'YYYY') = '1998')`
- q136 (financial/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: Between 1/1/1995 and 12/31/1997, how many loans in the amount of at least 250,000 per account that chose monthly statement issuance were approved?
  - **Hint**: Frequency = 'POPLATEK MESICNE' stands for monthly issurance
  - **Generated**: `SELECT COUNT(T1.loan_id)
FROM loan AS T1
JOIN ACCOUNT AS T2 ON T1.account_id = T2.account_id
WHERE T1.date BETWEEN '1995-01-01' AND '1997-12-31'
  AND T1.amount >= 250000
  AND T2.frequency = 'POPLATEK MESICNE'
  AND T1.status = 'A'`
  - **Reference**: `SELECT COUNT(T1.account_id) FROM account AS T1 INNER JOIN loan AS T2 ON T1.account_id = T2.account_id WHERE T2.date BETWEEN '1995-01-01' AND '1997-12-31' AND T1.frequency = 'POPLATEK MESICNE' AND T2.amount >= 250000`
- q138 (financial/moderate) F1=0.00 — EX=0, F1=0.00 | actual=1 / expected=1 rows
  - **Q**: In the branch where the second-highest number of crimes were committed in 1995 occurred, how many male clients are there?
  - **Hint**: Male refers to gender = 'M'; A15 stands for no. of commited crimes 1995
  - **Generated**: `SELECT COUNT(T1.client_id)
FROM client AS T1
JOIN district AS T2 ON T1.district_id = T2.district_id
WHERE T1.gender = 'M'
  AND T2.district_id =
    (SELECT district_id
     FROM district
     ORDER BY a15 DESC
     OFFSET 1
     LIMIT 1);`
  - **Reference**: `SELECT COUNT(T1.client_id) FROM client AS T1 INNER JOIN district AS T2 ON T1.district_id = T2.district_id WHERE T1.gender = 'M' AND T2.A15 = (SELECT T3.A15 FROM district AS T3 ORDER BY T3.A15 DESC NULLS LAST LIMIT 1 OFFSET 1)`
- q149 (financial/challenging) F1=0.00 — EX=0, F1=0.00 | actual=0 / expected=461 rows
  - **Q**: Please list the account types that are not eligible for loans, and the average income of residents in the district where the account is located exceeds $8000 but is no more than $9000.
  - **Hint**: A11 represents the average salary; Salary and income share the similar meanings; when the account type = 'OWNER', it's eligible for loans
  - **Generated**: `SELECT T1.frequency
FROM ACCOUNT AS T1
JOIN district AS T2 ON T1.district_id = T2.district_id
WHERE T1.frequency != 'OWNER'
GROUP BY T1.frequency
HAVING AVG(T2.a10) BETWEEN 8000 AND 9000;`
  - **Reference**: `SELECT T3.type FROM district AS T1 INNER JOIN account AS T2 ON T1.district_id = T2.district_id INNER JOIN disp AS T3 ON T2.account_id = T3.account_id WHERE T3.type <> 'OWNER' AND T1.A11 BETWEEN 8000 AND 9000`
- q173 (financial/challenging) F1=0.67 — EX=0, F1=0.67 | actual=1 / expected=1 rows
  - **Q**: How often does account number 3 request an account statement to be released? What was the aim of debiting 3539 in total?
  - **Hint**: k_symbol refers to the purpose of payments
  - **Generated**: `SELECT T1.frequency
FROM ACCOUNT AS T1
WHERE T1.account_id = 3`
  - **Reference**: `SELECT T1.frequency, T2.k_symbol FROM account AS T1 INNER JOIN (SELECT account_id, k_symbol, SUM(amount) AS total_amount FROM "order" GROUP BY account_id, k_symbol) AS T2 ON T1.account_id = T2.account_id WHERE T1.account_id = 3 AND T2.total_amount = 3539`