# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ReplyTicketRequest(DaraModel):
    def __init__(
        self,
        content: str = None,
        sec_content: str = None,
        ticket_id: str = None,
    ):
        # This parameter is required.
        self.content = content
        self.sec_content = sec_content
        # This parameter is required.
        self.ticket_id = ticket_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content is not None:
            result['Content'] = self.content

        if self.sec_content is not None:
            result['SecContent'] = self.sec_content

        if self.ticket_id is not None:
            result['TicketId'] = self.ticket_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Content') is not None:
            self.content = m.get('Content')

        if m.get('SecContent') is not None:
            self.sec_content = m.get('SecContent')

        if m.get('TicketId') is not None:
            self.ticket_id = m.get('TicketId')

        return self

