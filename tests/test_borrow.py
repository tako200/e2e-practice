import datetime as dt
from playwright.sync_api import Page, expect
from pages.borrow_page import BorrowPage


def test_borrow(logged_in: Page) -> None:
    logged_in.get_by_role("row", name="ノートPC A").get_by_role("link").click()
    due = dt.date.today() + dt.timedelta(days=3)
    BorrowPage(logged_in).borrow(due, "会議で使う")
    expect(logged_in.get_by_role("status")).to_have_text("ノートPC A の貸し出しを登録しました")
    expect(logged_in.get_by_role("row",name="ノートPC A")).to_contain_text("貸出中")


def test_borrow_yesterday(logged_in: Page) -> None:
    logged_in.get_by_role("row", name="延長コード").get_by_role("link").click()
    yesterday = dt.date.today() - dt.timedelta(days=1)
    BorrowPage(logged_in).borrow(yesterday, "会議で使う")
    expect(logged_in.get_by_role("alert")).to_have_text("返す日は今日以降にしてください")

