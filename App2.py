from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.graphics import Color, Rectangle

class VentanaPrincipal(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'vertical'
        
        layout1 = BoxLayout(size_hint_y=1)
        with layout1.canvas.before:
            Color(1, 0, 0, 1)
            self.rect1 = Rectangle(pos=layout1.pos, size=layout1.size)
        layout1.add_widget(Label(text='Ventana 1', color=(1,1,1,1)))
        layout1.bind(pos=self.update_rect, size=self.update_rect)
        
        layout2 = BoxLayout(size_hint_y=1)
        with layout2.canvas.before:
            Color(0, 1, 0, 1)
            self.rect2 = Rectangle(pos=layout2.pos, size=layout2.size)
        layout2.add_widget(Label(text='Ventana 2', color=(1,1,1,1)))
        layout2.bind(pos=self.update_rect, size=self.update_rect)
        
        layout3 = BoxLayout(size_hint_y=1)
        with layout3.canvas.before:
            Color(0, 0, 1, 1)
            self.rect3 = Rectangle(pos=layout3.pos, size=layout3.size)
        layout3.add_widget(Label(text='Ventana 3', color=(1,1,1,1)))
        layout3.bind(pos=self.update_rect, size=self.update_rect)
        
        self.add_widget(layout1)
        self.add_widget(layout2)
        self.add_widget(layout3)
        
    def update_rect(self, instance, value):
        instance.canvas.before.clear()
        with instance.canvas.before:
            if instance == self.children[2]:
                Color(1, 0, 0, 1)
            elif instance == self.children[1]:
                Color(0, 1, 0, 1)
            else:
                Color(0, 0, 1, 1)
            Rectangle(pos=instance.pos, size=instance.size)

class MiApp(App):
    def build(self):
        return VentanaPrincipal()

if __name__ == '__main__':
    MiApp().run()