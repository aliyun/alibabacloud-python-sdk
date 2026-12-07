# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SetLoginConfigRequest(DaraModel):
    def __init__(
        self,
        main_biz_type: str = None,
        office_site_id: str = None,
        terminal_group_id: str = None,
    ):
        # The main business type.
        self.main_biz_type = main_biz_type
        # The ID of the office network used to configure passwordless logon.
        self.office_site_id = office_site_id
        # The ID of the terminal group for which to configure passwordless logon.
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

        if self.office_site_id is not None:
            result['OfficeSiteId'] = self.office_site_id

        if self.terminal_group_id is not None:
            result['TerminalGroupId'] = self.terminal_group_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MainBizType') is not None:
            self.main_biz_type = m.get('MainBizType')

        if m.get('OfficeSiteId') is not None:
            self.office_site_id = m.get('OfficeSiteId')

        if m.get('TerminalGroupId') is not None:
            self.terminal_group_id = m.get('TerminalGroupId')

        return self

