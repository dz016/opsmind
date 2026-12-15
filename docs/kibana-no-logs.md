# Kibana shows no logs (ELK pipeline)

The application runs, but Kibana Discover shows no documents, or Elasticsearch has no `opsmind-*` index.

## Diagnose along the pipeline
1. App: does it print JSON lines? `kubectl logs deploy/opsmind`
2. Filebeat: `kubectl logs -l app=filebeat -n kube-system` for connection errors.
3. Logstash: `docker logs logstash` for beats input and output errors.
4. Elasticsearch: `curl localhost:9200/_cat/indices?v` and look for `opsmind-`.

## Fixes
- Filebeat cannot reach Logstash: from minikube use `host.minikube.internal:5044` and make sure port 5044 is published.
- Create a data view in Kibana (Stack Management, Data Views) for `opsmind-*` with `@timestamp` as the time field.
- Widen the Kibana time range to "Last 24 hours".
- Elasticsearch red or exited: check memory, set `ES_JAVA_OPTS=-Xms1g -Xmx1g`.
