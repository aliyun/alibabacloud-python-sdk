# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetCustomerBasicDetailRequest(DaraModel):
    def __init__(
        self,
        business_relation_type: int = None,
        customer_pk: int = None,
    ):
        # The account association type. Valid values: 1: Cloud association. 2: MaaS association.
        # 
        # This parameter is required.
        self.business_relation_type = business_relation_type
        # The account ID (customer UID). It must be a positive number.
        # 
        # This parameter is required.
        self.customer_pk = customer_pk

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.business_relation_type is not None:
            result['BusinessRelationType'] = self.business_relation_type

        if self.customer_pk is not None:
            result['CustomerPk'] = self.customer_pk

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BusinessRelationType') is not None:
            self.business_relation_type = m.get('BusinessRelationType')

        if m.get('CustomerPk') is not None:
            self.customer_pk = m.get('CustomerPk')

        return self

