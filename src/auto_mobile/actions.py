"""
actions.py - 再利用可能なAppiumアクション関数とExcelベースのロケーター管理
"""

import inspect
import os
import time
from datetime import datetime

import win32com.client as win32
from appium.webdriver.common.appiumby import AppiumBy
from openpyxl import load_workbook
from selenium.common.exceptions import NoSuchElementException, TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# =========================
# Locator Excel
# =========================
LOCATOR_FILE = os.getenv(
    "LOCATOR_FILE",
    r"data\LocatorList.xlsx",
)
locator_cache = None

# =========================
# 結果Excel
# =========================
RESULT_FILE = os.getenv(
    "RESULT_FILE",
    r"data\テスト結果.xlsm",
)
RESULT_SHEET = "テスト結果"


# =========================
# 実行ファイル名取得
# =========================
def get_scenario_name() -> str:
    stack = inspect.stack()
    for frame in stack:
        filename = os.path.basename(frame.filename)
        if filename.startswith("main_"):
            return filename
    return "UNKNOWN"


# =========================
# Excel出力（マクロ・ボタン保持版）
# =========================
def write_result(step_name: str, step_type: str, status: str, reason: str = "") -> None:
    if not os.path.exists(RESULT_FILE):
        raise FileNotFoundError(f"マクロ入りExcelが存在しません: {RESULT_FILE}")

    excel = win32.gencache.EnsureDispatch("Excel.Application")
    excel.Visible = False
    wb = excel.Workbooks.Open(os.path.abspath(RESULT_FILE))
    ws = wb.Sheets(RESULT_SHEET)

    last_row = ws.Cells(ws.Rows.Count, 1).End(-4162).Row  # xlUp
    row = last_row + 1

    scenario = get_scenario_name()
    ws.Cells(row, 1).Value = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ws.Cells(row, 2).Value = scenario
    ws.Cells(row, 3).Value = step_name
    ws.Cells(row, 4).Value = step_type
    ws.Cells(row, 5).Value = status
    ws.Cells(row, 6).Value = reason

    color_map = {"FAIL": 0x0000FF, "SUCCESS": 0x00FF00}
    color = color_map.get(status.upper(), 0x00FFFF)
    ws.Range(ws.Cells(row, 1), ws.Cells(row, 6)).Interior.Color = color

    wb.Save()
    wb.Close()
    excel.Quit()


# =========================
# Locator Excel読み込み
# =========================
def load_locators() -> list[dict]:
    global locator_cache
    if locator_cache is None:
        if not os.path.exists(LOCATOR_FILE):
            raise FileNotFoundError(f"Locator Excel not found: {LOCATOR_FILE}")
        wb = load_workbook(LOCATOR_FILE)
        ws = wb.active
        locator_cache = [
            {"page": row[0], "locator_id": row[1], "by": row[2], "value": row[3]}
            for row in ws.iter_rows(min_row=2, values_only=True)
        ]
    return locator_cache


# =========================
# Locator取得
# =========================
def get_locator(locator_key: str, **kwargs):
    page, locator_id = locator_key.split(".")
    for row in load_locators():
        if row["page"] == page and row["locator_id"] == locator_id:
            by, value = row["by"], row["value"]
            if kwargs:
                value = value.format(**kwargs)
            by_map = {
                "ID": AppiumBy.ID,
                "ACCESSIBILITY_ID": AppiumBy.ACCESSIBILITY_ID,
                "ANDROID_UIAUTOMATOR": AppiumBy.ANDROID_UIAUTOMATOR,
            }
            if by not in by_map:
                raise ValueError(f"Unknown locator type: {by}")
            return (by_map[by], value)
    raise KeyError(f"Locator not found: {locator_key}")


# =========================
# 共通 step ラッパー
# =========================
def step(driver, step_name: str, func, step_type: str) -> bool:
    try:
        func()
        print(f"✅ SUCCESS: {step_name}")
        write_result(step_name, step_type, "SUCCESS")
        return True
    except Exception as e:
        print(f"❌ FAIL: {step_name}\nReason: {e}")
        write_result(step_name, step_type, "FAIL", str(e))
        return False


# =========================
# タップ（スクロール対応）
# =========================
def tap_step(driver, locator_key: str, max_scroll: int = 10, timeout: int = 20, name=None) -> bool:
    time.sleep(2)

    def func():
        by, value = get_locator(locator_key, name=name) if name else get_locator(locator_key)
        for _ in range(max_scroll):
            try:
                WebDriverWait(driver, timeout).until(
                    EC.element_to_be_clickable((by, value))
                ).click()
                return
            except TimeoutException:
                try:
                    driver.find_element(
                        AppiumBy.ANDROID_UIAUTOMATOR,
                        "new UiScrollable(new UiSelector().scrollable(true)).scrollForward()",
                    )
                except NoSuchElementException:
                    break
        raise TimeoutError(f"Element not found after scroll: {value}")

    return step(driver, f"{locator_key}をタップ", func, "tap")


# =========================
# タップ（長め待機）
# =========================
def tap_step_long(
    driver, locator_key: str, max_scroll: int = 10, timeout: int = 30, name=None
) -> bool:
    time.sleep(2)

    def func():
        by, value = get_locator(locator_key, name=name) if name else get_locator(locator_key)
        for _ in range(max_scroll):
            try:
                WebDriverWait(driver, timeout).until(
                    EC.element_to_be_clickable((by, value))
                ).click()
                return
            except TimeoutException:
                try:
                    driver.find_element(
                        AppiumBy.ANDROID_UIAUTOMATOR,
                        "new UiScrollable(new UiSelector().scrollable(true)).scrollForward()",
                    )
                except NoSuchElementException:
                    break
        raise TimeoutError(f"Element not found after scroll: {value}")

    return step(driver, f"{locator_key}をタップ", func, "tap")


# =========================
# 長押し
# =========================
def long_tap_step(
    driver, locator_key: str, duration: int = 2000, timeout: int = 15, name=None
) -> bool:
    time.sleep(2)

    def func():
        by, value = get_locator(locator_key, name=name) if name else get_locator(locator_key)
        element = WebDriverWait(driver, timeout).until(EC.element_to_be_clickable((by, value)))
        driver.execute_script(
            "mobile: longClickGesture", {"elementId": element.id, "duration": duration}
        )

    return step(driver, f"{locator_key}を長押し", func, "long_tap")


# =========================
# テキスト入力
# =========================
def input_text_step(driver, locator_key: str, text: str, name=None) -> bool:
    time.sleep(2)

    def func():
        by, value = get_locator(locator_key, name=name) if name else get_locator(locator_key)
        element = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((by, value)))
        element.clear()
        driver.execute_script("mobile: type", {"text": text})

    return step(driver, f"{locator_key}にテキスト入力", func, "input")


# =========================
# 表示確認
# =========================
def verify_element_present(driver, locator_key: str, timeout: int = 30, name=None) -> bool:
    time.sleep(2)

    def func():
        by, value = get_locator(locator_key, name=name) if name else get_locator(locator_key)
        WebDriverWait(driver, timeout).until(EC.presence_of_element_located((by, value)))

    return step(driver, f"{locator_key}の表示を確認", func, "verify")


# =========================
# アプリリセット
# =========================
def reset_app(driver, app_package: str = "jp.co.sony.ips.portalapp") -> bool:
    try:
        driver.terminate_app(app_package)
        driver.activate_app(app_package)
        print(f"🔄 App reset: {app_package}")
        return True
    except Exception as e:
        print(f"❌ App reset failed\nReason: {e}")
        return False
