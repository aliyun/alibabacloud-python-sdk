# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateQuotaRequest(DaraModel):
    def __init__(
        self,
        charge_type: str = None,
        commodity_code: str = None,
        commodity_data: str = None,
        part_nick_name: str = None,
    ):
        # The billing method. Valid values: payasyougo (pay-as-you-go) and subscription (subscription).
        # 
        # This parameter is required.
        self.charge_type = charge_type
        # The commodity code. For example, on the Alibaba Cloud China site, the commodity code is odps for pay-as-you-go and odpsplus for subscription. On the Alibaba Cloud International site, the commodity code is odps_intl for pay-as-you-go and odpsplus_intl for subscription.
        # 
        # This parameter is required.
        self.commodity_code = commodity_code
        # The commodity specifications of the quota.
        # 
        # >Notice: 
        # 
        # - Required only when the billing method is subscription.
        # The minimum value for cu is 50.
        # ord_time supports month and year.
        # 
        # - commodityData cannot be modified after the quota is created. To modify the specifications, use the MaxCompute console.
        self.commodity_data = commodity_data
        # >Notice: Required only when the billing method is subscription.</notice>
        self.part_nick_name = part_nick_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.charge_type is not None:
            result['chargeType'] = self.charge_type

        if self.commodity_code is not None:
            result['commodityCode'] = self.commodity_code

        if self.commodity_data is not None:
            result['commodityData'] = self.commodity_data

        if self.part_nick_name is not None:
            result['partNickName'] = self.part_nick_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('chargeType') is not None:
            self.charge_type = m.get('chargeType')

        if m.get('commodityCode') is not None:
            self.commodity_code = m.get('commodityCode')

        if m.get('commodityData') is not None:
            self.commodity_data = m.get('commodityData')

        if m.get('partNickName') is not None:
            self.part_nick_name = m.get('partNickName')

        return self

