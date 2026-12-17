# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_cms20190101 import models as main_models
from darabonba.model import DaraModel

class DescribeMetricUnitListResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
        request_id: str = None,
        result: List[main_models.DescribeMetricUnitListResponseBodyResult] = None,
        success: bool = None,
    ):
        # The status code. A value of 200 indicates success.
        self.code = code
        # The response message.
        self.message = message
        # The request ID.
        self.request_id = request_id
        # The returned result.
        self.result = result
        # Indicates whether the operation is successful. Valid values:
        # - true: Successful.
        # - false: Failed.
        self.success = success

    def validate(self):
        if self.result:
            for v1 in self.result:
                 if v1:
                    v1.validate()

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

        result['Result'] = []
        if self.result is not None:
            for k1 in self.result:
                result['Result'].append(k1.to_map() if k1 else None)

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        self.result = []
        if m.get('Result') is not None:
            for k1 in m.get('Result'):
                temp_model = main_models.DescribeMetricUnitListResponseBodyResult()
                self.result.append(temp_model.from_map(k1))

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class DescribeMetricUnitListResponseBodyResult(DaraModel):
    def __init__(
        self,
        conversions: Dict[str, Any] = None,
        description: main_models.DescribeMetricUnitListResponseBodyResultDescription = None,
        name: str = None,
    ):
        # The conversion relationships supported by the current metric unit. The key is the name of the target unit, and the value is the numerical conversion factor. Divide the value in the current unit by this factor to obtain the value in the target unit.
        self.conversions = conversions
        # The description.
        self.description = description
        # The name.
        self.name = name

    def validate(self):
        if self.description:
            self.description.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.conversions is not None:
            result['Conversions'] = self.conversions

        if self.description is not None:
            result['Description'] = self.description.to_map()

        if self.name is not None:
            result['Name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Conversions') is not None:
            self.conversions = m.get('Conversions')

        if m.get('Description') is not None:
            temp_model = main_models.DescribeMetricUnitListResponseBodyResultDescription()
            self.description = temp_model.from_map(m.get('Description'))

        if m.get('Name') is not None:
            self.name = m.get('Name')

        return self

class DescribeMetricUnitListResponseBodyResultDescription(DaraModel):
    def __init__(
        self,
        cn: str = None,
        display_name_cn: str = None,
        en: str = None,
    ):
        # The Chinese description.
        self.cn = cn
        # The Chinese display name.
        self.display_name_cn = display_name_cn
        # The English description.
        self.en = en

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cn is not None:
            result['Cn'] = self.cn

        if self.display_name_cn is not None:
            result['DisplayNameCn'] = self.display_name_cn

        if self.en is not None:
            result['En'] = self.en

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Cn') is not None:
            self.cn = m.get('Cn')

        if m.get('DisplayNameCn') is not None:
            self.display_name_cn = m.get('DisplayNameCn')

        if m.get('En') is not None:
            self.en = m.get('En')

        return self

