\# 📈 2026 AI 주식 대시보드 (AI Stock Dashboard)



FastAPI와 Echarts를 활용하여 구축한 개인용 주식 분석 및 포트폴리오 관리 대시보드입니다.



\## ✨ 주요 기능

\* \*\*실시간 주가 차트\*\*: yfinance 데이터를 활용한 일봉/주봉/월봉 및 15분봉 차트 제공

\* \*\*AI 보조 지표\*\*: SMA(이동평균선) 및 자체 추세 채널(지지선/저항선) 시각화

\* \*\*포트폴리오 관리\*\*: 보유 종목 등록, 평단가 및 수익률 실시간 원화(₩) 환산

\* \*\*매매 알람 팝업\*\*: 현재가가 지지선/저항선에 근접 시 매수/매도 타이밍 알림 제공



\## 🛠️ 기술 스택

\* \*\*Backend\*\*: Python, FastAPI, yfinance, Pandas, Numpy

\* \*\*Frontend\*\*: HTML/CSS/JS, Apache Echarts



\## 🚀 실행 방법

1\. 저장소 클론 및 패키지 설치

\\`\\`\\`bash

git clone https://github.com/본인아이디/저장소이름.git

cd 저장소이름

pip install -r requirements.txt

\\`\\`\\`



2\. 백엔드 서버 실행

\\`\\`\\`bash

uvicorn main:app --reload

\\`\\`\\`



3\. 브라우저에서 `index.html` 파일을 열어 대시보드 확인

