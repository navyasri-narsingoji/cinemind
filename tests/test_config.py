from cinemind.config import Config, load_config


def test_load_config(tmp_path, monkeypatch):
    config_file = tmp_path / "config.toml"

    config_file.write_text('app_name = "CineMind"\nversion = "1.0.0"\ndebug = true\n')

    monkeypatch.chdir(tmp_path)

    config = load_config()

    assert config == Config(
        app_name="CineMind",
        version="1.0.0",
        debug=True,
    )
