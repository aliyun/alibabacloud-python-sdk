# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AutoUpgradeInOneGroupRequest(DaraModel):
    def __init__(
        self,
        main_biz_type: str = None,
        terminal_group_id: str = None,
        wake_up_by_agw: bool = None,
    ):
        # The main business type.
        self.main_biz_type = main_biz_type
        # The ID of the group.
        self.terminal_group_id = terminal_group_id
        # Specifies whether to wake up terminals by using the Wuying gateway.
        self.wake_up_by_agw = wake_up_by_agw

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

        if self.wake_up_by_agw is not None:
            result['WakeUpByAgw'] = self.wake_up_by_agw

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MainBizType') is not None:
            self.main_biz_type = m.get('MainBizType')

        if m.get('TerminalGroupId') is not None:
            self.terminal_group_id = m.get('TerminalGroupId')

        if m.get('WakeUpByAgw') is not None:
            self.wake_up_by_agw = m.get('WakeUpByAgw')

        return self

