import flet as ft

def main(page:ft.page):
   # page.Theme=ft.ThemeMode.LIGHT,
    page.add(
        ft.SafeArea(
           content=ft.Row(
               spacing=50,
               alignment=ft.MainAxisAlignment.START,
               vertical_alignment=ft.CrossAxisAlignment.START,
               controls=[
                   ft.Container(
                       bgcolor="#034180",
                       width=220,
                       height=page.height
                   ),
                   ft.Container(
                       bgcolor="#099b46",
                       
                       expand=True,
                       height=page.height
                   ),
                   ft.Container(
                    bgcolor="#EC0909",
                    width=220,
                    height=page.height
                   ),
                    ft.Container(
                    bgcolor="#EC0909",
                    width=220,
                    height=page.height
                    )
               ]
           )
        )
            
        
    )
if __name__=="__main__":
    ft.run(main=main)