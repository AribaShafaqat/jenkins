FROM jenkins/jenkins:lts

USER root

# Install Docker CLI and Git
RUN apt-get update &&         apt-get install -y docker.io git &&         rm -rf /var/lib/apt/lists/*

# Install essential plugins (docker-workflow = Docker Pipeline, git, pipeline)
RUN jenkins-plugin-cli --plugins "docker-workflow git workflow-aggregator"

# Allow local file-based SCM checkouts
ENV JAVA_OPTS="-Dhudson.plugins.git.GitSCM.ALLOW_LOCAL_CHECKOUT=true"

# Back to jenkins user by default; we will override user to root in compose for simplicity
USER jenkins
