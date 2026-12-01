# 2주차 · 실습 환경과 Git 버전 관리

## 학습 내용

Windows에 WSL2와 Ubuntu를 준비한다. WSL에서 Windows의 C 드라이브는 `/mnt/c` 아래에서 접근한다. 가상 머신은 게스트 운영체제를 별도로 실행하고 컨테이너는 호스트의 커널을 공유한다.

## Git 실습

작업 위치를 확인하고 변경을 스테이징한 뒤 커밋으로 남긴다. `git push`를 실행하면 로컬의 커밋을 원격 저장소에 반영할 수 있다.

```bash
pwd
ls
git status
git add week02/text.txt
git log --oneline
```

## 확인한 결과

[text.txt](text.txt)에 작성한 `Hello, DevOps!`가 저장소에 남아 있다.
