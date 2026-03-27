import os

from appium import webdriver
from appium.options.android import UiAutomator2Options
from dotenv import load_dotenv

load_dotenv()


def create_driver(
    device_name: str | None = None,
    app_package: str | None = None,
    app_activity: str | None = None,
    appium_server_url: str | None = None,
    no_reset: bool = True,
) -> webdriver.Remote:
    """
    Android用Driverを作成して返す。
    引数が省略された場合は環境変数 (.env) から読み込む。

    環境変数:
        APPIUM_REMOTE_URL   : Appiumサーバーのアドレス
        DEVICE_NAME         : デバイス名
        APP_PACKAGE         : アプリパッケージ名
        APP_ACTIVITY        : アプリアクティビティ名
    """
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.automation_name = "UiAutomator2"
    options.device_name = device_name or os.getenv("DEVICE_NAME", "QV77021SER")
    options.app_package = app_package or os.getenv("APP_PACKAGE", "jp.co.sony.ips.portalapp")
    options.app_activity = app_activity or os.getenv("APP_ACTIVITY", ".MainActivity")
    options.no_reset = no_reset

    url = appium_server_url or os.getenv("APPIUM_REMOTE_URL", "http://localhost:4723")
    return webdriver.Remote(url, options=options)
