# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeSasEcsAttachMsgRequest(DaraModel):
    def __init__(
        self,
        ecs_uu_id: str = None,
        lang: str = None,
        page_number: int = None,
        page_size: int = None,
    ):
        # The UUID of the ECS asset in Security Center.
        # 
        # This parameter is required.
        self.ecs_uu_id = ecs_uu_id
        # The language of the returned information. Valid values:
        # - zh: Chinese.
        # - en: English.
        # 
        # If you do not specify this parameter or specify another value, Chinese is returned.
        self.lang = lang
        # The page number to query. Pages start from 1.
        # 
        # This parameter is required.
        self.page_number = page_number
        # The number of entries to return on each page. Valid values: 1 to 100.
        # 
        # This parameter is required.
        self.page_size = page_size

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ecs_uu_id is not None:
            result['EcsUuID'] = self.ecs_uu_id

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EcsUuID') is not None:
            self.ecs_uu_id = m.get('EcsUuID')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        return self

