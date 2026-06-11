# Инструкция по заданию 3.1

## Шаг 1: Развернуть Jaeger

```bash
kubectl apply -f Task3/k8s/jaeger.yaml
kubectl rollout status deployment/jaeger
```

## Шаг 2: Собрать Docker-образы внутри minikube

Выполнять из корня репозитория:

```bash
minikube image build -t order-service:latest Task3/services/order-service/
minikube image build -t product-service:latest Task3/services/product-service/
```

Проверить, что образы появились:

```bash
minikube image ls | grep -E "order-service|product-service"
```

## Шаг 3: Развернуть сервисы

```bash
kubectl apply -f Task3/k8s/order-service.yaml
kubectl apply -f Task3/k8s/product-service.yaml
kubectl rollout status deployment/order-service
kubectl rollout status deployment/product-service
```

Проверить, что все поды запущены:

```bash
kubectl get pods
```

## Шаг 4: Пробросить порты (два отдельных терминала)

**Терминал 1 — Jaeger UI:**
```bash
kubectl port-forward svc/jaeger 16686:16686
```

**Терминал 2 — order-service:**
```bash
kubectl port-forward svc/order-service 8080:8080
```

## Шаг 5: Сгенерировать трейс

```bash
curl http://localhost:8080/orders
```

## Шаг 6: Найти трейс в Jaeger UI

1. Открыть браузер: `http://localhost:16686`
2. В левой панели:
   - **Service**: выбрать `order-service`
   - **Operation**: `GET /orders`
   - Нажать **Find Traces**
3. Кликнуть на трейс — откроется детальный вид с 4 спанами в двух сервисах

## Шаг 7: Скриншот

jaeger-tracing.png в корне Task3

## Очистка

```bash
kubectl delete -f Task3/k8s/
```
