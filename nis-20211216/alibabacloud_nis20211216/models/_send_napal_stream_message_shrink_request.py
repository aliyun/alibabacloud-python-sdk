# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SendNapalStreamMessageShrinkRequest(DaraModel):
    def __init__(
        self,
        configuration_shrink: str = None,
        message_shrink: str = None,
        metadata_shrink: str = None,
    ):
        # The request configuration object.
        self.configuration_shrink = configuration_shrink
        # The message body object that contains user input and conversation context information.
        self.message_shrink = message_shrink
        # The additional request information.
        self.metadata_shrink = metadata_shrink

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.configuration_shrink is not None:
            result['Configuration'] = self.configuration_shrink

        if self.message_shrink is not None:
            result['Message'] = self.message_shrink

        if self.metadata_shrink is not None:
            result['Metadata'] = self.metadata_shrink

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Configuration') is not None:
            self.configuration_shrink = m.get('Configuration')

        if m.get('Message') is not None:
            self.message_shrink = m.get('Message')

        if m.get('Metadata') is not None:
            self.metadata_shrink = m.get('Metadata')

        return self

