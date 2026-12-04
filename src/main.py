import flet as ft

def main(page:ft.page):
    page.Theme=ft.ThemeMode.LIGHT,
    page.title = "StyleHub - Online Fashion Store",
    page.theme_mode = ft.ThemeMode.LIGHT,
    page.bgcolor = "#F1E4E4FF",
    page.padding = 0,
    page.scroll = ft.ScrollMode.AUTO,
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

def build_header():
def build_navbar():
def build_hero_banner():
def build_categories_section():
def build_trending_section():
def build_features_bar():
def build_footer():



   page.add(
        build_header(),
        build_navbar(),
        build_hero_banner(),
        build_categories_section(),
        build_trending_section(),
        build_features_bar(),
        build_footer(),
        # دکمه بازگشت به بالا
        ft.Container(
            content=ft.IconButton(ft.Icons.KEYBOARD_ARROW_UP, bgcolor=PINK, icon_color=ft.Colors.WHITE, style=ft.ButtonStyle(shape=ft.CircleBorder())),
            alignment=ft.Alignment.BOTTOM_RIGHT, padding=20,
        )

    )
if __name__=="__main__":
    ft.run(main=main)