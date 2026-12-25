# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sgw20180511 import models as main_models
from darabonba.model import DaraModel

class DescribeGatewayModificationClassesResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
        target_gateway_classes: main_models.DescribeGatewayModificationClassesResponseBodyTargetGatewayClasses = None,
    ):
        # The status code. A status code of 200 indicates that the request is successful.
        self.code = code
        # The description of the request result.
        self.message = message
        # The request ID.
        self.request_id = request_id
        # Indicates whether the request is successful.
        self.success = success
        self.target_gateway_classes = target_gateway_classes

    def validate(self):
        if self.target_gateway_classes:
            self.target_gateway_classes.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        if self.target_gateway_classes is not None:
            result['TargetGatewayClasses'] = self.target_gateway_classes.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('TargetGatewayClasses') is not None:
            temp_model = main_models.DescribeGatewayModificationClassesResponseBodyTargetGatewayClasses()
            self.target_gateway_classes = temp_model.from_map(m.get('TargetGatewayClasses'))

        return self

class DescribeGatewayModificationClassesResponseBodyTargetGatewayClasses(DaraModel):
    def __init__(
        self,
        target_gateway_class: List[main_models.DescribeGatewayModificationClassesResponseBodyTargetGatewayClassesTargetGatewayClass] = None,
    ):
        self.target_gateway_class = target_gateway_class

    def validate(self):
        if self.target_gateway_class:
            for v1 in self.target_gateway_class:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['TargetGatewayClass'] = []
        if self.target_gateway_class is not None:
            for k1 in self.target_gateway_class:
                result['TargetGatewayClass'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.target_gateway_class = []
        if m.get('TargetGatewayClass') is not None:
            for k1 in m.get('TargetGatewayClass'):
                temp_model = main_models.DescribeGatewayModificationClassesResponseBodyTargetGatewayClassesTargetGatewayClass()
                self.target_gateway_class.append(temp_model.from_map(k1))

        return self

class DescribeGatewayModificationClassesResponseBodyTargetGatewayClassesTargetGatewayClass(DaraModel):
    def __init__(
        self,
        gateway_class: str = None,
        is_available: bool = None,
    ):
        self.gateway_class = gateway_class
        self.is_available = is_available

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.gateway_class is not None:
            result['GatewayClass'] = self.gateway_class

        if self.is_available is not None:
            result['IsAvailable'] = self.is_available

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GatewayClass') is not None:
            self.gateway_class = m.get('GatewayClass')

        if m.get('IsAvailable') is not None:
            self.is_available = m.get('IsAvailable')

        return self

