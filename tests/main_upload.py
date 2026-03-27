"""
main_upload.py - ファイルアップロード シナリオ（サインイン済み前提）
"""

from auto_mobile import actions, driver_setup


def run(driver):
    file_name = "C0011"
    folder_name = "Folder"
    file_name_extension = f"{file_name}.MP4"

    actions.reset_app(driver)

    # =========================
    # 操作手順
    # =========================
    actions.tap_step(driver, "HomePage.SEE_ALL1")
    actions.tap_step(driver, "LocalStoragePage.ITEM_BY_NAME", name=file_name)
    actions.tap_step(driver, "OnePlayPage.UPLOAD")
    actions.tap_step(driver, "SelectUploadDestinationPage.FOLDER", name=folder_name)
    actions.tap_step(driver, "SelectUploadDestinationPage.OK")
    actions.verify_element_present(
        driver, "UploadProgressPage.UPLOADED_ITEM", name=file_name_extension
    )
    actions.verify_element_present(driver, "UploadProgressPage.SUCCESS_ICON")


# =========================
# 単体実行モード
# =========================
if __name__ == "__main__":
    driver = driver_setup.create_driver()
    try:
        run(driver)
    finally:
        driver.quit()
