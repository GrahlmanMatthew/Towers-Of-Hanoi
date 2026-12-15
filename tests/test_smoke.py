def test_package_imports() -> None:
    import towers_of_hanoi.config.constants as c
    import towers_of_hanoi.config.settings as s
    import towers_of_hanoi.palettes as p

    assert c.APP_NAME == "towers_of_hanoi"
    assert s.N_DISKS == 4
    assert len(p.DISK_PALETTE) == 10
