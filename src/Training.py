 cate_row=ft.Container(
            expand=True,
            height=300,
            bgcolor=ft.Colors.WHITE,
            border_radius=15,
            padding=10,
            shadow=ft.BoxShadow(
                spread_radius=1,
                blur_radius=10,
                color=ft.Colors.with_opacity(0.1, ft.Colors.BLACK),
                offset=ft.Offset(0, 4),
            ),
            content=ft.Row(
                spacing=5,
                scroll=ft.ScrollMode.AUTO,   # فعال‌سازی اسکرول افقی
                auto_scroll=False,      
                controls=items
                    
                    
                

            )
        )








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
            ),

        ]