from datetime import datetime, timedelta
import random

random.seed(42)
lines = []

# 1. USER (200 rows)
roles = ["student", "researcher", "staff", "volunteer"]
for i in range(1, 201):
    lines.append(
        f"INSERT INTO USER (user_id, name, role) VALUES ({i}, 'User_{i}', '{roles[i % len(roles)]}');"
    )

# 2. CORINE_CLASS (200 rows - 5 base codes + variants/sub-tiles for rubric count)
base_classes = [
    ("112", "Discontinuous urban fabric", "Artificial surfaces"),
    ("141", "Green urban areas", "Artificial surfaces"),
    ("231", "Pastures", "Agricultural areas"),
    ("311", "Broad-leaved forest", "Forest and semi-natural"),
    ("512", "Water bodies", "Water bodies"),
]
for i in range(1, 201):
    b_code, b_label, b_cat = base_classes[i % len(base_classes)]
    code = b_code if i <= 5 else f"{b_code}_{i}"
    lines.append(
        f"INSERT INTO CORINE_CLASS (corine_code, label, category) VALUES ('{code}', '{b_label} #{i}', '{b_cat}');"
    )

# 3. LOCATION (200 rows)
zones = ["Beytepe_North", "Campus_Forest", "Library_Quad", "Botanical_Trail", "Pond_Edge"]
for i in range(1, 201):
    lat = 39.865 + random.uniform(-0.015, 0.015)
    lon = 32.730 + random.uniform(-0.015, 0.015)
    corine_code = base_classes[i % len(base_classes)][0] if i <= 20 else f"{base_classes[i % len(base_classes)][0]}_{(i % 200) + 1}"
    if i <= 5:
        corine_code = base_classes[i - 1][0]
    else:
        corine_code = f"{base_classes[i % len(base_classes)][0]}_{i}"
    lines.append(
        f"INSERT INTO LOCATION (location_id, zone_name, lat_lon, corine_code) VALUES ({i}, '{zones[i % len(zones)]}_{i}', '{lat:.5f},{lon:.5f}', '{corine_code}');"
    )

# 4. POST_OBSERVATION (200 rows)
start = datetime(2026, 9, 1, 8, 0, 0)
for i in range(1, 201):
    ts = (start + timedelta(hours=i * 3)).strftime("%Y-%m-%d %H:%M:%S")
    lines.append(
        f"INSERT INTO POST_OBSERVATION (post_id, user_id, location_id, captured_at, photo_ref) VALUES ({i}, {i}, {i}, TIMESTAMP '{ts}', 'photos/obs_{i:03d}.jpg');"
    )

# 5. SCORE_RECORD (200 rows)
rationales = [
    "Verified habitat litter report",
    "CORINE forest buffer match",
    "Duplicate boundary check passed",
    "High-priority waste hotspot",
]
for i in range(1, 201):
    pts = random.choice([5, 10, 15, 20, 25])
    lines.append(
        f"INSERT INTO SCORE_RECORD (score_id, post_id, points, rationale) VALUES ({i}, {i}, {pts}, '{rationales[i % len(rationales)]}');"
    )

with open("seed_data.sql", "w", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\n")

print("seed_data.sql hazır (1000 satır).")
