# KustomizeDemo

Simple Flask app packaged in Docker and configured with Kustomize overlays (dev / prod).

## Project layout

- base/
  - deployment.yaml Deployment + Pod spec
  - service.yaml ClusterIP Service
  - kustomization.yaml base kustomization
- overlays/
  - dev/
    - kustomization.yaml
    - config.properties
  - prod/
    - kustomization.yaml
    - config.properties
- app.py Flask app
- Dockerfile, .dockerignore, .gitignore

## Quick start

Prerequisites:

- Docker (for local image)
- kubectl (v1.14+ includes kustomize) or kustomize CLI
- (optional) kind / minikube for local cluster

Build Docker image

```bash
docker build -t my-sample-app:latest .
```

Run locally

```bash
docker run --rm -p 8080:8080 my-sample-app:latest
# then visit http://localhost:8080
```

Notes: Deployment uses `imagePullPolicy: Never` so either load the image into your local cluster (kind) or change the policy to `IfNotPresent` using:

```bash
minikube image load my-sample-app:ates
```

Kustomize overlays

- Dev overlay: overlays/dev
  - namespace: kustomize
  - configMap from overlays/dev/config.properties
- Prod overlay: overlays/prod
  - namespace: kustomize-prod
  - configMap from overlays/prod/config.properties
  - applies replicas patch (replicas.yaml)

Apply to a cluster

```bash
# apply dev
kubectl apply -k overlays/dev

# apply prod
kubectl apply -k overlays/prod
```

Inspect resources

```bash
kubectl get all -n kustomize
kubectl describe configmap mykustom-map -n kustomize
kubectl get alll -n kustomize-prod
kubectl describe configmap mykustom-map -n kustomize-prod
```

Environment variable

- The Flask app reads COLOR from the ConfigMap (env generator). Default is `blue` if not provided.

Troubleshooting

- If Deployment image isn't found, either change imagePullPolicy or push image to a registry accessible by the cluster.
- Ensure kustomize configMapGenerator env paths are correct relative to the overlay directory.
