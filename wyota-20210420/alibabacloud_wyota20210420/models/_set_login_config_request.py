# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SetLoginConfigRequest(DaraModel):
    def __init__(
        self,
        hide_org_id_page: bool = None,
        main_biz_type: str = None,
        office_site_id: str = None,
        terminal_group_id: str = None,
    ):
        # 控制纳管软终端在登录流程中是否隐藏组织 ID 页面。取值：true（隐藏）、false（不隐藏，默认）。不传时保留分组原有配置。
        self.hide_org_id_page = hide_org_id_page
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
        if self.hide_org_id_page is not None:
            result['HideOrgIdPage'] = self.hide_org_id_page

        if self.main_biz_type is not None:
            result['MainBizType'] = self.main_biz_type

        if self.office_site_id is not None:
            result['OfficeSiteId'] = self.office_site_id

        if self.terminal_group_id is not None:
            result['TerminalGroupId'] = self.terminal_group_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('HideOrgIdPage') is not None:
            self.hide_org_id_page = m.get('HideOrgIdPage')

        if m.get('MainBizType') is not None:
            self.main_biz_type = m.get('MainBizType')

        if m.get('OfficeSiteId') is not None:
            self.office_site_id = m.get('OfficeSiteId')

        if m.get('TerminalGroupId') is not None:
            self.terminal_group_id = m.get('TerminalGroupId')

        return self

