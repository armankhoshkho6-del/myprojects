import asyncio
import flet as ft

async def main(page: ft.Page):
    # ۱. لیست تصاویر (می‌توانند URL یا مسیر فایل محلی باشند)
    images = [
        "https://picsum.photos/id/1015/600/400",
        "https://picsum.photos/id/1016/600/400",
        "https://picsum.photos/id/1018/600/400",
    ]

    # ۲. ساخت AnimatedSwitcher با تصویر اول
    switcher = ft.AnimatedSwitcher(
        content=ft.Image(src=images[0], width=600, height=400, fit=ft.ImageFit.COVER),
        transition=ft.AnimatedSwitcherTransition.FADE,  # نوع انیمیشن (FADE, SCALE, ROTATION)
        duration=800,        # مدت انیمیشن ورود (میلی‌ثانیه)
        reverse_duration=400 # مدت انیمیشن خروج
    )

    # ۳. قرار دادن Switcher داخل Container (برای کنترل ظاهر مثل گوشه‌های گرد)
    image_container = ft.Container(
        content=switcher,
        width=600,
        height=400,
        border_radius=15,
        clip_behavior=ft.ClipBehavior.HARD_EDGE,  # جلوگیری از بیرون‌زدگی تصویر
    )

    page.add(image_container)

    # ۴. تابع حلقه بی‌پایان برای تغییر خودکار تصاویر
    async def auto_cycle():
        index = 0
        while True:
            await asyncio.sleep(3)  # هر ۳ ثانیه یک‌بار
            index = (index + 1) % len(images)
            switcher.content = ft.Image(
                src=images[index],
                width=600,
                height=400,
                fit=ft.ImageFit.COVER,
            )
            switcher.update()  # اعمال تغییر روی صفحه

    # ۵. اجرای تسک پس‌زمینه
    page.run_task(auto_cycle)

ft.app(target=main)