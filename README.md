# 🎮 Cookie Cats A/B 테스트 분석

모바일 퍼즐 게임 **Cookie Cats**의 A/B 테스트 데이터(90,189명)를 분석하여,
게이트 위치 변경(level 30 → level 40)이 유저 리텐션에 미치는 영향을 검증하는 프로젝트.

## 프로젝트 배경

Cookie Cats는 "connect three" 스타일의 모바일 퍼즐 게임입니다.
게임 진행 중 특정 레벨에서 **게이트**(강제 대기)가 등장하는데,
이 게이트의 위치를 level 30에서 level 40으로 옮기면 유저 리텐션이 어떻게 변하는지 실험한 데이터입니다.

- **대조군 (gate_30)**: 게이트가 level 30에 위치 — 44,700명
- **실험군 (gate_40)**: 게이트가 level 40에 위치 — 45,489명

## 주요 발견

| 지표 | gate_30 | gate_40 | 차이 | 통계적 유의성 |
|------|---------|---------|------|--------------|
| 1일 리텐션 | 44.82% | 44.23% | -0.59%p | 유의하지 않음 (p=0.075) |
| 7일 리텐션 | 19.02% | 18.20% | -0.82%p | **유의함 (p=0.0016)** |

- 7일 리텐션에서 gate_30이 통계적으로 유의하게 높음
- 효과 크기(Cohen's h)는 0.02로 작지만, 대규모 유저 기반에서는 의미 있는 차이
- 세그먼트 분석 결과, Regular 유저(중간 플레이량)에서 gate 위치 변경 영향이 가장 큼

## 분석 구조

###  1. EDA 
- 데이터 로드 및 전처리 (결측치, 중복, 이상치 탐지)
- SRM(Sample Ratio Mismatch) 검정
- sum_gamerounds 분포 분석 (원본 + 로그 변환)
- version별 분포 비교 (박스플롯, 바이올린 플롯)
- Retention 비율 시각화
- Game Rounds와 Retention 관계 탐색
- 상관관계 분석

###  2. A/B 테스트 심화
- Chi-squared test / Z-test (retention_1, retention_7)
- 부트스트랩 신뢰구간 (10,000회 리샘플링)
- 효과 크기 (Cohen's h) 및 검정력 분석 (Power Analysis)
- 유저 세그먼트별 A/B 테스트 (Casual / Regular / Hardcore)
- 종합 의사결정 권고안


## 기술 스택

- **언어**: Python
- **분석**: pandas, numpy, scipy
- **시각화**: matplotlib, seaborn
- **통계 검정**: chi2_contingency, proportions_ztest, bootstrap
- **검정력 분석**: statsmodels (NormalIndPower)

## 데이터셋

- **출처**: [Kaggle - Mobile Games A/B Testing (Cookie Cats)](https://www.kaggle.com/datasets/mursideyarkin/mobile-games-ab-testing-cookie-cats)
- **규모**: 90,189명
- **컬럼**: userid, version, sum_gamerounds, retention_1, retention_7
