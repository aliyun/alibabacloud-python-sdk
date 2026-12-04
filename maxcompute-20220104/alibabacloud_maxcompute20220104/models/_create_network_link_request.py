# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateNetworkLinkRequest(DaraModel):
    def __init__(
        self,
        body: str = None,
    ):
        # The JSON request body. The name parameter specifies the connection name, type specifies the connection type, region specifies the region ID, and vpcId specifies the VPC ID. For the PASSTHROUGH type, provide passthroughProperties (vSwitchId and securityGroup). For the REVERSEACCESS type, provide reverseaccessProperties (target and zoneId).
        self.body = body

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.body is not None:
            result['body'] = self.body

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('body') is not None:
            self.body = m.get('body')

        return self

