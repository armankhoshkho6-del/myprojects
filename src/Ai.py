import flet as ft

def main(page: ft.Page):
    page.title = "فروشگاه - جستجو"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 30

    def on_search_click(e):
        # عملیات جستجو را اینجا انجام دهید
        page.show_dialog(ft.SnackBar(ft.Text(f"جستجو برای: {search_field.value}")))

    # فیلد متنی جستجو (بدون آیکون داخلی)
    search_field = ft.TextField(
        hint_text="جستجوی محصول...",
        border_radius=25,
        filled=True,
        bgcolor=ft.Colors.WHITE,
        border_color=ft.Colors.GREY_300,
        content_padding=ft.Padding.symmetric(horizontal=20, vertical=15),
        expand=True,  # فیلد تمام فضای باقی‌مانده را پر می‌کند
       # on_submit=on_search_click,
    )

    # دکمه جستجو با پس‌زمینه صورتی، جدا از فیلد
    search_button = ft.Container(
        content=ft.IconButton(
            icon=ft.Icons.SEARCH,
            icon_color=ft.Colors.WHITE,
            icon_size=24,
           # on_click=on_search_click,
            tooltip="جستجو",
        ),
        bgcolor=ft.Colors.PINK_400,      # پس‌زمینه صورتی
        border_radius=25,                # گوشه‌های گرد مثل فیلد
        width=55,
        height=55,
        alignment=ft.Alignment.CENTER,
        # سایه ملایم برای برجسته‌تر شدن دکمه
        shadow=ft.BoxShadow(
            blur_radius=8,
            color=ft.Colors.with_opacity(0.3, ft.Colors.PINK_400),
            offset=ft.Offset(0, 3),
        ),
    )

    # چیدمان نوار جستجو: فیلد + فاصله + دکمه
    search_bar_row = ft.Row(
        controls=[
            search_field,
            ft.Container(width=12),  # فاصله بین فیلد و دکمه (به دلخواه تغییر دهید)
            search_button,
        ],
        alignment=ft.MainAxisAlignment.CENTER,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=0,
    )

    page.add(
        ft.Column(
            controls=[
                ft.Text("فروشگاه من", size=28, weight=ft.FontWeight.BOLD, color=ft.Colors.BLUE_900),
                ft.Divider(height=25, color=ft.Colors.TRANSPARENT),
                search_bar_row,
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )
    )

ft.run(main)