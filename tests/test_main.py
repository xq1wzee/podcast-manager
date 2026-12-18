import main as main
def test_full_user_scenario(db_session, monkeypatch, capsys):
    commands = iter(["1", "Тестовый подкаст", "Автор", "Описание", "3", "1", "Первый выпуск", "120", "0"])
    monkeypatch.setattr("builtins.input", lambda prompt="": next(commands))
    monkeypatch.setattr(main.Base.metadata, "create_all", lambda bind=None: None)
    monkeypatch.setattr(main, "SessionLocal", lambda: db_session)
    main.main()
    output = capsys.readouterr().out
    assert "Подкаст создан" in output
    assert "Выпуск создан" in output
    assert "Работа завершена" in output