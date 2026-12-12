# Lab: L7 load balancing with nginx
Run: `docker compose up -d`, then `for i in $(seq 12); do curl -s localhost:8080; done | sort | uniq -c`
1. Weights: app3 should get about half the requests.
2. Failure: `docker compose stop app2`, repeat the curl loop. Traffic shifts to the others after a few failed attempts. This is passive health checking.
3. Strategy: add `least_conn;` or `ip_hash;` inside `upstream`, run `docker compose restart lb`, and compare. Which gives sticky sessions?
4. Interview question: the LB itself is now a single point of failure. How would you fix it? (Answer in site/index.html, Module 03.)
