# Jenkins build does not trigger on git push (GitHub webhook)

You push to GitHub but Jenkins does not start a build, even though "GitHub hook trigger for GITScm polling" is enabled.

## Diagnose
1. In GitHub open Settings, Webhooks, the webhook, then Recent Deliveries. A red mark shows the HTTP error.
2. The payload URL must end with `/github-webhook/` (with the trailing slash).
3. Jenkins on a laptop is not reachable from GitHub. Expose it with `ngrok http 8080` and use the https ngrok URL.

## Fixes
- Update the webhook URL every time ngrok restarts, because the free URL changes.
- Content type: `application/json`, event: "Just the push event".
- The job must have run once manually so Jenkins knows the repository.
- In the Jenkinsfile use `triggers { githubPush() }`.
- Fallback: enable "Poll SCM" with `H/2 * * * *`.
