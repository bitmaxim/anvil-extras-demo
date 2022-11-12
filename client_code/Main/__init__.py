from ._anvil_designer import MainTemplate
from anvil import *
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.server
from anvil_extras import navigation
from .. import Components
from .. import AutoRefreshDemo
from .. import MessagingDemo
from .. import PageBreakDemo
from .. import StorageDemo
# SPDX-License-Identifier: MIT
#
# Copyright (c) 2021 The Anvil Extras project team members listed at
# https://github.com/anvilistas/anvil-extras/graphs/contributors
#
# Derived from the Anvil Extras documentation published at https://github.com/anvilistas/anvil-extras
menu = [
    dict(text="Components", target="components", icon="fa:wrench", bold=True),
    dict(text="Auto-Refresh", target="auto-refresh", icon="fa:link"), 
    dict(text="Messaging", target="messaging", icon="fa:comments-o"),
    dict(text="PageBreak", target="page_break", icon="fa:file-pdf-o"),
    dict(text="Local Storage", target="storage", icon="fa:floppy-o"),
]


class Main(MainTemplate):
    def __init__(self, **properties):
        # Set Form properties and Data Bindings.
        navigation.build_menu(self.menu_panel, menu)
        self.init_components(**properties)
  
    def form_show(self, **event_args):
        """This method is called when the HTML panel is shown on the screen"""
        navigation.go_to("components")
