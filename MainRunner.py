"""
MainRunner.py - 全シナリオを順番に実行するエントリーポイント
"""
from auto_mobile import driver_setup
from tests import main_uploadsign, main_upload

if __name__ == "__main__":

    # =========================
    # main_uploadsign 実行
    # =========================
    print("===== 実行: main_uploadsign =====")
    driver = driver_setup.create_driver()
    try:
        main_uploadsign.run(driver)
    finally:
        driver.quit()

    # =========================
    # main_upload 実行
    # =========================
    print("\n===== 実行: main_upload =====")
    driver = driver_setup.create_driver()
    try:
        main_upload.run(driver)
    finally:
        driver.quit()
