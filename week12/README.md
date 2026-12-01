# 12주차 · GitHub Actions와 GHCR

## CI 구성

[워크플로](../.github/workflows/build.yml)는 `main` 대상 PR에서 Ruff, 단위 테스트, 이미지 빌드를 실행한다. 방명록 소스나 워크플로가 `main`에 반영되면 GHCR에 커밋 해시 태그와 `latest`를 게시한다.

## 확인한 결과

- [PR #5](https://github.com/hengky1518/devops/pull/5)에서 코드 검사, 테스트, 빌드가 통과했다.
- 머지 직후 GHCR 게시가 `permission_denied: write_package`로 실패했다. 기존 패키지의 Actions 접근 설정에서 저장소에 쓰기 권한을 부여했다.
- [재실행 성공](https://github.com/hengky1518/devops/actions/runs/46268511390)과 [GHCR 이미지](https://github.com/hengky1518/devops/pkgs/container/guestbook)에서 `85a41cc` 태그 게시를 확인했다.

```bash
cd guestbook
REDIS_HOST='' python -m unittest discover -s tests -v
```
