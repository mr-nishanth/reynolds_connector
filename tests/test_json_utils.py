"""Tests for the read_json_file utility."""

import json

import pytest

from reynolds_connector.utils.json_utils import read_json_file


def _write(path, text):
    path.write_text(text, encoding="utf-8")
    return str(path)


def test_reads_json_object(tmp_path):
    data = {"vin": "1HGCM82633A004352", "year": 2003, "active": True}
    file_path = _write(tmp_path / "obj.json", json.dumps(data))
    assert read_json_file(file_path) == data


def test_reads_json_array(tmp_path):
    file_path = _write(tmp_path / "arr.json", '[1, "two", {"three": 3}]')
    result = read_json_file(file_path)
    assert isinstance(result, list)
    assert result == [1, "two", {"three": 3}]


def test_reads_top_level_string_number_and_boolean(tmp_path):
    assert read_json_file(_write(tmp_path / "s.json", '"hello"')) == "hello"
    assert read_json_file(_write(tmp_path / "n.json", "42.5")) == 42.5
    assert read_json_file(_write(tmp_path / "b.json", "false")) is False


def test_missing_file_raises_file_not_found(tmp_path):
    with pytest.raises(FileNotFoundError):
        read_json_file(str(tmp_path / "does_not_exist.json"))


def test_malformed_json_raises_value_error(tmp_path):
    file_path = _write(tmp_path / "bad.json", '{"vin": ')
    with pytest.raises(ValueError):
        read_json_file(file_path)


def test_empty_file_raises_value_error(tmp_path):
    file_path = _write(tmp_path / "empty.json", "")
    with pytest.raises(ValueError):
        read_json_file(file_path)


def test_whitespace_only_file_raises_value_error(tmp_path):
    file_path = _write(tmp_path / "blank.json", "   \n")
    with pytest.raises(ValueError):
        read_json_file(file_path)


def test_non_utf8_bytes_raise_value_error(tmp_path):
    path = tmp_path / "latin1.json"
    path.write_bytes('"caf\xe9"'.encode("latin-1"))
    with pytest.raises(ValueError):
        read_json_file(str(path))


def test_reading_does_not_modify_file(tmp_path):
    path = tmp_path / "data.json"
    path.write_text('{"a": [1, 2, 3]}', encoding="utf-8")
    before_bytes = path.read_bytes()
    before_mtime = path.stat().st_mtime_ns

    read_json_file(str(path))

    assert path.read_bytes() == before_bytes
    assert path.stat().st_mtime_ns == before_mtime
