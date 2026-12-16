# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GenerateAppInstanceShareUrlForPartnerRequest(DaraModel):
    def __init__(
        self,
        biz_id: str = None,
        publish_order_id: int = None,
    ):
        # Required. The business ID of the customer website instance, which starts with WS. Pass this parameter as an RPC query parameter. Use the same website ID for subsequent queries as the one used in the initial request.
        # 
        # This parameter is required.
        self.biz_id = biz_id
        # Optional. Omit this parameter for the initial build. For subsequent queries, pass the Module.PublishOrderId returned in the initial response. This is the PC preview publish order ID for the same website and is a 64-bit integer.
        self.publish_order_id = publish_order_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_id is not None:
            result['BizId'] = self.biz_id

        if self.publish_order_id is not None:
            result['PublishOrderId'] = self.publish_order_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizId') is not None:
            self.biz_id = m.get('BizId')

        if m.get('PublishOrderId') is not None:
            self.publish_order_id = m.get('PublishOrderId')

        return self

