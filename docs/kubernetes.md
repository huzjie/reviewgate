# Kubernetes

## 原生清单

```bash
kubectl apply -f deploy/k8s/
```

包含 namespace、configmap、deployment、service、ingress。

## Helm

```bash
helm install reviewgate deploy/helm/reviewgate
# 自定义：
helm install reviewgate deploy/helm/reviewgate \
  --set config.provider=deepseek \
  --set config.apiKey=sk-...
```

## 配置项（values.yaml）

| 键 | 说明 |
|---|---|
| replicaCount | 副本数 |
| image.repository / tag | 镜像 |
| service.type / port | 服务 |
| config.provider / apiKey / baseUrl / model | 运行配置 |
| ingress.enabled / host | Ingress |
