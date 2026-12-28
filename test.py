import storage
import search


def test_create_search_url():
    result = search.create_search_url("python csv tutorial")
    assert result == "https://www.google.com/search?q=python+csv+tutorial"


def test_save_and_get_history(tmp_path, monkeypatch):
    monkeypatch.setattr(storage, "DATA_DIR", tmp_path)

    search.save_search("code platoon")
    history = search.get_history()

    assert len(history) == 1
    assert history[0]["query"] == "code platoon"
    assert history[0]["url"] == "https://www.google.com/search?q=code+platoon"


def test_clear_history(tmp_path, monkeypatch):
    monkeypatch.setattr(storage, "DATA_DIR", tmp_path)

    search.save_search("pytest basics")
    search.clear_history()

    assert search.get_history() == []