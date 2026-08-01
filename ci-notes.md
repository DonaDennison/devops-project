# CI Setup Notes

The continuous integration pipeline will:

- Run when code is pushed to main or a feature branch.
- Build the Docker image using the Git commit hash.
- Run tests before pushing the image.
- Use GitHub Secrets for Docker Hub credentials.