"""Unit tests for watch.parse."""

from watch import parse


def test_supported_embed_urls() -> None:
    assert (
        parse('<iframe src="http://youtube.com/embed/xvFZjo5PgG0"></iframe>')
        == "https://youtu.be/xvFZjo5PgG0"
    )
    assert (
        parse('<iframe src="https://youtube.com/embed/xvFZjo5PgG0"></iframe>')
        == "https://youtu.be/xvFZjo5PgG0"
    )
    assert (
        parse('<iframe src="https://www.youtube.com/embed/xvFZjo5PgG0"></iframe>')
        == "https://youtu.be/xvFZjo5PgG0"
    )
    assert (
        parse('<iframe src="http://www.youtube.com/embed/xvFZjo5PgG0"></iframe>')
        == "https://youtu.be/xvFZjo5PgG0"
    )


def test_iframe_with_surrounding_attributes() -> None:
    html = (
        '<iframe width="560" height="315" '
        'src="https://www.youtube.com/embed/xvFZjo5PgG0" '
        'title="YouTube video player" allowfullscreen></iframe>'
    )
    assert parse(html) == "https://youtu.be/xvFZjo5PgG0"


def test_unsupported_or_missing_urls() -> None:
    assert parse(
        '<iframe src="https://cs50.harvard.edu/python"></iframe>') is None
    assert parse("not an iframe at all") is None
    assert parse("") is None
