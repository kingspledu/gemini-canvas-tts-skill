# 제작 계기와 출처

2026-11-20 업데이트: 실행은 사용자가 키를 입력하지 않는 Canvas 호스트만 사용한다. 외부 인증 경로로 전환하지 않는다. [모델·음성·감정 안내](model-and-voices.md)에 공식 자료와 모델별 제약을 구분했다. 최신 가이드의 새 모델 태그를 기존 2.5의 보장된 기능으로 간주하지 않는다.

이 스킬은 장별 낭독 HTML 제작 경험을 작품과 독립적으로 재사용하도록 정리했다. 템플릿에는 개별 생성·저장·검증·재시도·MP3 합치기 기능이 포함된다. 특정 작품의 제목·원고·성우표·개인 자격 증명은 기본값으로 포함하지 않는다.

입력 스키마·생성기·검증 스크립트·일반 예제는 패키지에 포함된다. 예제는 사용법을 설명하는 가상 문장이며 실제 작품이나 사용자 원문이 아니다. 과거 프로젝트에만 필요한 일회성 변환 도구는 배포하지 않는다.

공식 기술 참고:

- [Gemini API speech generation](https://ai.google.dev/gemini-api/docs/speech-generation): 모델·음성 설정과 응답 형식 확인.
- [Google Cloud Gemini-TTS 문서](https://docs.cloud.google.com/text-to-speech/docs/gemini-tts): 음성 생성과 PCM/WAV 형식 참고. Cloud와 Gemini API의 엔드포인트·인증은 서로 바꿔 쓰지 않는다.
- [Google Gemini TTS 업데이트](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-2-5-text-to-speech/): 자연어 연기 지시의 배경.

문서의 최신 모델 소개가 달라져도 요청된 `gemini-2.5-flash-preview-tts`를 자동으로 다른 모델로 바꾸지 않는다. Canvas의 키 없는 요청 지원은 이 문서들만으로 보증되지 않으므로 실제 사용 환경에서 확인한다.
