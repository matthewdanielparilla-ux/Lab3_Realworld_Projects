from media_engine import run_stream 

SEED_NUM = 0
FAVORITE_ARTIST = "METALLICA"

CONTROL_NUM = max(1, SEED_NUM)

limit = CONTROL_NUM + len(FAVORITE_ARTIST)

total, records = run_stream(limit)

print("Total Plays:", total)
print("Records Processed:", records)