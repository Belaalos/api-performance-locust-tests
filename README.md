# API load test with Locust

![CI](https://github.com/Belaalos/api-performance-locust-tests/actions/workflows/load-test.yml/badge.svg)

A small performance test for the public [JSONPlaceholder](https://jsonplaceholder.typicode.com) API, written in Python with [Locust](https://locust.io). It is my first performance testing project, so I kept it simple and readable.

![Locust report](docs/report.png)

## What it does

- Simulates 5 users browsing the API: list posts, read one post, read comments, create a post
- Tasks are weighted (listing is most common, creating is rare), with 1 to 2 seconds of think time
- Each request has a check on status code and on the response content
- At the end it applies two thresholds and exits with code 1 if they fail: error rate under 1% and 95th percentile under 1500 ms

## Result of my run (5 users, 30 seconds)

| | |
|---|---|
| Requests | 93 |
| Failures | 0 |
| Median response time | 15 ms |
| 95th percentile | 120 ms |
| Max | 270 ms |

The full report is in [results/report.html](results/report.html) (download it and open in a browser). Numbers change from run to run; this is the run I did on 26 Nov 2026.

## Run it

```bash
git clone https://github.com/Belaalos/api-performance-locust-tests.git
cd api-performance-locust-tests
pip install -r requirements.txt
locust -f locustfile.py --headless -u 5 -r 1 -t 30s --csv results/run --html results/report.html
```

Or run `locust -f locustfile.py` and open http://localhost:8089 to use the web UI.

## A note on load

JSONPlaceholder is a free shared service, so the load is deliberately small. Please do not raise the user count much if you run it.

Belal Magdy | QA | [LinkedIn](https://www.linkedin.com/in/belal-magdy-23sep2001)
