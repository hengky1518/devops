# 방명록 DevOps 프로젝트

Flask 방명록을 Redis와 함께 Kubernetes에 배포한 프로젝트다. GitHub Actions로 이미지를 빌드해 GHCR에 게시하고 Argo CD로 배포 설정을 동기화한다.

## 저장소 구성

| 경로 | 역할 |
| --- | --- |
| [`guestbook/`](../guestbook/) | Flask 앱, Dockerfile, Compose |
| [`guestbook/k8s/`](../guestbook/k8s/) | 방명록과 Redis의 Deployment와 Service, ConfigMap |
| [`build.yml`](../.github/workflows/build.yml) | 린트, 단위 테스트, 이미지 빌드 및 게시 |
| [`argocd-application.yaml`](../argocd-application.yaml) | Argo CD가 읽을 브랜치와 배포 경로 |

## 로컬에서 확인

Docker·Minikube·kubectl을 준비한다. 새 클러스터에는 Redis와 방명록이 참조하는 `guestbook-secret`을 먼저 만들어야 한다. Secret에 넣을 키는 `REDIS_PASSWORD`다. 아래 명령은 실습용 Minikube를 직접 띄울 때 사용한다.

```bash
minikube start --driver=docker
kubectl apply -f guestbook/k8s/
kubectl rollout status deployment/guestbook --timeout=90s
kubectl port-forward svc/guestbook 18080:80
```

포트 포워딩을 유지한 채 브라우저에서 `http://localhost:18080`을 열어 글 등록과 조회를 확인한다.

## 실제 확인 결과

- GitHub Actions에서 테스트 및 이미지 게시를 확인했다.
- Argo CD에서 `Synced / Healthy`, Deployment에서 이미지 `85a41cc`를 확인했다.
- 브라우저에서 방명록 글을 등록하고 조회했다. `kubectl top pods`에서 CPU와 메모리도 조회했다.

방명록이 뜨지 않았던 Redis 포트 환경변수 충돌은 [11주차 장애 기록](../week11/README.md)에, 배포와 모니터링 확인 방법은 [13주차 기록](../week13/README.md)에 정리했다.
