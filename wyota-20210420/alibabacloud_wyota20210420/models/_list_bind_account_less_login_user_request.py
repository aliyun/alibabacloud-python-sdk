# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class ListBindAccountLessLoginUserRequest(DaraModel):
    def __init__(
        self,
        client_type: int = None,
        end_user_ids: List[str] = None,
        main_biz_type: str = None,
    ):
        # The terminal type. Valid values: 1: Zero client. 2: Soft client.
        self.client_type = client_type
        # The list of user logon identifiers.
        self.end_user_ids = end_user_ids
        # The main business type.
        self.main_biz_type = main_biz_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_type is not None:
            result['ClientType'] = self.client_type

        if self.end_user_ids is not None:
            result['EndUserIds'] = self.end_user_ids

        if self.main_biz_type is not None:
            result['MainBizType'] = self.main_biz_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientType') is not None:
            self.client_type = m.get('ClientType')

        if m.get('EndUserIds') is not None:
            self.end_user_ids = m.get('EndUserIds')

        if m.get('MainBizType') is not None:
            self.main_biz_type = m.get('MainBizType')

        return self

