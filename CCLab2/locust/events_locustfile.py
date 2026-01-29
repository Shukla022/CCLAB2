from locust import HttpUser, task, between
import random

class EventsUser(HttpUser):
    wait_time = between(1, 3)

    users = [f"locust_user_{i}" for i in range(100)]

    def on_start(self):
        self.username = random.choice(self.users)

    @task(3)
    def view_events(self):
        self.client.get(
            "/events",
            params={"user": self.username},
            name="/events"
        )
