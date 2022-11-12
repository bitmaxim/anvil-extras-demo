from ._anvil_designer import MessagingDemoTemplate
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
# Derived from the Anvil Extras documentation published at https://github.com/anvilistas/anvil-extras


@navigation.register(name="messaging", title="Publish/Subscribe Messaging")
class MessagingDemo(MessagingDemoTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.