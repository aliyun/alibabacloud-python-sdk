# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class QueryPayAsYouGoQuotaRuleShrinkRequest(DaraModel):
    def __init__(
        self,
        acc_sub_obj_type: str = None,
        acc_sub_obj_values_shrink: str = None,
        bill_time: str = None,
    ):
        # The budget object type. Valid values:
        # 
        # - uid
        # 
        # - workSpaceId
        # 
        # - apiKeyId
        # 
        # This parameter is required.
        self.acc_sub_obj_type = acc_sub_obj_type
        # The list of budget objects.
        # 
        # - When accSubObjType is set to uid, specify the UID of the Alibaba Cloud account that initiates the request.
        # 
        # - When accSubObjType is set to workSpaceId, specify the workspace ID.
        # 
        # - When accSubObjType is set to apiKeyId, specify the API key ID.
        self.acc_sub_obj_values_shrink = acc_sub_obj_values_shrink
        # The billing cycle. Format: yyyy-MM-dd HH:mm:ss.
        # 
        # > 
        # > - If this parameter is left empty, the current time is used by default to locate the billing cycle for rules and cumulative amounts.
        self.bill_time = bill_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.acc_sub_obj_type is not None:
            result['accSubObjType'] = self.acc_sub_obj_type

        if self.acc_sub_obj_values_shrink is not None:
            result['accSubObjValues'] = self.acc_sub_obj_values_shrink

        if self.bill_time is not None:
            result['billTime'] = self.bill_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('accSubObjType') is not None:
            self.acc_sub_obj_type = m.get('accSubObjType')

        if m.get('accSubObjValues') is not None:
            self.acc_sub_obj_values_shrink = m.get('accSubObjValues')

        if m.get('billTime') is not None:
            self.bill_time = m.get('billTime')

        return self

