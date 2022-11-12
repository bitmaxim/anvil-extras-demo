from ._anvil_designer import StorageDemoTemplate
from anvil import *
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.server
from anvil_extras import navigation
from anvil_extras.storage import local_storage, indexed_db
import json
# SPDX-License-Identifier: MIT
#
# Copyright (c) 2021 The Anvil Extras project team members listed at
# https://github.com/anvilistas/anvil-extras/graphs/contributors
#
# Derived from the Anvil Extras documentation published at https://github.com/anvilistas/anvil-extras

@navigation.register(name="storage", title="Local Storage")
class StorageDemo(StorageDemoTemplate):
    def __init__(self, **properties):
        self.init_components(**properties)

    def form_show(self, **event_args):
        """This method is called when the column panel is shown on the screen"""
        self.update_output()

    def update_output(self):
        if self.drop_down_1.selected_value == "local_storage":
            items = local_storage.items()
        else:
            items = indexed_db.items()
        pairs = ", ".join(f"{key!r}: {val!r}" for key, val in items)
        self.text_area_1.text = f"Storage({{{pairs}}})"        

    def drop_down_1_change(self, **event_args):
        """This method is called when an item is selected"""
        self.update_output()            
            
    def button_1_click(self, **event_args):
        """This method is called when the button is clicked"""
        #storage = self.drop_down_1.selected_value
        #storage["example_key"] = self.text_box_1.text
        self.json_error_label.visible = False
        key = self.text_box_1.text
        value = self.text_box_2.text
        if self.radio_button_1.get_group_value() == "json":
            try:
                value = json.loads(value)
            except: # Skulpt is missing JSONDecodeError
                self.json_error_label.visible = True
                return
        if self.drop_down_1.selected_value == "local_storage":
            local_storage[key] = value
        else:
            indexed_db[key] = value
        self.text_box_1.text = ""
        self.text_box_2.text = ""
        self.update_output()

    def text_box_1_change(self, **event_args):
      """This method is called when the text in this text box is edited"""
      self.button_1.enabled = len(self.text_box_1.text)


