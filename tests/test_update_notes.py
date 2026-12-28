import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import update_notes as un  # noqa: E402

SOURCE = """# aws-data-notes

See [my portfolio](https://rksinghdeo.github.io) for context.

<!-- index:start -->
### redshift

- [Rolling rows](redshift/rolling.md) (2026-12-27)
- [Older one](redshift/older.md) (2026-11-02)

### bedrock

- [PII tables](bedrock/pii.md) (2026-12-27)
- [Newest](bedrock/newest.md) (2026-12-30)
<!-- index:end -->

- [Not a note](ignored.md) (2027-01-01)
"""

README = "intro\n\n<!-- notes:start -->\nold\n<!-- notes:end -->\n\nfooter\n"


def test_parse_only_reads_inside_index_markers():
    notes = un.parse_index(SOURCE)
    assert len(notes) == 4
    assert ("2027-01-01", "Not a note", "ignored.md") not in notes


def test_render_newest_first_across_folders_with_absolute_links():
    out = un.render(un.parse_index(SOURCE), limit=3).splitlines()
    assert out[0] == f"- [Newest]({un.NOTES_BASE}bedrock/newest.md) (2026-12-30)"
    # same date: ordered by path, reverse, so the order is stable between runs
    assert "redshift/rolling.md" in out[1]
    assert "bedrock/pii.md" in out[2]
    assert len(out) == 3


def test_update_replaces_only_between_markers():
    new = un.update(README, "- a\n- b")
    assert new == "intro\n\n<!-- notes:start -->\n- a\n- b\n<!-- notes:end -->\n\nfooter\n"
    assert un.update(new, "- a\n- b") == new


def test_missing_markers_fail_loudly():
    with pytest.raises(ValueError):
        un.update("no markers here", "- a")
    with pytest.raises(ValueError):
        un.parse_index("# a readme with no index")


def test_empty_index_fails_instead_of_wiping_the_list():
    with pytest.raises(ValueError):
        un.parse_index("<!-- index:start -->\n### glue\n<!-- index:end -->")


def test_check_mode(tmp_path):
    src = tmp_path / "src.md"
    src.write_text(SOURCE)
    readme = tmp_path / "README.md"
    readme.write_text(README)
    args = ["--source", str(src), "--readme", str(readme)]
    assert un.main([*args, "--check"]) == 1
    assert un.main(args) == 0
    assert un.main([*args, "--check"]) == 0


def test_real_readme_has_markers():
    text = (Path(__file__).resolve().parent.parent / "README.md").read_text()
    assert un.START in text and un.END in text
