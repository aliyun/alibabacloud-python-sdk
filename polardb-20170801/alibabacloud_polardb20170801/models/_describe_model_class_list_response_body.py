# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict

from alibabacloud_polardb20170801 import models as main_models
from darabonba.model import DaraModel

class DescribeModelClassListResponseBody(DaraModel):
    def __init__(
        self,
        items: List[main_models.DescribeModelClassListResponseBodyItems] = None,
        region_id: str = None,
        request_id: str = None,
    ):
        # The list of available model specifications.
        self.items = items
        # The ID of the queried region.
        self.region_id = region_id
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.items:
            for v1 in self.items:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['Items'].append(k1.to_map() if k1 else None)

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.items = []
        if m.get('Items') is not None:
            for k1 in m.get('Items'):
                temp_model = main_models.DescribeModelClassListResponseBodyItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class DescribeModelClassListResponseBodyItems(DaraModel):
    def __init__(
        self,
        class_code: str = None,
        cpu: int = None,
        default_capacity: int = None,
        default_engine: str = None,
        engine_configs: Dict[str, main_models.ItemsEngineConfigsValue] = None,
        hourly_converted_price: str = None,
        memory_class: int = None,
        monthly_discount_price: str = None,
        monthly_original_price: str = None,
        supported_engines: List[str] = None,
    ):
        # The code of the model deployment specification.
        self.class_code = class_code
        # The number of CPU cores for the specification.
        self.cpu = cpu
        # The default model capacity of the specification.
        self.default_capacity = default_capacity
        # The default inference engine used for the specification.
        self.default_engine = default_engine
        # The startup configurations indexed by inference engine name.
        self.engine_configs = engine_configs
        # The hourly price converted by dividing the discounted monthly subscription price by 720, in CNY. This parameter is an empty string if the price inquiry is unavailable.
        self.hourly_converted_price = hourly_converted_price
        # The memory size of the specification, in GB.
        self.memory_class = memory_class
        # The discounted monthly subscription price of the specification for the customer, in CNY. This parameter is an empty string if the price inquiry is unavailable.
        self.monthly_discount_price = monthly_discount_price
        # The original monthly subscription price of the specification, in CNY. This parameter is an empty string if the price inquiry is unavailable.
        self.monthly_original_price = monthly_original_price
        # The list of inference engines supported by the specification.
        self.supported_engines = supported_engines

    def validate(self):
        if self.engine_configs:
            for v1 in self.engine_configs.values():
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.class_code is not None:
            result['ClassCode'] = self.class_code

        if self.cpu is not None:
            result['Cpu'] = self.cpu

        if self.default_capacity is not None:
            result['DefaultCapacity'] = self.default_capacity

        if self.default_engine is not None:
            result['DefaultEngine'] = self.default_engine

        result['EngineConfigs'] = {}
        if self.engine_configs is not None:
            for k1, v1 in self.engine_configs.items():
                result['EngineConfigs'][k1] = v1.to_map() if v1 else None

        if self.hourly_converted_price is not None:
            result['HourlyConvertedPrice'] = self.hourly_converted_price

        if self.memory_class is not None:
            result['MemoryClass'] = self.memory_class

        if self.monthly_discount_price is not None:
            result['MonthlyDiscountPrice'] = self.monthly_discount_price

        if self.monthly_original_price is not None:
            result['MonthlyOriginalPrice'] = self.monthly_original_price

        if self.supported_engines is not None:
            result['SupportedEngines'] = self.supported_engines

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClassCode') is not None:
            self.class_code = m.get('ClassCode')

        if m.get('Cpu') is not None:
            self.cpu = m.get('Cpu')

        if m.get('DefaultCapacity') is not None:
            self.default_capacity = m.get('DefaultCapacity')

        if m.get('DefaultEngine') is not None:
            self.default_engine = m.get('DefaultEngine')

        self.engine_configs = {}
        if m.get('EngineConfigs') is not None:
            for k1, v1 in m.get('EngineConfigs').items():
                temp_model = main_models.ItemsEngineConfigsValue()
                self.engine_configs[k1] = temp_model.from_map(v1)

        if m.get('HourlyConvertedPrice') is not None:
            self.hourly_converted_price = m.get('HourlyConvertedPrice')

        if m.get('MemoryClass') is not None:
            self.memory_class = m.get('MemoryClass')

        if m.get('MonthlyDiscountPrice') is not None:
            self.monthly_discount_price = m.get('MonthlyDiscountPrice')

        if m.get('MonthlyOriginalPrice') is not None:
            self.monthly_original_price = m.get('MonthlyOriginalPrice')

        if m.get('SupportedEngines') is not None:
            self.supported_engines = m.get('SupportedEngines')

        return self

