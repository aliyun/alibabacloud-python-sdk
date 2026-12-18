# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class OpenServiceResponseBody(DaraModel):
    def __init__(
        self,
        access_key: str = None,
        order_id: str = None,
        secret_key: str = None,
        sp_instance_id: str = None,
        status: str = None,
    ):
        # 业务 Access Key ID。调用本版本 OpenAPI 无需使用。仅在满足自助开通凭据交付条件时返回。
        self.access_key = access_key
        # 关联本次开通申请的订单 ID，存在时返回。
        self.order_id = order_id
        # 业务接入密钥。请安全保存，切勿发给他人或写入日志。仅在满足自助开通凭据交付条件时返回。
        self.secret_key = secret_key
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
        if self.access_key is not None:
            result['accessKey'] = self.access_key

        if self.order_id is not None:
            result['orderId'] = self.order_id

        if self.secret_key is not None:
            result['secretKey'] = self.secret_key

        if self.sp_instance_id is not None:
            result['spInstanceId'] = self.sp_instance_id

        if self.status is not None:
            result['status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('accessKey') is not None:
            self.access_key = m.get('accessKey')

        if m.get('orderId') is not None:
            self.order_id = m.get('orderId')

        if m.get('secretKey') is not None:
            self.secret_key = m.get('secretKey')

        if m.get('spInstanceId') is not None:
            self.sp_instance_id = m.get('spInstanceId')

        if m.get('status') is not None:
            self.status = m.get('status')

        return self

