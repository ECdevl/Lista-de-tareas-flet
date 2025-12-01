import flet as ft








class Tarea(ft.Container):
    def __init__(self, nombre:str, descripcion, check=None):
        super().__init__()
        self.task = nombre
        self.desc = descripcion
        self.alignment=ft.alignment.center
        self.check = ft.Checkbox(value=False)
        self.content= ft.Row([self.check,ft.Text(f"{self.task}\n{self.desc}",size=15,font_family="Segoe UI",weight="bold")])
    
    @property
    def value(self):
        return self.check.value    





class InputUsuario(ft.Column):
    def __init__(self, aniadir,eliminar):
        super().__init__()
        nombre_tarea_input = ft.TextField(hint_text="Nombre de Tarea", color=ft.Colors.BLACK)
        description_tarea_input = ft.TextField(hint_text="Descripcion de tarea",multiline=False, color=ft.Colors.BLACK)
        nombre_tarea_input.bgcolor = ft.Colors.WHITE
        description_tarea_input.bgcolor = ft.Colors.WHITE

        btn_eliminar = ft.Button("Eliminar Completadas", icon=ft.Icons.REMOVE_CIRCLE_ROUNDED,bgcolor="#EC221F",color=ft.Colors.WHITE,on_click=eliminar)
        btn_nuevo = ft.Button("+ Añadir Tarea",bgcolor="#14AE5C",color=ft.Colors.WHITE,on_click=lambda e: aniadir(nombre_tarea_input.value,description_tarea_input.value))
        self.controls=[ft.Container(
                nombre_tarea_input,
                alignment=ft.alignment.top_center,
            ),
            ft.Container(
                description_tarea_input,
                alignment=ft.alignment.top_center
            ),
             ft.Row(
            [
            ft.Container(
                btn_nuevo,
                alignment=ft.alignment.top_center
            ),
            ft.Container(btn_eliminar ,alignment=ft.alignment.top_center),
            ],
            alignment=ft.MainAxisAlignment.CENTER
            
             )
        
             ]
        self.expand = False
        self.alignment = ft.MainAxisAlignment.START

class ListaTareas(ft.ListView):
    def __init__(self):
        super().__init__()
        self.spacing=10
        self.expand = 1
        self.controls=[]



        

def main(page: ft.Page):
    lista = ListaTareas()
    for key in page.client_storage.get_keys(""):
        valor = page.client_storage.get(key)
        savedTask = Tarea(key,valor)
        lista.controls.append(savedTask)
 


    def nuevo(titulo:str,descript:str):
        newTask = Tarea(titulo,descript)
        lista.controls.append(newTask)
        page.client_storage.set(titulo,descript)
        page.update()
        
    
    def delete(e=None):
        nuevas = []
        
        for item in lista.controls:
            if isinstance(item, Tarea):
                if item.check.value:  # marcada → borrar
                    # convertir siempre el label a string
                    page.client_storage.remove(item.task)
                else:
                    nuevas.append(item)
            else:
                nuevas.append(item)

        lista.controls = nuevas
        lista.update()




    
    page.bgcolor = "#454545"
    page.title = "Lista de Tareas"
    page.window.width = 640
    page.window.height = 480
    page.window.resizable = False

    



    page.add(
        InputUsuario(nuevo,delete),
        lista
    )

        


ft.app(main)
