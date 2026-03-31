"""
Cookie Cats 분석 공용 유틸리티 함수
"""
import matplotlib
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import platform

# macOS 한글 폰트 파일 경로 (직접 등록용)
_MACOS_FONT_PATH = "/System/Library/Fonts/AppleSDGothicNeo.ttc"


def setup_korean_font():
    """운영체제에 맞는 한글 폰트 설정"""
    system = platform.system()

    if system == "Darwin":  # macOS — .ttc 직접 등록
        import os
        if os.path.exists(_MACOS_FONT_PATH):
            fm.fontManager.addfont(_MACOS_FONT_PATH)
            chosen = "Apple SD Gothic Neo"
            matplotlib.rc("font", family=chosen)
            print(f"[폰트] '{chosen}' 설정 완료")
        else:
            chosen = _fallback_font(["AppleGothic", "Arial Unicode MS"])
    elif system == "Windows":
        chosen = _fallback_font(["Malgun Gothic", "맑은 고딕"])
    else:  # Linux
        chosen = _fallback_font(["NanumGothic", "NanumBarunGothic", "UnDotum"])

    matplotlib.rcParams["axes.unicode_minus"] = False
    return chosen


def _fallback_font(candidates):
    available = {f.name for f in fm.fontManager.ttflist}
    for font in candidates:
        if font in available:
            matplotlib.rc("font", family=font)
            print(f"[폰트] '{font}' 설정 완료")
            return font
    print("[폰트] 한글 폰트를 찾지 못했습니다. 영문으로 표시됩니다.")
    return None


def save_fig(fig, filename: str, outputs_dir: str = "../outputs", dpi: int = 150):
    """figure를 outputs 폴더에 PNG로 저장"""
    import os
    os.makedirs(outputs_dir, exist_ok=True)
    path = os.path.join(outputs_dir, filename)
    fig.savefig(path, dpi=dpi, bbox_inches="tight")
    print(f"[저장] {path}")
    return path
