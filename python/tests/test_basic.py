"""
Basic tests for pytest-difftest plugin
"""


def test_plugin_registration(pytestconfig):
    """Test that the plugin can be registered"""
    # Plugin is only registered when --diff is passed
    # This test just ensures pytest can load the module
    assert pytestconfig is not None


def test_import_module():
    """Test that the module can be imported"""
    import pytest_difftest

    assert pytest_difftest.__version__  # Non-empty version string


def test_console_safe_formatter_replaces_unencodable_chars(monkeypatch):
    """Log messages must not raise on a console that cannot encode them (cp1252 on Windows)."""
    import io
    import logging
    import sys

    from pytest_difftest.plugin import _ConsoleSafeFormatter

    monkeypatch.setattr(sys, "stdout", io.TextIOWrapper(io.BytesIO(), encoding="cp1252"))
    record = logging.LogRecord("t", logging.INFO, "", 0, "✓ done — ok", None, None)
    assert _ConsoleSafeFormatter("%(message)s").format(record) == "? done — ok"
