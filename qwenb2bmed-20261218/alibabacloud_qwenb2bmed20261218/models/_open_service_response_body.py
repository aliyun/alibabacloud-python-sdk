# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class OpenServiceResponseBody(DaraModel):
    def __init__(
        self,
        order_id: str = None,
        sp_instance_id: str = None,
        status: str = None,
    ):
        # 关联本次开通申请的订单 ID，存在时返回。
        self.order_id = order_id
        # 服务实例 ID
        self.sp_instance_id = sp_instance_id
        # 调用成功时返回。OPENING 表示已受理，ALREADY_OPENED 表示已开通。请参见正文的状态说明。
        # 
        # This parameter is required.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.order_id is not None:
            result['orderId'] = self.order_id

        if self.sp_instance_id is not None:
            result['spInstanceId'] = self.sp_instance_id

        if self.status is not None:
            result['status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('orderId') is not None:
            self.order_id = m.get('orderId')

        if m.get('spInstanceId') is not None:
            self.sp_instance_id = m.get('spInstanceId')

        if m.get('status') is not None:
            self.status = m.get('status')

        return self

