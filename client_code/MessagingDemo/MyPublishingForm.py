import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.server
from ._anvil_designer import MyPublishingFormTemplate
from .common import publisher
# SPDX-License-Identifier: MIT
#
# Copyright (c) 2021 The Anvil Extras project team members listed at
# https://github.com/anvilistas/anvil-extras/graphs/contributors
#
# Derived from the Anvil Extras documentation published at https://github.com/anvilistas/anvil-extras


class MyPublishingForm(MyPublishingFormTemplate):
    def __init__(self, **properties):
        self.init_components(**properties)

    def button_1_click(self, **event_args):
        """This method is called when the button is clicked"""
        publisher.publish(channel="general", title="Hello world")


