# 9주차 · Kubernetes 첫 배포

8번 「쿠버네티스」 교안에 해당한다. Minikube를 Docker 드라이버로 실행하고 `kubectl`로 클러스터 상태를 확인한다.

```bash
minikube start --driver=docker
kubectl get nodes
kubectl get pods,svc
```

## 확인한 결과

WSL에서 Docker를 찾지 못했을 때 Minikube 상태 확인과 API 서버 연결이 실패했다. Docker 연결을 복구하고 기존 Minikube를 다시 시작해 방명록 Pod 2개와 Redis Pod 1개가 실행되는 것을 확인했다. 방명록은 `NodePort`, Redis는 `ClusterIP` Service를 사용했다.

## 실습에서 확인할 점

Deployment의 replicas에 원하는 Pod 수를 기록하면 Kubernetes가 그 수를 유지한다. Pod를 하나 삭제한 뒤 `kubectl get pods -l app=guestbook -w`를 보면 대체 Pod가 생기는 과정을 관찰할 수 있다. 방명록 접속 장애는 [11주차 기록](../week11/README.md)에 정리했다.
