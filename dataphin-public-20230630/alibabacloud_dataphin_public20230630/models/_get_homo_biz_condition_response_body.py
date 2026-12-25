# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class GetHomoBizConditionResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.GetHomoBizConditionResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The error code. A value of OK indicates that the request is normal.
        self.code = code
        # The query result of homogenous business conditions, which includes business condition groups divided by source logical table.
        self.data = data
        # The HTTP status code returned by the backend.
        self.http_status_code = http_status_code
        # The error message.
        self.message = message
        # The request ID.
        self.request_id = request_id
        # Indicates whether the request is successful.
        self.success = success

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.http_status_code is not None:
            result['HttpStatusCode'] = self.http_status_code

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Data') is not None:
            temp_model = main_models.GetHomoBizConditionResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('HttpStatusCode') is not None:
            self.http_status_code = m.get('HttpStatusCode')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class GetHomoBizConditionResponseBodyData(DaraModel):
    def __init__(
        self,
        derived_biz_condition_groups: List[main_models.GetHomoBizConditionResponseBodyDataDerivedBizConditionGroups] = None,
    ):
        # The homogenous business condition groups divided by source logical table.
        self.derived_biz_condition_groups = derived_biz_condition_groups

    def validate(self):
        if self.derived_biz_condition_groups:
            for v1 in self.derived_biz_condition_groups:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['DerivedBizConditionGroups'] = []
        if self.derived_biz_condition_groups is not None:
            for k1 in self.derived_biz_condition_groups:
                result['DerivedBizConditionGroups'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.derived_biz_condition_groups = []
        if m.get('DerivedBizConditionGroups') is not None:
            for k1 in m.get('DerivedBizConditionGroups'):
                temp_model = main_models.GetHomoBizConditionResponseBodyDataDerivedBizConditionGroups()
                self.derived_biz_condition_groups.append(temp_model.from_map(k1))

        return self

class GetHomoBizConditionResponseBodyDataDerivedBizConditionGroups(DaraModel):
    def __init__(
        self,
        group_key: str = None,
        ids: List[int] = None,
    ):
        # The name of the source table.
        self.group_key = group_key
        # The list of homogenous business condition IDs corresponding to the current source logical table.
        self.ids = ids

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.group_key is not None:
            result['GroupKey'] = self.group_key

        if self.ids is not None:
            result['Ids'] = self.ids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GroupKey') is not None:
            self.group_key = m.get('GroupKey')

        if m.get('Ids') is not None:
            self.ids = m.get('Ids')

        return self

