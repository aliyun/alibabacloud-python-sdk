# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeRegionsRequest(DaraModel):
    def __init__(
        self,
        ali_uid: int = None,
        biz_type: str = None,
        query_region: str = None,
    ):
        # The Alibaba Cloud account UID, which is typically injected by the gateway based on the caller identity.
        self.ali_uid = ali_uid
        # The business type, which is used to determine whether a special region uses a special management center. This takes effect when the supported business types configured for the special region include this value or **default**. If you do not specify this parameter, the default value is **default**. The valid values are driven by server-side configurations.
        self.biz_type = biz_type
        # Specifies the ID of the region to query. If you specify this parameter, only the endpoint information for the specified region is returned. If the region is not configured, an empty list is returned.
        self.query_region = query_region

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ali_uid is not None:
            result['AliUid'] = self.ali_uid

        if self.biz_type is not None:
            result['BizType'] = self.biz_type

        if self.query_region is not None:
            result['QueryRegion'] = self.query_region

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AliUid') is not None:
            self.ali_uid = m.get('AliUid')

        if m.get('BizType') is not None:
            self.biz_type = m.get('BizType')

        if m.get('QueryRegion') is not None:
            self.query_region = m.get('QueryRegion')

        return self

