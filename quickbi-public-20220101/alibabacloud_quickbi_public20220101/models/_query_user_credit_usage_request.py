# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class QueryUserCreditUsageRequest(DaraModel):
    def __init__(
        self,
        page_num: int = None,
        page_size: int = None,
        user_group_ids: str = None,
        user_ids: str = None,
    ):
        # The page number. Pages start from 1. Default value: 1.
        self.page_num = page_num
        # The number of entries to return on each page. Valid values: 1 to 100. Default value: 20.
        self.page_size = page_size
        # The list of user group IDs to query, separated by commas. Members of child user groups are recursively included.
        self.user_group_ids = user_group_ids
        # The list of user IDs to query, separated by commas. If both UserIds and UserGroupIds are specified, the union of the two is used. If neither is specified, all active members in the organization are queried.
        self.user_ids = user_ids

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.page_num is not None:
            result['PageNum'] = self.page_num

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.user_group_ids is not None:
            result['UserGroupIds'] = self.user_group_ids

        if self.user_ids is not None:
            result['UserIds'] = self.user_ids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PageNum') is not None:
            self.page_num = m.get('PageNum')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('UserGroupIds') is not None:
            self.user_group_ids = m.get('UserGroupIds')

        if m.get('UserIds') is not None:
            self.user_ids = m.get('UserIds')

        return self

