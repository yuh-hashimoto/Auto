"""
main_uploadsign.py - サインイン + ファイルアップロード シナリオ
"""

from auto_mobile import actions, driver_setup


def run(driver):
    file_name = "C0011"
    folder_name = "Folder"

    actions.reset_app(driver)

    # =========================
    # 操作手順
    # =========================
    actions.tap_step(driver, "HomePage.MENU")
    actions.tap_step(driver, "MenuPage.SIGNIN")
    actions.tap_step(driver, "SigninPage.EMAIL_FIELD")
    actions.input_text_step(driver, "SigninPage.EMAIL_FIELD", "your_email@example.com")
    actions.tap_step(driver, "SigninPage.NEXT")
    actions.tap_step(driver, "SigninPage.PASSWORD_FIELD")
    actions.input_text_step(driver, "SigninPage.PASSWORD_FIELD", "your_password")
    actions.tap_step(driver, "SigninPage.CLOUD_SIGNIN")
    actions.tap_step_long(driver, "SignInSuccessPage.NEXT")
    actions.tap_step_long(driver, "MenuPage.BACK")
    actions.tap_step(driver, "HomePage.SEE_ALL1")
    actions.tap_step(driver, "LocalStoragePage.ITEM_BY_NAME", name=file_name)
    actions.tap_step(driver, "OnePlayPage.UPLOAD")
    actions.tap_step(driver, "SelectUploadDestinationPage.FOLDER", name=folder_name)
    actions.tap_step(driver, "SelectUploadDestinationPage.OK")


# =========================
# 単体実行モード
# =========================
if __name__ == "__main__":
    driver = driver_setup.create_driver()
    try:
        run(driver)
    finally:
        driver.quit()
