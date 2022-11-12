from ._anvil_designer import NoAutoRefreshTemplate
from anvil import *
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.server
from anvil_extras.utils import auto_refreshing
# SPDX-License-Identifier: MIT
#
# Copyright (c) 2021 The Anvil Extras project team members listed at
# https://github.com/anvilistas/anvil-extras/graphs/contributors
#
# Derived from the Anvil Extras Demo published at https://github.com/anvilistas/anvil-extras


class NoAutoRefresh(NoAutoRefreshTemplate):
    def __init__(self, **properties):
        # Set Form properties and Data Bindings.
        self.item = dict(
            tally=100,
            counter=0,
        )
        self.init_components(**properties)

        # Any code you write here will run when the form opens.
    
    def minus_button_click(self, **event_args):
        self.item["tally"] -= 1
        self.item["counter"] += 1
        print("without:", self.item)

    def plus_button_click(self, **event_args):
        self.item["tally"] += 1
        self.item["counter"] += 1
        print("without:", self.item)
       
    ### Without @auto_refreshing, need extra code like this to trigger refresh ###
    def manual_button_click(self, **event_args):
        self.item = self.item
        ### This would also work: ###
        #self.refresh_data_bindings()

    