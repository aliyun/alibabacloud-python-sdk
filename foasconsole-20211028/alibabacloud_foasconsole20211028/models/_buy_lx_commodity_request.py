# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_foasconsole20211028 import models as main_models
from darabonba.model import DaraModel

class BuyLxCommodityRequest(DaraModel):
    def __init__(
        self,
        buy_lx_commodity_request: main_models.BuyLxCommodityRequestBuyLxCommodityRequest = None,
    ):
        # The request parameters for purchasing Lingxiao resources.
        self.buy_lx_commodity_request = buy_lx_commodity_request

    def validate(self):
        if self.buy_lx_commodity_request:
            self.buy_lx_commodity_request.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.buy_lx_commodity_request is not None:
            result['BuyLxCommodityRequest'] = self.buy_lx_commodity_request.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BuyLxCommodityRequest') is not None:
            temp_model = main_models.BuyLxCommodityRequestBuyLxCommodityRequest()
            self.buy_lx_commodity_request = temp_model.from_map(m.get('BuyLxCommodityRequest'))

        return self

class BuyLxCommodityRequestBuyLxCommodityRequest(DaraModel):
    def __init__(
        self,
        commodity_name: str = None,
        commodity_num: int = None,
        commodity_spec: str = None,
        commodity_type: str = None,
        duration: int = None,
        pricing_cycle: str = None,
    ):
        # The commodity name.
        self.commodity_name = commodity_name
        # The purchase quantity.
        # 
        # This parameter is required.
        self.commodity_num = commodity_num
        # The commodity specifications.
        self.commodity_spec = commodity_spec
        # The commodity type.
        self.commodity_type = commodity_type
        # The number of cycles.
        self.duration = duration
        # The billing cycle.
        self.pricing_cycle = pricing_cycle

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.commodity_name is not None:
            result['CommodityName'] = self.commodity_name

        if self.commodity_num is not None:
            result['CommodityNum'] = self.commodity_num

        if self.commodity_spec is not None:
            result['CommoditySpec'] = self.commodity_spec

        if self.commodity_type is not None:
            result['CommodityType'] = self.commodity_type

        if self.duration is not None:
            result['Duration'] = self.duration

        if self.pricing_cycle is not None:
            result['PricingCycle'] = self.pricing_cycle

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CommodityName') is not None:
            self.commodity_name = m.get('CommodityName')

        if m.get('CommodityNum') is not None:
            self.commodity_num = m.get('CommodityNum')

        if m.get('CommoditySpec') is not None:
            self.commodity_spec = m.get('CommoditySpec')

        if m.get('CommodityType') is not None:
            self.commodity_type = m.get('CommodityType')

        if m.get('Duration') is not None:
            self.duration = m.get('Duration')

        if m.get('PricingCycle') is not None:
            self.pricing_cycle = m.get('PricingCycle')

        return self

