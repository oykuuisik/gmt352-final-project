CREATE TABLE USER (
    user_id INT PRIMARY KEY,
    name VARCHAR(100),
    role VARCHAR(30)
);

CREATE TABLE CORINE_CLASS (
    corine_code VARCHAR(10) PRIMARY KEY,
    label VARCHAR(120),
    category VARCHAR(60)
);

CREATE TABLE LOCATION (
    location_id INT PRIMARY KEY,
    zone_name VARCHAR(100),
    lat_lon VARCHAR(50),
    corine_code VARCHAR(10) REFERENCES CORINE_CLASS(corine_code)
);

CREATE TABLE POST_OBSERVATION (
    post_id INT PRIMARY KEY,
    user_id INT REFERENCES USER(user_id),
    location_id INT REFERENCES LOCATION(location_id),
    captured_at TIMESTAMP,
    photo_ref VARCHAR(150)
);

CREATE TABLE SCORE_RECORD (
    score_id INT PRIMARY KEY,
    post_id INT UNIQUE REFERENCES POST_OBSERVATION(post_id),
    points INT,
    rationale VARCHAR(200)
);
