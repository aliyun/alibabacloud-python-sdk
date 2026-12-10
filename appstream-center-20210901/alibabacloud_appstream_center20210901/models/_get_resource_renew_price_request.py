# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetResourceRenewPriceRequest(DaraModel):
    def __init__(
        self,
        app_instance_group_id: str = None,
        period: int = None,
        period_unit: str = None,
        product_type: str = None,
    ):
        # The ID of the delivery group. You can call the [ListAppInstanceGroup](https://help.aliyun.com/document_detail/428506.html) operation to retrieve the ID.
        # 
        # This parameter is required.
        self.app_instance_group_id = app_instance_group_id
        # The numeric value of the subscription duration. This parameter is used together with PeriodUnit to specify the complete subscription duration.
        # 
        # This parameter is required.
        self.period = period
        # The unit of the subscription duration. Request parameter is used together with Period to specify the complete subscription duration. Valid combinations of Period and PeriodUnit are as follows:
        # 
        # - 1 Week (1 week)
        # - 1 Month (1 month)
        # - 2 Months (2 months)
        # - 3 Months (3 months)
        # - 6 Months (6 months)
        # - 1 Year (1 year)
        # - 2 Years (2 years)
        # - 3 Years (3 years)
        # 
        # > Request parameter is case-sensitive. For example, Week is valid, but week is invalid. If the combination of Period and PeriodUnit does not match the preceding valid combinations, such as 2 Week, the API call succeeds but an error occurs during the order placement stage.
        # 
        # This parameter is required.
        self.period_unit = period_unit
        # The product type.
        # 
        # This parameter is required.
        self.product_type = product_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.app_instance_group_id is not None:
            result['AppInstanceGroupId'] = self.app_instance_group_id

        if self.period is not None:
            result['Period'] = self.period

        if self.period_unit is not None:
            result['PeriodUnit'] = self.period_unit

        if self.product_type is not None:
            result['ProductType'] = self.product_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AppInstanceGroupId') is not None:
            self.app_instance_group_id = m.get('AppInstanceGroupId')

        if m.get('Period') is not None:
            self.period = m.get('Period')

        if m.get('PeriodUnit') is not None:
            self.period_unit = m.get('PeriodUnit')

        if m.get('ProductType') is not None:
            self.product_type = m.get('ProductType')

        return self

