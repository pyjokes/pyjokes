import sys

import pytest

from pyjokes import CATEGORY_VALUES, LANGUAGE_VALUES
from pyjokes.cli import create_argparser, main


def test_cli_accepts_all_library_languages():
    parser = create_argparser()
    for language in LANGUAGE_VALUES:
        args = parser.parse_args(["--language", language])
        assert args.language == language


def test_cli_accepts_all_library_categories():
    parser = create_argparser()
    for category in CATEGORY_VALUES:
        args = parser.parse_args(["--category", category])
        assert args.category == category


def test_cli_rejects_unknown_language(capsys):
    parser = create_argparser()
    with pytest.raises(SystemExit):
        parser.parse_args(["--language", "xx"])
    captured = capsys.readouterr()
    assert "invalid choice" in captured.err


def test_cli_main_prints_swedish_joke(monkeypatch, capsys):
    monkeypatch.setattr(sys, "argv", ["pyjoke", "--language", "sv"])
    main()
    out, _ = capsys.readouterr()
    assert out.strip()
