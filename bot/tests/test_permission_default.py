"""권한 우회는 켜야만 쓴다(2026-12-23 사용자 결정 「켜야만 쓰게」).
템플릿의 에이전트 설정은 묻는 모드 — 우회는 실행할 때 `claude --permission-mode bypassPermissions`
또는 그 에이전트의 .claude/settings.local.json(git 에 안 올림)에서만 켠다."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def test_agent_settings_default_is_not_bypass():
    found = sorted(ROOT.glob("agents/*/.claude/settings.json"))
    assert found, "에이전트 설정이 없다"
    bad = [str(p.relative_to(ROOT)) for p in found
           if json.loads(p.read_text(encoding="utf-8")).get("permissions", {}).get("defaultMode") == "bypassPermissions"]
    assert bad == [], f"기본이 우회인 설정: {bad}"
