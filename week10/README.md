# 10주차 · Kubernetes 배포와 서비스

9번 「쿠버네티스 배포와 서비스」와 10번 「왜 굳이」 교안을 정리했다.

## Deployment와 Service

Deployment가 ReplicaSet을 통해 지정한 수의 Pod를 유지한다. Service는 `app: guestbook` 레이블을 가진 Pod를 선택한다. 방명록 Service의 `80`번 포트는 앱의 `5000`번 포트로 연결된다.

```bash
kubectl get deployment,replicaset,pods,svc
kubectl rollout status deployment/guestbook
kubectl rollout history deployment/guestbook
```

## 확인한 결과

설정 변경 뒤 새 Pod가 준비되고 이전 Pod가 차례로 교체되는 과정과 `deployment "guestbook" successfully rolled out` 출력을 확인했다.

이미지를 교체하면 Deployment의 새 리비전이 만들어진다. 로컬 실습에서는 `kubectl rollout undo`로 이전 리비전으로 되돌릴 수 있다. Argo CD에 연결한 뒤에는 [13주차 기록](../week13/README.md)의 Git 기반 절차를 사용한다.
