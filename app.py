import time
import redis

# Connect to Redis container using its service name 'db'
cache = redis.Redis(host='db', port=6379)


def hit_counter():
    retries = 5
    while True:
        try:
            return cache.incr('hits')
        except redis.exceptions.ConnectionError as exc:
            if retries == 0:
                raise exc
            retries -= 1
            time.sleep(0.5)


if __name__ == "__main__":
    count = hit_counter()
    print(f"---Atomic Habit tracker---")
    print(f"Votes for your new identity: {count}")
