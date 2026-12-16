def test_render(tmp_path):
    p = tmp_path / "x"
    p.write_text("hi")
    from notes.render import render
    assert render(str(p)) == "hi"
