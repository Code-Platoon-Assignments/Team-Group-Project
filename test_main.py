from main import show_menu


def test_menu_shows_exit(capsys):
    show_menu()
    output = capsys.readouterr().out
    assert "Exit" in output
