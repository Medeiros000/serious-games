import ipywidgets as widgets

import os

class FileBrowser(object):
    def __init__(self):
        self.path = os.getcwd()
        self._update_files()
        self.layoutButtons = widgets.Layout(width='auto')

    def _update_files(self):
        self.dirs = list()
        for f in os.listdir(self.path):
            ff = os.path.join(self.path, f)
            if os.path.isdir(ff):
                self.dirs.append(f)

    def widget(self):
        box = widgets.VBox()
        self._update(box)
        return box

    def _update(self, box):
        def on_click(b):
            if b.description == '..':
                self.path = os.path.split(self.path)[0]
            else:
                self.path = os.path.join(self.path, b.description)
            self._update_files()
            self._update(box)

        buttons = []
        button = widgets.Button(description='..', background_color='#d0d0ff', layout=self.layoutButtons)
        button.on_click(on_click)
        buttons.append(button)
        if os.path.isdir(self.path):
            for f in self.dirs:
                button = widgets.Button(description=f, background_color='#d0d0ff', layout=self.layoutButtons)
                button.on_click(on_click)
                buttons.append(button)
        box.children = tuple([widgets.HTML("<h4>%s</h4>" % (self.path,))] + buttons)
