-- Q1: En cok puan ureten CORINE siniflari (SDG 15 / habitat onceligi)
SELECT c.corine_code, c.category, COUNT(p.post_id) AS obs_count, SUM(s.points) AS total_points
FROM CORINE_CLASS c
JOIN LOCATION l ON l.corine_code = c.corine_code
JOIN POST_OBSERVATION p ON p.location_id = l.location_id
JOIN SCORE_RECORD s ON s.post_id = p.post_id
GROUP BY c.corine_code, c.category
ORDER BY total_points DESC;

-- Q2: Kullanici rollerine gore ortalama puan ve gozlem sayisi
SELECT u.role, COUNT(p.post_id) AS total_posts, ROUND(AVG(s.points), 2) AS avg_points
FROM USER u
JOIN POST_OBSERVATION p ON p.user_id = u.user_id
JOIN SCORE_RECORD s ON s.post_id = p.post_id
GROUP BY u.role
ORDER BY total_posts DESC;

-- Q3: En yuksek puanli 10 gozlem ve konum bilgisi
SELECT p.post_id, l.zone_name, c.corine_code, s.points, s.rationale
FROM POST_OBSERVATION p
JOIN LOCATION l ON l.location_id = p.location_id
JOIN CORINE_CLASS c ON c.corine_code = l.corine_code
JOIN SCORE_RECORD s ON s.post_id = p.post_id
ORDER BY s.points DESC
LIMIT 10;

-- Q4: Puanlanmamis veya eksik kayit kontrolu (veri kalitesi)
SELECT COUNT(*) AS missing_score_count
FROM POST_OBSERVATION p
LEFT JOIN SCORE_RECORD s ON s.post_id = p.post_id
WHERE s.score_id IS NULL;

-- Q5: Gunluk gozlem yogunlugu (zaman serisi / SDG 11 izleme)
SELECT DATE(captured_at) AS obs_date, COUNT(*) AS daily_observations
FROM POST_OBSERVATION
GROUP BY DATE(captured_at)
ORDER BY obs_date;
