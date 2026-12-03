# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteTerminalGroupRequest(DaraModel):
    def __init__(
        self,
        main_biz_type: str = None,
        terminal_group_id: str = None,
    ):
        # The business type of the terminal.
        self.main_biz_type = main_biz_type
        # The ID of the terminal group to delete.
        self.terminal_group_id = terminal_group_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.main_biz_type is not None:
            result['MainBizType'] = self.main_biz_type

        if self.terminal_group_id is not None:
            result['TerminalGroupId'] = self.terminal_group_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MainBizType') is not None:
            self.main_biz_type = m.get('MainBizType')

        if m.get('TerminalGroupId') is not None:
            self.terminal_group_id = m.get('TerminalGroupId')

        return self

