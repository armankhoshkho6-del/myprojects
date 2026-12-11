import flet as ft

def main(page: ft.Page):
    # ساخت یک Row اسکرول‌پذیر با ۲۰ آیتم
    items = [
        ft.Container(
            content=ft.Text(f"آیتم {i}", size=20),
            width=120,
            height=80,
            bgcolor=ft.Colors.AMBER_100,
            alignment=ft.Alignment.CENTER,
            border_radius=8,
        )
        for i in range(1, 21)
    ]

    scroll_row = ft.Row(
        controls=items,
        spacing=10,
        scroll=ft.ScrollMode.AUTO,   # فعال‌سازی اسکرول افقی
        auto_scroll=False,           # برای اینکه scroll_to کار کند
        expand=True,                 # پر کردن فضای میانی
    )

    def scroll_left(e):
        # delta منفی = حرکت به سمت چپ
        scroll_row.scroll_to(delta=-200, duration=300)

    def scroll_right(e):
        # delta مثبت = حرکت به سمت راست
        scroll_row.scroll_to(delta=200, duration=300)

    # چیدمان اصلی: [دکمه چپ] [ردیف آیتم‌ها] [دکمه راست]
    main_row = ft.Row(
        controls=[
            ft.IconButton(icon=ft.Icons.ARROW_LEFT, on_click=scroll_left),
            scroll_row,
            ft.IconButton(icon=ft.Icons.ARROW_RIGHT, on_click=scroll_right),
        ],
        spacing=10,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
        expand=True,
    )

    page.add(main_row)

if __name__=="__main__":
    ft.run(main)