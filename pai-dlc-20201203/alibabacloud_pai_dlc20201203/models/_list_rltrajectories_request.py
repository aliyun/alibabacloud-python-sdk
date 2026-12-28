# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListRLTrajectoriesRequest(DaraModel):
    def __init__(
        self,
        end_time: str = None,
        page_number: int = None,
        page_size: int = None,
        prompt_uid: str = None,
        start_time: str = None,
    ):
        # The end time of the query window in UTC RFC3339 format. Default value: now.
        self.end_time = end_time
        # The page number, starting from 1. This parameter must be provided together with PageSize. If neither is provided, the default pagination settings are used: PageNumber=1 and PageSize=10.
        self.page_number = page_number
        # The number of entries per page. Maximum value: 1000. This parameter must be provided together with PageNumber. If neither is provided, the default value is 10.
        self.page_size = page_size
        # The sample UID.
        # 
        # This parameter is required.
        self.prompt_uid = prompt_uid
        # The start time of the query window in UTC RFC3339 format. Default value: EndTime-7d.
        self.start_time = start_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.prompt_uid is not None:
            result['PromptUid'] = self.prompt_uid

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('PromptUid') is not None:
            self.prompt_uid = m.get('PromptUid')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        return self

