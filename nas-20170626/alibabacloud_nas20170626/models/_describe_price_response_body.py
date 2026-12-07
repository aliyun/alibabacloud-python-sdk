# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_nas20170626 import models as main_models
from darabonba.model import DaraModel

class DescribePriceResponseBody(DaraModel):
    def __init__(
        self,
        price: main_models.DescribePriceResponseBodyPrice = None,
        request_id: str = None,
    ):
        # The pricing information, including the order price, commodity details, and discount rules.
        self.price = price
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.price:
            self.price.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.price is not None:
            result['Price'] = self.price.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Price') is not None:
            temp_model = main_models.DescribePriceResponseBodyPrice()
            self.price = temp_model.from_map(m.get('Price'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class DescribePriceResponseBodyPrice(DaraModel):
    def __init__(
        self,
        order: main_models.DescribePriceResponseBodyPriceOrder = None,
        rules: main_models.DescribePriceResponseBodyPriceRules = None,
    ):
        # The order pricing information.
        self.order = order
        self.rules = rules

    def validate(self):
        if self.order:
            self.order.validate()
        if self.rules:
            self.rules.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.order is not None:
            result['Order'] = self.order.to_map()

        if self.rules is not None:
            result['Rules'] = self.rules.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Order') is not None:
            temp_model = main_models.DescribePriceResponseBodyPriceOrder()
            self.order = temp_model.from_map(m.get('Order'))

        if m.get('Rules') is not None:
            temp_model = main_models.DescribePriceResponseBodyPriceRules()
            self.rules = temp_model.from_map(m.get('Rules'))

        return self

class DescribePriceResponseBodyPriceRules(DaraModel):
    def __init__(
        self,
        rules: List[main_models.DescribePriceResponseBodyPriceRulesRules] = None,
    ):
        self.rules = rules

    def validate(self):
        if self.rules:
            for v1 in self.rules:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Rules'] = []
        if self.rules is not None:
            for k1 in self.rules:
                result['Rules'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.rules = []
        if m.get('Rules') is not None:
            for k1 in m.get('Rules'):
                temp_model = main_models.DescribePriceResponseBodyPriceRulesRules()
                self.rules.append(temp_model.from_map(k1))

        return self

class DescribePriceResponseBodyPriceRulesRules(DaraModel):
    def __init__(
        self,
        name: str = None,
        rule_desc_id: int = None,
        title: str = None,
    ):
        self.name = name
        self.rule_desc_id = rule_desc_id
        self.title = title

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.name is not None:
            result['Name'] = self.name

        if self.rule_desc_id is not None:
            result['RuleDescId'] = self.rule_desc_id

        if self.title is not None:
            result['Title'] = self.title

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('RuleDescId') is not None:
            self.rule_desc_id = m.get('RuleDescId')

        if m.get('Title') is not None:
            self.title = m.get('Title')

        return self

class DescribePriceResponseBodyPriceOrder(DaraModel):
    def __init__(
        self,
        currency: str = None,
        order_lines: main_models.DescribePriceResponseBodyPriceOrderOrderLines = None,
    ):
        # The currency unit. Valid values:
        # - CNY: Chinese Yuan.
        # - USD: US Dollar.
        self.currency = currency
        self.order_lines = order_lines

    def validate(self):
        if self.order_lines:
            self.order_lines.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.currency is not None:
            result['Currency'] = self.currency

        if self.order_lines is not None:
            result['OrderLines'] = self.order_lines.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Currency') is not None:
            self.currency = m.get('Currency')

        if m.get('OrderLines') is not None:
            temp_model = main_models.DescribePriceResponseBodyPriceOrderOrderLines()
            self.order_lines = temp_model.from_map(m.get('OrderLines'))

        return self

class DescribePriceResponseBodyPriceOrderOrderLines(DaraModel):
    def __init__(
        self,
        order_lines: List[main_models.DescribePriceResponseBodyPriceOrderOrderLinesOrderLines] = None,
    ):
        self.order_lines = order_lines

    def validate(self):
        if self.order_lines:
            for v1 in self.order_lines:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['OrderLines'] = []
        if self.order_lines is not None:
            for k1 in self.order_lines:
                result['OrderLines'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.order_lines = []
        if m.get('OrderLines') is not None:
            for k1 in m.get('OrderLines'):
                temp_model = main_models.DescribePriceResponseBodyPriceOrderOrderLinesOrderLines()
                self.order_lines.append(temp_model.from_map(k1))

        return self

class DescribePriceResponseBodyPriceOrderOrderLinesOrderLines(DaraModel):
    def __init__(
        self,
        charge_type: str = None,
        commodity_code: str = None,
        commodity_name: str = None,
        discount_price: float = None,
        module_instance: main_models.DescribePriceResponseBodyPriceOrderOrderLinesOrderLinesModuleInstance = None,
        total_cost_price: float = None,
        total_price: float = None,
    ):
        self.charge_type = charge_type
        self.commodity_code = commodity_code
        self.commodity_name = commodity_name
        self.discount_price = discount_price
        self.module_instance = module_instance
        self.total_cost_price = total_cost_price
        self.total_price = total_price

    def validate(self):
        if self.module_instance:
            self.module_instance.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.charge_type is not None:
            result['ChargeType'] = self.charge_type

        if self.commodity_code is not None:
            result['CommodityCode'] = self.commodity_code

        if self.commodity_name is not None:
            result['CommodityName'] = self.commodity_name

        if self.discount_price is not None:
            result['DiscountPrice'] = self.discount_price

        if self.module_instance is not None:
            result['ModuleInstance'] = self.module_instance.to_map()

        if self.total_cost_price is not None:
            result['TotalCostPrice'] = self.total_cost_price

        if self.total_price is not None:
            result['TotalPrice'] = self.total_price

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ChargeType') is not None:
            self.charge_type = m.get('ChargeType')

        if m.get('CommodityCode') is not None:
            self.commodity_code = m.get('CommodityCode')

        if m.get('CommodityName') is not None:
            self.commodity_name = m.get('CommodityName')

        if m.get('DiscountPrice') is not None:
            self.discount_price = m.get('DiscountPrice')

        if m.get('ModuleInstance') is not None:
            temp_model = main_models.DescribePriceResponseBodyPriceOrderOrderLinesOrderLinesModuleInstance()
            self.module_instance = temp_model.from_map(m.get('ModuleInstance'))

        if m.get('TotalCostPrice') is not None:
            self.total_cost_price = m.get('TotalCostPrice')

        if m.get('TotalPrice') is not None:
            self.total_price = m.get('TotalPrice')

        return self

class DescribePriceResponseBodyPriceOrderOrderLinesOrderLinesModuleInstance(DaraModel):
    def __init__(
        self,
        module_instance: List[main_models.DescribePriceResponseBodyPriceOrderOrderLinesOrderLinesModuleInstanceModuleInstance] = None,
    ):
        self.module_instance = module_instance

    def validate(self):
        if self.module_instance:
            for v1 in self.module_instance:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['ModuleInstance'] = []
        if self.module_instance is not None:
            for k1 in self.module_instance:
                result['ModuleInstance'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.module_instance = []
        if m.get('ModuleInstance') is not None:
            for k1 in m.get('ModuleInstance'):
                temp_model = main_models.DescribePriceResponseBodyPriceOrderOrderLinesOrderLinesModuleInstanceModuleInstance()
                self.module_instance.append(temp_model.from_map(k1))

        return self

class DescribePriceResponseBodyPriceOrderOrderLinesOrderLinesModuleInstanceModuleInstance(DaraModel):
    def __init__(
        self,
        discount_fee: float = None,
        final_unit_fee: str = None,
        module_code: str = None,
        module_name: str = None,
        origin_unit_fee: str = None,
        pay_fee: float = None,
        price_unit: str = None,
        total_product_fee: float = None,
    ):
        self.discount_fee = discount_fee
        self.final_unit_fee = final_unit_fee
        self.module_code = module_code
        self.module_name = module_name
        self.origin_unit_fee = origin_unit_fee
        self.pay_fee = pay_fee
        self.price_unit = price_unit
        self.total_product_fee = total_product_fee

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.discount_fee is not None:
            result['DiscountFee'] = self.discount_fee

        if self.final_unit_fee is not None:
            result['FinalUnitFee'] = self.final_unit_fee

        if self.module_code is not None:
            result['ModuleCode'] = self.module_code

        if self.module_name is not None:
            result['ModuleName'] = self.module_name

        if self.origin_unit_fee is not None:
            result['OriginUnitFee'] = self.origin_unit_fee

        if self.pay_fee is not None:
            result['PayFee'] = self.pay_fee

        if self.price_unit is not None:
            result['PriceUnit'] = self.price_unit

        if self.total_product_fee is not None:
            result['TotalProductFee'] = self.total_product_fee

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DiscountFee') is not None:
            self.discount_fee = m.get('DiscountFee')

        if m.get('FinalUnitFee') is not None:
            self.final_unit_fee = m.get('FinalUnitFee')

        if m.get('ModuleCode') is not None:
            self.module_code = m.get('ModuleCode')

        if m.get('ModuleName') is not None:
            self.module_name = m.get('ModuleName')

        if m.get('OriginUnitFee') is not None:
            self.origin_unit_fee = m.get('OriginUnitFee')

        if m.get('PayFee') is not None:
            self.pay_fee = m.get('PayFee')

        if m.get('PriceUnit') is not None:
            self.price_unit = m.get('PriceUnit')

        if m.get('TotalProductFee') is not None:
            self.total_product_fee = m.get('TotalProductFee')

        return self

