import pytest


@pytest.fixture(autouse=True)
def _media_storage(settings, tmpdir) -> None:
    settings.MEDIA_ROOT = tmpdir.strpath


def test_media_root_is_temp(tmpdir, settings):
    assert tmpdir.strpath == settings.MEDIA_ROOT
