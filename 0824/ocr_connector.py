"""OCR 엔진 연결 지점.

백엔드 담당자는 ``recognize`` 함수의 본문만 Tesseract
``image_to_data`` 호출로 교체하면 된다.
"""
from __future__ import annotations

import os
from typing import TypedDict

import numpy as np


class OCRToken(TypedDict):
    text: str
    confidence: float
    bbox: dict[str, int]


def recognize(image: np.ndarray) -> list[OCRToken]:
    """전처리 흑백 이미지에서 토큰을 반환한다. 현재는 빈 연결 구현이다.

    bbox 좌표는 image 기준 절대 픽셀이다. 별도 프로세스에서 실행되므로
    전역 소켓이나 DB 객체를 참조하면 안 된다.
    """
    # 실제 OCR 연결 전 UI/프로토콜 검증용. PowerShell에서
    # ``$env:OCR_DEMO='1'; python server.py`` 로만 활성화한다.
    if os.getenv("OCR_DEMO") == "1":
        h, w = image.shape[:2]
        return [
            {"text": "Stream", "confidence": 96.4,
             "bbox": {"x": int(w * .12), "y": int(h * .26),
                      "w": int(w * .25), "h": int(h * .10)}},
            {"text": "OCR", "confidence": 93.8,
             "bbox": {"x": int(w * .42), "y": int(h * .26),
                      "w": int(w * .18), "h": int(h * .10)}},
        ]
    return []
