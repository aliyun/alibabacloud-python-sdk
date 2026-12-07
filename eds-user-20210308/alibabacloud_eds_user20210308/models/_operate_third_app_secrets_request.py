# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class OperateThirdAppSecretsRequest(DaraModel):
    def __init__(
        self,
        business_channel: str = None,
        operate_type: str = None,
    ):
        # The channel.
        self.business_channel = business_channel
        # The type of operation to perform on the third-party application key.
        self.operate_type = operate_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.business_channel is not None:
            result['BusinessChannel'] = self.business_channel

        if self.operate_type is not None:
            result['OperateType'] = self.operate_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BusinessChannel') is not None:
            self.business_channel = m.get('BusinessChannel')

        if m.get('OperateType') is not None:
            self.operate_type = m.get('OperateType')

        return self

