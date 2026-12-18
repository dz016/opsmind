# Expired TLS certificate (HTTPS errors)

Browsers or clients report `certificate has expired`, `x509: certificate has expired or is not yet valid`, `NET::ERR_CERT_DATE_INVALID` or `SSL certificate problem`. HTTPS stops working because the TLS certificate is past its expiry date.

## Diagnose
1. Check the dates the server presents: `openssl s_client -connect <host>:443 -servername <host> </dev/null 2>/dev/null | openssl x509 -noout -dates`
2. Check the certificate stored in the cluster: `kubectl get secret <tls-secret> -o jsonpath='{.data.tls\.crt}' | base64 -d | openssl x509 -noout -enddate`
3. If cert-manager issues the certificate, check its status: `kubectl get certificate -A` and `kubectl describe certificate <name>`
4. Check the clock of the machine: `date`. A wrong system clock can make a valid certificate look expired or not yet valid.

## Fix
- Certificate managed by cert-manager: look at the events in `kubectl describe certificate <name>`, fix the reported error (for example a failed challenge), then delete the secret so it is issued again: `kubectl delete secret <tls-secret>`
- Certificate managed by hand: get a new certificate and key, then update the secret: `kubectl create secret tls <tls-secret> --cert=tls.crt --key=tls.key --dry-run=client -o yaml | kubectl apply -f -`
- Wrong system clock: correct the time (enable automatic time sync) and repeat the check.
- Prevent it next time: renew the certificate before it expires. Set a reminder or an alert at least 14 days before the expiry date.
