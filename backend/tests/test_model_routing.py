"""Model choice (1 Dec): Sonnet 5.5 for food search's AI steps (reading web
nutrition pages, splitting restaurant orders) – the most-used feature;
Haiku 5.5 stays on Ask InterFitAI and meal swap."""
import inspect
import server


def test_food_search_steps_use_sonnet():
    for fn in (server._web_lookup, server._parse_order):
        src = inspect.getsource(fn)
        assert "call_claude_sonnet(" in src and "call_claude_haiku(" not in src


def test_chat_and_swap_stay_on_haiku():
    assert "call_claude_haiku(" in inspect.getsource(server._ai_single_meal)
    assert "CLAUDE_HAIKU_MODEL" in inspect.getsource(server.chat_with_ai)


def test_default_models():
    assert server.CLAUDE_SONNET_MODEL == "claude-sonnet-5-5" and server.CLAUDE_HAIKU_MODEL == "claude-haiku-5-5"
