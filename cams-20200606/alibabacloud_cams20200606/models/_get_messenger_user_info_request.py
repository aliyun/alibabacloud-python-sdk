# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetMessengerUserInfoRequest(DaraModel):
    def __init__(
        self,
        cust_space_id: str = None,
        query_id: str = None,
    ):
        # The space ID of the ISV sub-customer or the instance ID of the direct customer.
        # 
        # This parameter is required.
        self.cust_space_id = cust_space_id
        # The query ID.
        # 
        # This parameter is required.
        self.query_id = query_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cust_space_id is not None:
            result['CustSpaceId'] = self.cust_space_id

        if self.query_id is not None:
            result['QueryId'] = self.query_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CustSpaceId') is not None:
            self.cust_space_id = m.get('CustSpaceId')

        if m.get('QueryId') is not None:
            self.query_id = m.get('QueryId')

        return self

