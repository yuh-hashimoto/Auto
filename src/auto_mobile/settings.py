from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

from dotenv import load_dotenv


@dataclass(frozen=True)
class AppiumSettings:
    remote_url: str
    capabilities: dict[str, Any]


def load_settings(
    *,
    env_file: Path | None = None,
    capabilities_path: Path = Path("config/capabilities.json"),
) -> AppiumSettings:
    if env_file is None:
        load_dotenv()
    else:
        load_dotenv(env_file)

    remote_url = _getenv_required("APPIUM_REMOTE_URL")
    capabilities = _load_capabilities(capabilities_path)
    return AppiumSettings(remote_url=remote_url, capabilities=capabilities)


def _load_capabilities(path: Path) -> dict[str, Any]:
    import json

    if not path.exists():
        example = Path(str(path) + ".example")
        raise FileNotFoundError(
            f"{path} が見つかりません。{example} をコピーして作成してください。"
        )

    with path.open("r", encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, dict):
        raise ValueError(f"{path} の中身は JSON オブジェクト(dict)にしてください。")
    return data


def _getenv_required(name: str) -> str:
    import os

    value = os.getenv(name)
    if value is None or value.strip() == "":
        raise RuntimeError(f"環境変数 {name} が未設定です。(.env を作成してください)")
    return value
