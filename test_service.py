from ai_client import fake_ai
from config import TONES
from service import count_chars, parse_ai_response, rewrite_bio


def test_tones_all_included():
    for tone in ["正式", "親切", "簡潔", "熱情", "謙虛", "自信"]:
        assert tone in TONES


def test_count_chars_ignores_whitespace():
    assert count_chars("a b\nc") == 3


def test_parse_ai_response_ok():
    raw = "改寫：\n這是改寫結果。\n建議：第一條\n建議：第二條\n建議：第三條"
    ok, rewritten, suggestions = parse_ai_response(raw)
    assert ok is True
    assert "這是改寫結果。" in rewritten
    assert "第一條" in suggestions


def test_rewrite_bio_with_fake_ai():
    sample = "我是一個喜歡寫程式的學生，平時會做各種小專題來練習後端與資料庫設計，希望能透過這次機會學到更多實務經驗並為團隊貢獻心力。"
    msg, rewritten, suggestions = rewrite_bio(sample, "正式", ai_fn=fake_ai)
    assert "改寫完成" in msg
    assert rewritten != ""
    assert suggestions != ""


def test_rewrite_bio_too_short():
    msg, rewritten, suggestions = rewrite_bio("太短了", "正式", ai_fn=fake_ai)
    assert "太短" in msg
    assert rewritten == ""