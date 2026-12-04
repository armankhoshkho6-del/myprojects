import flet as ft


def build_header() :
    logo = ft.Row(
        controls=[
            ft.Icon(ft.Icons.SHOPPING_BAG,color="PINK", size=32),
            ft.Text("StyleHub", size=24, weight=ft.FontWeight.BOLD, color="BLACK"),
        ],
        spacing=5
    )

    search_bar = ft.Container(
            content=ft.TextField(
            color="red",
            hint_text="Search for products...",
            prefix_icon=ft.Icons.SEARCH,
            border=ft.InputBorder.NONE,
            filled=True,
            fill_color="#F0F0F0",
            expand=True,
            height=45,
            content_padding=ft.Padding.symmetric(horizontal=15, vertical=5),
            border_radius=25,
        ),
        expand=True,
        margin=ft.Margin.symmetric(horizontal=20),
    )
    search_button=ft.Container(
            content=(
                ft.IconButton(ft.Icons.SEARCH,icon_color="white",icon_size=30)
                ),
            bgcolor="pink",
            border_radius=30
        )
    
    actions = ft.Row(
        [
            ft.IconButton(ft.Icons.PERSON_OUTLINE, icon_color=ft.Colors.BLACK),
            ft.IconButton(ft.Icons.FAVORITE_BORDER, icon_color=ft.Colors.BLACK),
            ft.Stack(
                [
                    ft.IconButton(ft.Icons.SHOPPING_CART_OUTLINED, icon_color=ft.Colors.BLACK),
                    ft.Container(
                        content=ft.Text(
                            "0",
                            size=10,
                            color=ft.Colors.WHITE,
                            weight=ft.FontWeight.BOLD,
                        ),
                        bgcolor=ft.Colors.PINK,
                        border_radius=10,
                        width=16,
                        height=16,
                        alignment=ft.Alignment.CENTER,
                        right=5,
                        top=5,
                    ),
                ]
            ),
        ]
    )
   

    return ft.Container(
        content=ft.Row(
            [logo, search_bar,search_button,actions],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        ),
        padding=ft.Padding.symmetric(horizontal=40, vertical=15),
        bgcolor=ft.Colors.WHITE,
    )


def main(page: ft.Page):
    page.title = "StyleHub - Online Fashion Store"   # بدون ویرگول
    page.bgcolor = "#F1E4E4"                          # ۶ رقم
    page.padding = 0                                  # بدون ویرگول
    page.scroll = ft.ScrollMode.AUTO                  # بدون ویرگول
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    page.add(build_header())

    # دکمه‌ی شناور بازگشت به بالا
    page.floating_action_button = ft.FloatingActionButton(
        icon=ft.Icons.KEYBOARD_ARROW_UP,
        bgcolor=ft.Colors.PINK,
        foreground_color=ft.Colors.WHITE,
        shape=ft.CircleBorder(),
        on_click=lambda e: page.scroll_to(offset=0, duration=300),
    )


if __name__ == "__main__":
    ft.run(main)