# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_foasconsole20211028 import models as main_models
from darabonba.model import DaraModel

class CreateFlussInstanceResponseBody(DaraModel):
    def __init__(
        self,
        order_info: main_models.CreateFlussInstanceResponseBodyOrderInfo = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The order information returned after the instance is created, including the order ID and the instance ID.
        self.order_info = order_info
        # The request ID.
        self.request_id = request_id
        # Indicates whether the request is successful.
        self.success = success

    def validate(self):
        if self.order_info:
            self.order_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.order_info is not None:
            result['OrderInfo'] = self.order_info.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('OrderInfo') is not None:
            temp_model = main_models.CreateFlussInstanceResponseBodyOrderInfo()
            self.order_info = temp_model.from_map(m.get('OrderInfo'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class CreateFlussInstanceResponseBodyOrderInfo(DaraModel):
    def __init__(
        self,
        instance_id: str = None,
        order_id: int = None,
    ):
        # The instance ID.
        self.instance_id = instance_id
        # The order ID.
        self.order_id = order_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.order_id is not None:
            result['OrderId'] = self.order_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('OrderId') is not None:
            self.order_id = m.get('OrderId')

        return self

