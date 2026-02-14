# Jenkins ⇄ Docker ⇄ Flask (All Local) — Quickstart

This project demonstrates a local CI/CD pipeline:
- Edit code in VS Code → commit to a **local Git repo**
- **Jenkins** (running in Docker) detects the commit (Poll SCM) and runs a Pipeline (`Jenkinsfile`)
- Pipeline builds a Docker image and **deploys** the Flask app as a container on your machine

## Folder layout
```
jenkins-flask-local/
├─ app/                # Flask app + Dockerfile + Jenkinsfile (the repo Jenkins builds)
│  ├─ app.py
│  ├─ requirements.txt
│  ├─ Dockerfile
│  └─ Jenkinsfile
├─ jenkins/            # Custom Jenkins image (adds Docker CLI + plugins)
│  └─ Dockerfile
└─ docker-compose.yml  # Starts Jenkins container
```

## 0) Prereqs
- Docker Desktop (Windows) installed and running
- Git installed (so you can init/commit locally)

## 1) Start Jenkins (in Docker)
In a terminal, `cd` into the **jenkins-flask-local** folder and run:
```bash
docker compose up -d
```
This builds a custom Jenkins image (with Docker CLI preinstalled) and runs Jenkins on http://localhost:8080

Grab the **initial admin password** from container logs:
```bash
docker logs jenkins | grep -A2 "Please use the following password" -n || docker logs jenkins
```
Or open Docker Desktop → Containers → jenkins → **Logs** (you’ll see the password there).

## 2) Finish Jenkins setup
- Open http://localhost:8080
- Paste the initial admin password → Install **Suggested plugins**
- Create the first admin user
- Ensure the **Docker Pipeline** and **Git** plugins are installed (they are included in this image; you can confirm in *Manage Jenkins → Plugins*)

## 3) Initialize the local Git repo for the app
In a terminal:
```bash
cd app
git init
git add .
git commit -m "Initial commit: Flask app + Dockerfile + Jenkinsfile"
```

## 4) Create a Pipeline job in Jenkins
- In Jenkins → **New Item** → name: `demo-flask-pipeline` → type: **Pipeline**
- In *Build Triggers*, tick **Poll SCM** and set schedule to `H/2 * * * *` (checks roughly every 2 minutes)
- In *Pipeline* section:
  - **Definition**: Pipeline script from SCM
  - **SCM**: Git
  - **Repository URL**: `file:///repos/app`   ← local path mounted into Jenkins
  - **Branch**: `*/master` (or `*/main` depending on your git branch)
  - **Script Path**: `Jenkinsfile`

Save, then click **Build Now** once to run the first pipeline.

## 5) Verify deployment
When the pipeline completes, open: http://localhost:5000
You should see: “Hello from Flask + Jenkins CI/CD!” (or “Deployed by Jenkins!” depending on step).

## 6) Make a change and watch auto-update
- Edit `app/app.py` message
- Commit the change:
  ```bash
  git add app.py
  git commit -m "Change homepage message"
  ```
- Jenkins will pick it up via Poll SCM and redeploy a fresh container.
  (Or click **Build Now** to trigger manually.)

## Notes / Troubleshooting
- We run Jenkins **as root** inside the container so it can talk to `/var/run/docker.sock` easily on Windows.
- If port 5000 is busy, edit the `docker run` line in `Jenkinsfile` to another host port (e.g., `-p 5001:5000`).
- If your repo’s default branch is `main`, change the branch in the Jenkins job to `*/main`.
- To reset Jenkins, `docker compose down -v` (removes the `jenkins_home` volume; you’ll set up again).

## Stop / Clean
```bash
docker compose down
docker rm -f demo-flask || true
```
