import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.server
from ._anvil_designer import MySubscribingFormTemplate
from .common import publisher
# SPDX-License-Identifier: MIT
#
# Copyright (c) 2021 The Anvil Extras project team members listed at
# https://github.com/anvilistas/anvil-extras/graphs/contributors
#
# Derived from the Anvil Extras documentation published at https://github.com/anvilistas/anvil-extras


class MySubscribingForm(MySubscribingFormTemplate):
    def __init__(self, **properties):
        self.init_components(**properties)

    def general_messages_handler(self, message):
        if message.title == "Hello world":
            self.label_2.text += message.title + "\n"

    def button_1_click(self, **event_args):
        """This method is called when the button is clicked"""
        self.button_1.enabled = False
        publisher.subscribe(
            channel="general", subscriber=self, handler=self.general_messages_handler
        )
        self.button_2.enabled = True
        
    def button_2_click(self, **event_args):
        """This method is called when the button is clicked"""
        self.button_2.enabled = False
        publisher.unsubscribe(channel="general", subscriber=self)
        self.button_1.enabled = True


