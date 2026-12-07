# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class RemoveMemberRequest(DaraModel):
    def __init__(
        self,
        member_arn: str = None,
        region_id: str = None,
    ):
        # The ARN of the user.
        # 
        # This parameter is required.
        self.member_arn = member_arn
        # The region ID.
        self.region_id = region_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.member_arn is not None:
            result['memberArn'] = self.member_arn

        if self.region_id is not None:
            result['regionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('memberArn') is not None:
            self.member_arn = m.get('memberArn')

        if m.get('regionId') is not None:
            self.region_id = m.get('regionId')

        return self

