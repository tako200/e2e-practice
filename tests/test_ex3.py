import datetime as dt

from playwright.sync_api import Page, expect

from pages.borrow_page import BorrowPage
from pages.item_list_page import ItemListPage
from pages.login_page import LoginPage


def test_borrow_laptop_a(logged_in: Page) -> None:
    ItemListPage(logged_in).open_borrow("ノートPC A")
    expect(logged_in.get_by_role("heading", name="ノートPC A を借りる")).to_be_visible()


def test_news_text(logged_in: Page) -> None:
    logged_in.get_by_role("region", name="お知らせ")
    expect(logged_in.get_by_text("棚卸し")).to_be_visible()


def test_suzuki_login(page: Page) -> None:
    page.goto("/login")
    LoginPage(page).login("suzuki", "renshu-5678")
    expect(page.get_by_text("suzuki さん")).to_be_visible()


def test_borrow_two_items(logged_in: Page) -> None:
    due = (dt.date.today() + dt.timedelta(days=3))
    ItemListPage(logged_in).open_borrow("ノートPC A")
    BorrowPage(logged_in).borrow(due, "出張で使う")
    ItemListPage(logged_in).open_borrow("Web カメラ")
    expect(logged_in.get_by_role("heading", name="Web カメラ を借りる")).to_be_visible()


def test_news_loaded(logged_in: Page) -> None:
    expect(logged_in.get_by_role("heading", name="備品の一覧")).to_be_visible()
    expect(logged_in.get_by_text("読み込み中…")).to_be_hidden()


def test_due_is_shown(logged_in: Page) -> None:
    ItemListPage(logged_in).open_borrow("ノートPC A")
    due = dt.date.today() + dt.timedelta(days=3)
    BorrowPage(logged_in).borrow(due, "出張で使う")
    row = logged_in.get_by_role("row", name="ノートPC A")
    expect(row).to_contain_text("貸出中（tanaka・" + due.isoformat() + " まで）")