### KServe
## install cert-manager
`helm repo add jetstack https://charts.jetstack.io --force-update

helm install \
  cert-manager jetstack/cert-manager \
  --namespace cert-manager \
  --create-namespace \
  --version v1.20.2 \
  --set crds.enabled=true
`
# install CRD into kserve namespace
`kubectl create namespace kserve

helm install kserve-crd oci://ghcr.io/kserve/charts/kserve-crd \
  --version v0.16.0 \
  -n kserve \
  --wait
`

# Testing

`curl -s -X POST http://localhost:8088/v1/models/intent-developer:predict \
  -H "Content-Type: application/json" \
  -d '{"detail":["PHP]}' | jq
  `