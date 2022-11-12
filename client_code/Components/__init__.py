from ._anvil_designer import ComponentsTemplate
from anvil import *
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.server
from anvil_extras import navigation
# SPDX-License-Identifier: MIT
#
# Copyright (c) 2021 The Anvil Extras project team members listed at
# https://github.com/anvilistas/anvil-extras/graphs/contributors
#
# Derived from the Anvil Extras Demo published at https://github.com/anvilistas/anvil-extras


@navigation.register(name="components", title="Components")
class Components(ComponentsTemplate):
    def __init__(self, **properties):
        # Set Form properties and Data Bindings.
        self.init_custom_slider_formatter()

        self.progress = 0
        self.item = self.default_item = dict(
            values=self.slider_1.start,
            agree=self.slider_2.value,
            chips=["a", "b", "c"],
            autocomplete_text="",
        )
        self.init_components(**properties)

    def content_panel_show(self, **event_args):
        """This method is called when the column panel is shown on the screen"""
        self.sliders_rich_text_1.data = {"margin": self.slider_1.margin, 
                                         "limit": self.slider_1.limit, 
                                         "padding": self.slider_1.padding}
        #print(self.content_panel.col_widths)
        self.content_panel.col_widths = '{"KDFNSZ":74,"KYLPUD":3,"JTSXEA":3,"RTDPSU":3,"IUOQUX":74,"WFIXYS":3}''

    ###### SLIDER ######
    def set_slider_text_boxes(self):
        self.text_box_left.text, self.text_box_right.text = self.slider_1.formatted_values

    def slider_1_button_reset_click(self, **event_args):
        """This method is called when the button is clicked"""
        self.slider_1.reset()
        self.set_slider_text_boxes()

    def slider_1_change(self, handle, **event_args):
        """This method is called when the slider has finished sliding"""
        print(
            f"slider 1 change\nhandle={handle} | value={self.slider_1.values[handle]} | formatted={self.slider_1.formatted_values[handle]}"
        )

    def slider_1_slide(self, handle, **event_args):
        """This method is called when the slider is sliding or dragging"""
        self.set_slider_text_boxes()
        print(
            f"slider 1 slide\nhandle={handle} | value={self.slider_1.values[handle]} | formatted={self.slider_1.formatted_values[handle]}"
        )

    def slider_1_textbox_enter(self, **event_args):
        """This method is called when the user presses Enter in this text box"""
        self.slider_1.values = self.text_box_left.text, self.text_box_right.text
        self.set_slider_text_boxes()        
        
    ###### SLIDER WITH CUSTOM FORMATTER
    def init_custom_slider_formatter(self):
        num_to_desc = {
            -5: "strongly disagree",
            -2.5: "disagree",
            0: "neutral",
            2.5: "agree",
            5: "strongly agree",
        }

        desc_to_num = {v: k for k, v in num_to_desc.items()}

        self.slider_2.format = {
            # to should return a str
            "to": lambda num: num_to_desc.get(num, str(num)),
            # from should return a number - if it fails then an attempt will be made to convert the str to float
            "from": lambda desc: desc_to_num[desc],
        }

        ### it's also possible to provide a custom formatter to tooltips - only to is required
        self.slider_2.tooltips = {"to": lambda num: format(num, ".1f")}

    def slider_2_change(self, handle, **event_args):
        """This method is called when the slider has finished sliding"""
        print(f"slider 2 changed\nvalue={self.slider_2.value} | formatted={self.slider_2.formatted_value}")

    def slider_down_click(self, **event_args):
        """This method is called when the button is clicked"""
        self.slider_2.value -= self.slider_2.step
        self.update_item_agree()

    def slider_2_button_reset_click(self, **event_args):
        """This method is called when the button is clicked"""
        self.slider_2.reset()
        self.update_item_agree()

    def slider_up_click(self, **event_args):
        """This method is called when the button is clicked"""
        self.slider_2.value += self.slider_2.step
        self.update_item_agree()

    def update_item_agree(self):
        """This method is called when the slider values are updated from code"""
        self.item["agree"] = self.slider_2.value
        print(f"slider 2 set\nvalue={self.slider_2.value} | formatted={self.slider_2.formatted_value}")

    ###### MULTI SELECT ######
    def multi_select_drop_down_1_change(self, **event_args):
        """This method is called when the selected values change"""
        print(self.multi_select_drop_down_1.selected)

    ###### TABS ######
    def tabs_1_tab_click(self, tab_index, tab_title, **event_args):
        """This method is called when a tab is clicked"""
        self.tabs_label.text = f"{tab_title} is visible"

    ###### QUILL ######
    def quill_text_change(self, **event_args):
        """This method is called when the quill text changes"""
        print(self.quill.get_html())
        
    ###### CHIPSINPUT ######
    def chips_input_1_chips_changed(self, **event_args):
      """This method is called when a chip is added or removed"""
      print(self.item["chips"])
      
    ###### AUTOCOMPLETE ######
    def autocomplete_event(self, event_name, **event_args):
        print("autocomplete", event_name, self.item["autocomplete_text"])

    def switch_1_change(self, **event_args):
        """This method is called when this switch is checked or unchecked"""
        print("switch", self.switch_1.checked)

    ###### PROGRESS BAR DETERMINATE ######
    def timer_1_tick(self, **event_args):
        if self.progress <= 1:        
            self.progress += 0.01
            self.progress_bar_determinate.progress = self.progress
        else:
            self.timer_1.interval = 0

    def progress_bar_determinate_reset_button_click(self, **event_args):
      """This method is called when the button is clicked"""
      self.progress = 0
      self.refresh_data_bindings()
      self.timer_1.interval = 0.1

