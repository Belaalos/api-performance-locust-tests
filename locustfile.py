"""Small load test for the public JSONPlaceholder API.

Kept light on purpose (this is a free shared service): a handful of users and a
short run. The point is to show how I set up users, tasks, checks and
thresholds, not to push the service.
"""
import random

from locust import HttpUser, between, events, task


class BrowsingUser(HttpUser):
    host = "https://jsonplaceholder.typicode.com"
    wait_time = between(1, 2)

    @task(5)
    def list_posts(self):
        with self.client.get("/posts", name="GET /posts", catch_response=True) as resp:
            if resp.status_code != 200:
                resp.failure(f"status {resp.status_code}")
            elif len(resp.json()) != 100:
                resp.failure("expected 100 posts")

    @task(3)
    def read_one_post(self):
        post_id = random.randint(1, 100)
        with self.client.get(f"/posts/{post_id}", name="GET /posts/[id]", catch_response=True) as resp:
            if resp.status_code != 200 or resp.json().get("id") != post_id:
                resp.failure("wrong post returned")

    @task(2)
    def comments_of_post(self):
        post_id = random.randint(1, 100)
        self.client.get(f"/posts/{post_id}/comments", name="GET /posts/[id]/comments")

    @task(1)
    def create_post(self):
        with self.client.post(
            "/posts",
            json={"title": "load test", "body": "hello", "userId": 1},
            name="POST /posts",
            catch_response=True,
        ) as resp:
            if resp.status_code != 201:
                resp.failure(f"status {resp.status_code}")


@events.quitting.add_listener
def check_thresholds(environment, **kwargs):
    """Fail the run (exit code 1) when the simple thresholds are not met."""
    stats = environment.stats.total
    if stats.fail_ratio > 0.01:
        print(f"FAILED: error rate {stats.fail_ratio:.1%} is above 1%")
        environment.process_exit_code = 1
    elif stats.get_response_time_percentile(0.95) > 1500:
        print("FAILED: 95th percentile above 1500 ms")
        environment.process_exit_code = 1
    else:
        print("Thresholds OK: error rate <= 1% and p95 <= 1500 ms")
