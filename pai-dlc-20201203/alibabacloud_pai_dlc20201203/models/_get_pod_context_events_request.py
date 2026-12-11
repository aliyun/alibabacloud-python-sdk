# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetPodContextEventsRequest(DaraModel):
    def __init__(
        self,
        back_lines: int = None,
        forward_lines: int = None,
        id: str = None,
        token: str = None,
    ):
        # The number of context events to retrieve before the event.
        self.back_lines = back_lines
        # The number of context events to retrieve after the event.
        self.forward_lines = forward_lines
        # The ID of the event, which is used to retrieve the related context.
        self.id = id
        # The temporary token used for authentication.
        self.token = token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.back_lines is not None:
            result['BackLines'] = self.back_lines

        if self.forward_lines is not None:
            result['ForwardLines'] = self.forward_lines

        if self.id is not None:
            result['Id'] = self.id

        if self.token is not None:
            result['Token'] = self.token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BackLines') is not None:
            self.back_lines = m.get('BackLines')

        if m.get('ForwardLines') is not None:
            self.forward_lines = m.get('ForwardLines')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Token') is not None:
            self.token = m.get('Token')

        return self

