"""Deployment checks which specifically need malicious/ambiguous fixtures."""
from pathlib import Path
import runpy

import pytest

setup = runpy.run_path(str(Path(__file__).resolve().parents[1] / "setup_page.py"))


@pytest.mark.parametrize("entry", [
    "Path = Aki/../escape", "Path = C:\\escape", "Path = Aki/NUL.txt",
    "Path = Aki/file:stream", "Path = Aki/redirect\nSymbolic Link = ../../other",
    "Path = Aki/redirect\nHard Link = outside", "Path = Aki/junction\nAttributes = DL",
])
def test_reject_unsafe_archive_before_extraction(entry):
    with pytest.raises(ValueError, match="不安全"):
        setup["members"](entry)


def test_require_original_bundle_layout():
    with pytest.raises(ValueError, match="缺少"):
        setup["members"]("Path = demo/main.py\nSize = 100")


def test_offline_bundle_still_checks_its_python(tmp_path, monkeypatch):
    import json
    state = setup['inspect'].__globals__
    monkeypatch.setitem(state, 'check_pillow', lambda: (True, 'ok'))
    monkeypatch.setitem(state, 'seven_zip', lambda: None)
    monkeypatch.setitem(state, 'running_bundle', lambda port: None)
    monkeypatch.setitem(state, 'launcher', lambda root: root / 'launcher.exe' if root else None)
    monkeypatch.setitem(state, 'check_bundle_python', lambda root: {
        'python': '3.13', 'torch': '2.8', 'cuda': True, 'device': 'test GPU'})
    (tmp_path / 'bundle.json').write_text(json.dumps(str(tmp_path)))
    result = setup['inspect']({'config_path': str(tmp_path / 'config.json')}, tmp_path)
    assert result['bundle'] and not result['active'] and not result['workflow']
    assert any(r['title'] == '秋叶运行环境' and r['ok'] for r in result['rows'])
    assert not result['archive_tool']


def test_old_check_becomes_stale_after_config_change(tmp_path):
    import json
    cfg = {'server': 'http://127.0.0.1:8188'}
    record = {'configuration_id': setup['configuration_id'](cfg), 'workflow': True}
    (tmp_path / 'checks.json').write_text(json.dumps(record))
    assert not setup['status'](tmp_path, cfg)['checks']['stale']
    cfg['server'] = 'http://127.0.0.1:8189'
    assert setup['status'](tmp_path, cfg)['checks']['stale']


def test_interrupted_progress_is_not_reported_as_running(tmp_path, monkeypatch):
    import json
    monkeypatch.setitem(setup['status'].__globals__, 'process_alive', lambda pid: False)
    (tmp_path / 'current.json').write_text(json.dumps({'id': 'one', 'pid': 42, 'done': False}))
    (tmp_path / 'one.json').write_text(json.dumps({'done': False, 'message': 'installing'}))
    result = setup['status'](tmp_path)['job']
    assert result['done'] and result['error']


def test_missing_pip_is_prepared_in_core_interpreter(monkeypatch):
    from types import SimpleNamespace
    import subprocess
    import sys
    state = setup['install_pillow'].__globals__
    monkeypatch.setitem(state, 'check_pillow', lambda: (False, 'missing'))
    calls = []
    def run(cmd, **kwargs):
        calls.append(cmd)
        return SimpleNamespace(returncode=1 if cmd[-1] == '--version' else 0, stdout='', stderr='')
    monkeypatch.setattr(subprocess, 'run', run)
    setup['install_pillow']()
    assert all(cmd[0] == sys.executable for cmd in calls)
    assert calls[1][1:] == ['-m', 'ensurepip']
    assert '--no-deps' in calls[2] and calls[2][-1] == 'Pillow>=11,<13'


def test_open_launcher_even_when_comfy_is_running(tmp_path, monkeypatch):
    import json
    import os
    state = setup['execute'].__globals__
    (tmp_path / 'bundle.json').write_text(json.dumps(str(tmp_path)))
    exe = tmp_path / 'launcher.exe'
    monkeypatch.setitem(state, 'launcher', lambda root: exe)
    monkeypatch.setitem(state, 'running_bundle', lambda port: tmp_path)
    opened = []
    monkeypatch.setattr(os, 'startfile', lambda path, **kw: opened.append(path), raising=False)
    reply = setup['execute']('launch', {'config_path': str(tmp_path / 'config.json')}, tmp_path)
    assert opened == [str(exe)]
    assert '版本管理' in reply['message']


def test_another_running_bundle_does_not_replace_user_selection(tmp_path, monkeypatch):
    import json
    state = setup['inspect'].__globals__
    saved = tmp_path / 'chosen'
    other = tmp_path / 'other'
    (tmp_path / 'bundle.json').write_text(json.dumps(str(saved)))
    monkeypatch.setitem(state, 'check_pillow', lambda: (True, 'ok'))
    monkeypatch.setitem(state, 'seven_zip', lambda: None)
    monkeypatch.setitem(state, 'running_bundle', lambda port: other)
    monkeypatch.setitem(state, 'launcher', lambda root: root / 'launcher.exe')
    inspected = []
    def env(root):
        inspected.append(root)
        return {'python': '3.13', 'torch': '2.8', 'cuda': True, 'device': 'test GPU'}
    monkeypatch.setitem(state, 'check_bundle_python', env)
    result = setup['inspect']({'config_path': str(tmp_path / 'config.json')}, tmp_path)
    assert not result['active'] and result['comfy_version'] is None
    assert json.loads((tmp_path / 'bundle.json').read_text()) == str(saved)
    assert inspected == [saved]
