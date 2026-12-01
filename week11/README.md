# 11주차 · Kubernetes 설정과 상태 점검

## 설정

`guestbook-config` ConfigMap으로 제목과 Redis 주소·포트를 지정하고, `guestbook-secret` Secret에서 Redis 비밀번호를 읽는다. Liveness Probe는 `/healthz`, Readiness Probe는 `/readyz`를 호출한다.

## Redis 포트 오류와 해결

1. 포트 포워딩 요청은 들어왔지만 Pod의 `5000`번 포트 연결이 거부됐다.
2. `kubectl logs -l app=guestbook --prefix --tail=12`에서 두 Pod가 `REDIS_PORT`를 정수로 바꾸다 `ValueError`를 내는 것을 확인했다.
3. Redis Service가 자동으로 주입한 값은 `tcp://…:6379` 형식이었다. 방명록은 `6379`처럼 숫자 포트를 기대했다.
4. `enableServiceLinks: false`로 자동 주입을 끄고 ConfigMap과 Secret을 `envFrom`으로 연결했다.

## 확인한 결과

롤아웃이 성공했고, `printenv REDIS_HOST REDIS_PORT`에서 `redis`, `6379`가 나왔다. 두 Pod 로그에서 Redis 연결 성공과 Flask의 `5000`번 포트 기동을 확인했다.

```bash
kubectl rollout status deployment/guestbook --timeout=90s
kubectl exec deployment/guestbook -- printenv REDIS_HOST REDIS_PORT
kubectl logs -l app=guestbook --prefix --tail=15
```
