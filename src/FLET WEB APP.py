import flet as ft
import flet_shadcn_ui as shad

def main (page: ft.Page):
    page.title="StyleHub - Online Shop "
    page.bgcolor="#F1E4E4"
    page.padding=0
    page.scroll=ft.ScrollMode.AUTO
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    # $$$$$$ HEADER $$$$$$

    def build_header():
        header_row=ft.Row(
            
            controls=[
                
                ft.Icon(ft.Icons.SHOPPING_BAG,color="pink",size=32),
                ft.Text("Perfume",color="black",size=24,weight=ft.FontWeight.BOLD),
                ft.Text("Shop",color="pink",size=24,weight=ft.FontWeight.BOLD)
            ],
            
            spacing=5
        )

        search_bar=ft.Container(
            bgcolor=ft.Colors.GREY_200,       
            border_radius=30,                 
            width=400,
            margin=ft.Margin.only(left=50),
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
            margin=ft.Margin.only(left=300),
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

# $$$$$$$$$$$$$$$ NAVBAR $$$$$$$$$$$$$$$$$$$$
    categories_row=ft.Container(
        content=ft.Row(
            spacing=60,
            margin=ft.Margin.only(left=50),
            controls=[
                ft.Text("Home", color="black",size=18 , weight=ft.FontWeight.BOLD,bgcolor=ft.Colors.WHITE),
                ft.Text("Men", color="black",size=18 , weight=ft.FontWeight.BOLD,bgcolor=ft.Colors.WHITE),
                ft.Text("Women", color="black",size=18 , weight=ft.FontWeight.BOLD,bgcolor=ft.Colors.WHITE),
                ft.Text("NewArrivals", color="black",size=18 , weight=ft.FontWeight.BOLD,bgcolor=ft.Colors.WHITE),
                ft.Text("Accessories", color="black",size=18 , weight=ft.FontWeight.BOLD,bgcolor=ft.Colors.WHITE),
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
        
        
    
    images=[]

    switcher=ft.AnimatedSwitcher(
        content=ft.Image(src=image[0],width= , height= , fit=ft.ImageFit.COVER),
        transition=ft.AnimatedSwitcherTransition.FADE,
        duration=800,
        reserve_duration=400
    )


        
        
        
        
        
            
            
        
        


    page.add(
        build_header(),
        all_categories_btn,
        sliding_panel
      #  build_navbar(),
    )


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