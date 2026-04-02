#!/bin/bash

echo "Applying ConfigMap..."
kubectl apply -f k8s/configmap.yaml

echo "Applying Deployment..."
kubectl apply -f k8s/deployment.yaml

echo "Applying Service..."
kubectl apply -f k8s/service.yaml

echo "Applying DaemonSet..."
kubectl apply -f k8s/daemonset.yaml

echo "Applying CronJob..."
kubectl apply -f k8s/cronjob.yaml

echo "Waiting for Deployment rollout..."
kubectl rollout status deployment/custom-app-deployment --timeout=120s

echo "Waiting for DaemonSet rollout..."
kubectl rollout status daemonset/log-agent --timeout=120s

echo "Current Pods:"
kubectl get pods

echo "Services:"
kubectl get svc

echo "CronJobs:"
kubectl get cronjob

echo "Deployment complete!"