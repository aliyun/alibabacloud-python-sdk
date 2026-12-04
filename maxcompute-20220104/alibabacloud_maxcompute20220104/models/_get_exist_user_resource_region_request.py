# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetExistUserResourceRegionRequest(DaraModel):
    def __init__(
        self,
        billing_method: str = None,
        region_id: str = None,
    ):
        # Filters by billing method. Valid values: payasyougo for pay-as-you-go, and subscription for subscription.
        self.billing_method = billing_method
        # The region ID used to filter user resources.
        self.region_id = region_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.billing_method is not None:
            result['billingMethod'] = self.billing_method

        if self.region_id is not None:
            result['regionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('billingMethod') is not None:
            self.billing_method = m.get('billingMethod')

        if m.get('regionId') is not None:
            self.region_id = m.get('regionId')

        return self

