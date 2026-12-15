# Docker build fails or no space left on device

`docker build` fails with "no space left on device", pip or npm install errors, or very slow builds.

## Disk space
- See usage: `docker system df`
- Clean unused data: `docker system prune -af` and `docker builder prune -af`
- Docker Desktop: increase the disk image size in Settings, Resources.

## Slow builds and cache
- Copy `requirements.txt` and install dependencies before copying source code, so code changes do not reinstall packages.
- Add a `.dockerignore` for `.git`, `.venv` and build outputs.

## Docker login errors on macOS in Jenkins
"error storing credentials" or "keychain" errors happen because Jenkins cannot use the macOS keychain. Use a separate `DOCKER_CONFIG` directory with a plain `config.json` for the push step.
