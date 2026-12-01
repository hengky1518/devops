# 13주차 · Argo CD와 GitOps

## 배포 흐름

GitHub Actions가 방명록 이미지를 GHCR에 게시한다. 배포할 이미지 태그를 Git의 [Deployment](../guestbook/k8s/deployment.yaml)에 기록하면, [Argo CD Application](../argocd-application.yaml)이 `main`의 매니페스트를 읽어 클러스터에 반영한다.

## 확인한 결과

- [PR #6](https://github.com/hengky1518/devops/pull/6)의 GitOps 구성이 `main`에 반영됐다.
- 방명록 Application이 `Synced / Healthy`였고, 실행 중인 Deployment 이미지가 `ghcr.io/hengky1518/guestbook:85a41cc`임을 확인했다.
- 브라우저에서 Redis를 사용하는 방명록에 글을 등록하고 조회했다. `kubectl top pods`에서 방명록 Pod 2개의 CPU는 각각 `1m`, 메모리는 `26Mi`와 `27Mi`였다.

```bash
kubectl get applications.argoproj.io -n argocd
kubectl get deployment guestbook -o jsonpath='{.spec.template.spec.containers[0].image}{"\n"}'
kubectl top pods -l app=guestbook
```

## 교안의 추가 관찰 항목

Git의 replicas 변경 반영, `selfHeal`을 통한 수동 변경 복구, `prune`에 의한 리소스 삭제, `git revert` 롤백이 실습 항목이다. 교안 실습 5에서는 방명록 제목에 `CI/CD`를 붙인 뒤 새 이미지를 빌드·게시하고, 태그 변경을 Argo CD가 적용하면 브라우저에서 바뀐 제목을 확인한다. 제목 변경 이미지의 배포는 위 `85a41cc` 실행 결과에 포함되지 않는다. Prometheus·Grafana 대시보드 조회는 교안의 별도 모니터링 실습이다.

프로젝트의 시작 방법과 장애 기록은 [프로젝트 README](../project/README.md)에 정리했다.
