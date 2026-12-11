import flet as ft
import flet_shadcn_ui as shad
import asyncio   

def main (page: ft.Page):
    page.title="Perfume - Online Shop "
    page.bgcolor="#F1E4E4"
    page.padding=0
    page.scroll=ft.ScrollMode.AUTO
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

# %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
# %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
# %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
    

    def build_header():
        header_row=ft.Row(
            
            controls=[
                
                #ft.Icon(ft.Icons.SHOPPING_BAG,color="pink",size=32),
                ft.Image(src="image4.jpg",width= 100, height=100 , fit=ft.BoxFit.CONTAIN , border_radius=50),
                ft.Text("Perfume",color="black",size=24,weight=ft.FontWeight.BOLD),
                ft.Text("Shop",color="pink",size=24,weight=ft.FontWeight.BOLD)
            ],
            
            spacing=20
        )

        search_bar=ft.Container(
            bgcolor=ft.Colors.GREY_200,       
            border_radius=30,                 
            expand=True,
            #margin=ft.Margin.only(left=50),
            content=ft.Row(
                
                controls=[
                    ft.TextField(
                            color="red",
                            fill_color="#F0F0F0",
                            hint_text="search for your product...",
                            prefix_icon=ft.Icons.SEARCH,
                            border=ft.InputBorder.NONE,
                            expand=True,
                            
                        ),
                    ft.IconButton(ft.Icons.SEARCH,icon_color="pink",bgcolor="black")


                ]
            ),
            
                
            
        )


        actions=ft.Row(
            #margin=ft.Margin.only(left=300),
            controls=[
                ft.Stack(
                    height=60,
                    width=110,
                    controls=[
                        ft.IconButton(ft.Icons.PERSON_OUTLINED,icon_color="black",left=35),
                        
                        ft.Container(
                            top=30,
                            content=ft.Text(
                                "09180521400",
                                size=15,
                                color="white",
                                weight=ft.FontWeight.BOLD,
                                text_align=ft.TextAlign.CENTER,
                                

                                ),
                            bgcolor="pink",
                            border_radius=25,
                            alignment=ft.Alignment.CENTER,
                            padding=5   
                                

                        )
                    ]
                ),
                
                ft.Stack(
                    
                    controls=[
                        ft.IconButton(ft.Icons.FAVORITE_BORDER,icon_color="black"),
                        ft.Container(
                            content=ft.Text(
                                "0",
                                size=10,
                                color="white",
                                weight= ft.FontWeight.BOLD,
                                text_align=ft.TextAlign.CENTER
                            ),
                            bgcolor="pink",
                            border_radius=10,
                            width=15,
                            height=15

                        )
                    ]
                ),
                ft.Stack(
                    height=40,
                    width=60,
                    controls=[
                        ft.IconButton(ft.Icons.SHOPPING_CART_OUTLINED, icon_color=ft.Colors.BLACK,left=8),
                        ft.Container(
                            content=ft.Text(
                                "0",
                                size=10,
                                color=ft.Colors.WHITE,
                                weight=ft.FontWeight.BOLD
                            ),
                            bgcolor=ft.Colors.PINK,
                            border_radius=10,
                            width=16,
                            height=16,
                            alignment=ft.Alignment.CENTER
                            
                        )
                    ]
                ),

            ]
        )


        return(
            ft.Container(
                content=ft.Row(
                    controls=[header_row,search_bar,actions]
                
                ),
                bgcolor="white",
                padding=ft.Padding.symmetric(horizontal=40 , vertical=15),
                
            )
        )
# %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
# %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
# %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
# %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
# $$$$$$$$$$$$$$$$$$   ---   NAVBAR    ---  $$$$$$$$$$$$$$$$$$$

    categories_row=ft.Container(
        content=ft.Row(
            spacing=60,
            #margin=ft.Margin.only(left=50),
            controls=[
                ft.Text("Home", color="black",size=18 , weight=ft.FontWeight.BOLD,bgcolor=ft.Colors.WHITE),
                ft.Text("Men", color="black",size=18 , weight=ft.FontWeight.BOLD,bgcolor=ft.Colors.WHITE),
                ft.Text("Women", color="black",size=18 , weight=ft.FontWeight.BOLD,bgcolor=ft.Colors.WHITE),
                ft.Text("NewArrivals", color="black",size=18 , weight=ft.FontWeight.BOLD,bgcolor=ft.Colors.WHITE),
                ft.Text("Perfume Automazer", color="black",size=18 , weight=ft.FontWeight.BOLD,bgcolor=ft.Colors.WHITE),
                ]
            
        ),
        bgcolor=ft.Colors.WHITE,
        expand=True
    )

    sliding_panel=ft.Container(
        content=ft.Container(
            content=categories_row,
            padding=ft.Padding.only(left=10, right=10, bottom=10),
        ),
        height=0,
        clip_behavior=ft.ClipBehavior.HARD_EDGE,
        animate=ft.Animation(300,ft.AnimationCurve.EASE_OUT)
    )
    # 3. تابع باز و بسته کردن پنل
    def toggle_categories(e):
        if sliding_panel.height == 0:
            sliding_panel.height = 60
        else:
            sliding_panel.height = 0
        page.update()

    all_categories_btn=ft.TextButton(
            content=ft.Container(
                content=ft.Row(
                    [
                        ft.Icon(ft.Icons.DASHBOARD),
                        ft.Text("All Categories",color=ft.Colors.BLACK,weight=ft.FontWeight.BOLD),
                        ft.Icon(ft.Icons.KEYBOARD_ARROW_DOWN)
                    ]
                ),
                bgcolor=ft.Colors.PINK,
                width=150,
                height=40,
                border_radius=15,
                #padding=ft.Padding(),
            ),
            on_click=toggle_categories,
            
        )
        
        
# %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
# %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
# %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
# %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
# $$$$$$$$$$$$$$$$$$   ---   BANNER    ---  $$$$$$$$$$$$$$$$$$$
    images=[
        "image1.jpg",
        "image2.jpg",
        "image3.jpg",   
    ]

    switcher=ft.AnimatedSwitcher(
        content=ft.Image(src=images[0],expand=True,fit=ft.BoxFit.COVER,key="0",border_radius=15),
        transition=ft.AnimatedSwitcherTransition.FADE,
        duration=800,
        reverse_duration=400,
        expand=True
    )
      
    

    image_container = ft.Container(
        aspect_ratio=4/3,
        content=switcher,
        expand=True,
        #height=400,
        border_radius=15,
        clip_behavior=ft.ClipBehavior.HARD_EDGE,  # جلوگیری از بیرون‌زدگی تصویر
    )

        
    async def auto_cycle():
        index = 0
        while True:
            await asyncio.sleep(6)  # هر ۳ ثانیه یک‌بار
            index = (index + 1) % len(images)
            switcher.content = ft.Image(
                src=images[index],
                border_radius=15,
                expand=True,
                
                fit=ft.BoxFit.COVER,
                key=str(index)
            )
            page.update()    
# %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
# %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
# %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
# %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
    def categories_section():
        items=[
           
            ft.Stack(
                height=200,
                width=200,
                controls=[
                    ft.Container (
                        content=ft.IconButton(icon=ft.Image(src="image5.jpg",height=150,width=150,border_radius=25), icon_color=ft.Colors.BLACK),
                        top=0, 
                        left=0, 
                        right=0, # این سه خط باعث می‌شوند کانتینر کل عرض را بگیرد
                        alignment=ft.Alignment.TOP_CENTER, # وسط‌چین کردن آیکون      
                    ),
                    ft.Container(
                        top=180, # فاصله از بالای استک (باید بیشتر از ارتفاع آیکون باشد)
                        left=0, 
                        right=0,
                        alignment=ft.Alignment.TOP_CENTER, # وسط‌چین کردن متن
                        content=ft.Text("Men", color="black",size=18 , weight=ft.FontWeight.BOLD,bgcolor=ft.Colors.WHITE),
                        border_radius=10,
                        expand=True,
                        height=35,
                        
                        
                    )
                ]
            ),
            
        
            ft.Stack(
                height=200,
                width=200,
                controls=[
                    ft.Container (
                        content=ft.IconButton(icon=ft.Image(src="image6.jpg",height=150,width=150,border_radius=25), icon_color=ft.Colors.BLACK),
                        top=0, 
                        left=0, 
                        right=0, # این سه خط باعث می‌شوند کانتینر کل عرض را بگیرد
                        alignment=ft.Alignment.TOP_CENTER, # وسط‌چین کردن آیکون      
                    ),
                    ft.Container(
                        top=180, # فاصله از بالای استک (باید بیشتر از ارتفاع آیکون باشد)
                        left=0, 
                        right=0,
                        alignment=ft.Alignment.TOP_CENTER, # وسط‌چین کردن متن
                        content=ft.Text("Women", color="black",size=18 , weight=ft.FontWeight.BOLD,bgcolor=ft.Colors.WHITE),
                        border_radius=10,
                        expand=True,
                        height=35,
                    )
                ]
            ),
            
        
            ft.Stack(
                height=200,
                width=200,
                controls=[
                    ft.Container (
                        content=ft.IconButton(icon=ft.Image(src="image7.jpg",height=150,width=150,border_radius=25), icon_color=ft.Colors.BLACK),
                        top=0, 
                        left=0, 
                        right=0, # این سه خط باعث می‌شوند کانتینر کل عرض را بگیرد
                        alignment=ft.Alignment.TOP_CENTER, # وسط‌چین کردن آیکون      
                    ),
                    ft.Container(
                        top=180, # فاصله از بالای استک (باید بیشتر از ارتفاع آیکون باشد)
                        left=0, 
                        right=0,
                        alignment=ft.Alignment.TOP_CENTER, # وسط‌چین کردن متن
                        content=ft.Text("NewArrivals", color="black",size=18 , weight=ft.FontWeight.BOLD,bgcolor=ft.Colors.WHITE),
                        border_radius=10,
                        expand=True,
                        height=35,
                    )
                ]
            ),
            
        
            ft.Stack(
                height=200,
                width=200,
                controls=[
                    ft.Container (
                        content=ft.IconButton(icon=ft.Image(src="image8.jpg",height=150,width=150,border_radius=25), icon_color=ft.Colors.BLACK),
                        top=0, 
                        left=0, 
                        right=0, # این سه خط باعث می‌شوند کانتینر کل عرض را بگیرد
                        alignment=ft.Alignment.TOP_CENTER, # وسط‌چین کردن آیکون      
                    ),
                    ft.Container(
                        top=180, # فاصله از بالای استک (باید بیشتر از ارتفاع آیکون باشد)
                        left=0, 
                        right=0,
                        alignment=ft.Alignment.TOP_CENTER, # وسط‌چین کردن متن
                        content=ft.Text("Perfume Automazer", color="black",size=18 , weight=ft.FontWeight.BOLD,bgcolor=ft.Colors.WHITE),
                        border_radius=10,
                        expand=True,
                        height=35,
                    )
                ] 
            )
        ]

        items=items*3
            
        
        scroll_row = ft.Row(
            controls=items,
            spacing=10,
            scroll=ft.ScrollMode.AUTO,   # فعال‌سازی اسکرول افقی
            auto_scroll=False,           # برای اینکه scroll_to کار کند            
            )
        scroll_container = ft.Container(
            content=scroll_row,
            expand=True,
            height=210,
        )    
        
        def scroll_left(e):
            # delta منفی = حرکت به سمت چپ
            scroll_row.scroll_to(delta=-200, duration=300)
    
        def scroll_right(e):
            # delta مثبت = حرکت به سمت راست
            scroll_row.scroll_to(delta=200, duration=300)
        async def scroll_left(e):
            await scroll_row.scroll_to(delta=-200, duration=300)

        async def scroll_right(e):
            await scroll_row.scroll_to(delta=200, duration=300)
    
        # چیدمان اصلی: [دکمه چپ] [ردیف آیتم‌ها] [دکمه راست]
        main_row = ft.Row(
            controls=[
                ft.IconButton(icon=ft.Icons.ARROW_LEFT, on_click=scroll_left,bgcolor=ft.Colors.PINK),
                scroll_container,
                ft.IconButton(icon=ft.Icons.ARROW_RIGHT, on_click=scroll_right,bgcolor=ft.Colors.PINK),
            ],
            spacing=10,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            expand=True,
        )
       
        return(main_row)
       
        

        
        
    
        
            
            
        
        


    page.add(
        build_header(),
        all_categories_btn,
        sliding_panel,
        image_container,
        categories_section()
    )

    page.run_task(auto_cycle)

#دکمه شناور برای رفتن به ابتدای صفحه سایت

    page.floating_action_button = ft.FloatingActionButton(
        icon=ft.Icons.KEYBOARD_ARROW_UP,
        bgcolor=ft.Colors.PINK,
        foreground_color=ft.Colors.WHITE,
        shape=ft.CircleBorder(),
        on_click=lambda e:page.scroll_to(offset=0,duration=300),

    )


    

if __name__=="__main__":
    ft.run(main)