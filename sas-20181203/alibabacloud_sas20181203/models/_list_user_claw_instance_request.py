# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListUserClawInstanceRequest(DaraModel):
    def __init__(
        self,
        claw_id: str = None,
        current_page: int = None,
        lang: str = None,
        page_size: int = None,
        source_ip: str = None,
    ):
        # The instance ID for exact filtering. If you do not specify this parameter, all matched instances are returned.
        self.claw_id = claw_id
        # The page number. Default value: 1. Note: The server currently only echoes this value and does not actually paginate the list.
        self.current_page = current_page
        # A reserved parameter. The current version of the server does not use this parameter. Specifying this parameter does not take effect.
        self.lang = lang
        # The number of entries to return on each page. Default value: 20. Note: The server currently only echoes this value and does not actually paginate the list. All matched instances are returned.
        self.page_size = page_size
        # The source IP address of the request. You do not need to specify this parameter. The system automatically retrieves it.
        self.source_ip = source_ip

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.claw_id is not None:
            result['ClawId'] = self.claw_id

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.source_ip is not None:
            result['SourceIp'] = self.source_ip

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClawId') is not None:
            self.claw_id = m.get('ClawId')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('SourceIp') is not None:
            self.source_ip = m.get('SourceIp')

        return self

