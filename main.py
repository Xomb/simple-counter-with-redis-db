from fastapi import FastAPI
import redis
from datetime import datetime

app = FastAPI()
# Connect to Redis container using its service name 'db'
cache = redis.Redis(host='db', port=6379, decode_responses=True)


@app.get("/")
def read_root():
    # Increment the hit counter atomically
    count = cache.incr('hits')
    return {
        "message": "1% better every day!",
        "votes_for_identity": count,
        "identity": "Python & Container Developer"
    }


@app.get("/habit/{habit_name}")
def track_habit(habit_name: str):
    # Get current timestamp
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Store the habit with timestamp in Redis list
    cache.set(habit_name, now)

    # This is the incementing part for habit completions
    count = cache.incr(f"{habit_name}_count")

    return {
        "habit": habit_name,
        "last_completed": now,
        "total_completions": count,
        "message": f"Great job on completing your habit: {habit_name}!"
    }
