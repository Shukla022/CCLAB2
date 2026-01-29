from locust import HttpUser, task, between
import random

class MyEventsUser(HttpUser):
    wait_time = between(1, 3)

    users = [f"locust_user_{i}" for i in range(200)]

    def on_start(self):
        self.username = random.choice(self.users)

    @task(3)
    def view_my_events(self):
        self.client.get(
            "/my-events",
            params={"user": self.username},
            name="/my-events"
        )
