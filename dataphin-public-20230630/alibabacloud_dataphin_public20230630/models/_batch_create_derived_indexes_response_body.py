# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class BatchCreateDerivedIndexesResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.BatchCreateDerivedIndexesResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The result code of the request. If the request fails, check Message to troubleshoot parameter, permission, or business validation errors.
        self.code = code
        # The mapping between the created derived metrics and their corresponding aggregate tables.
        self.data = data
        # The HTTP status code of the request. The business success depends on Success and the specific operation result.
        self.http_status_code = http_status_code
        # The result message of the request. If the request fails, use Code and RequestId to locate the issue.
        self.message = message
        # The trace ID of the request. Provide this value when troubleshooting API errors. It cannot be used as a model ID or an asynchronous query credential.
        self.request_id = request_id
        # Indicates whether the request is successful. If the value is false, check Code and Message. If the value is true, read Data.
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
            temp_model = main_models.BatchCreateDerivedIndexesResponseBodyData()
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

class BatchCreateDerivedIndexesResponseBodyData(DaraModel):
    def __init__(
        self,
        items: List[main_models.BatchCreateDerivedIndexesResponseBodyDataItems] = None,
    ):
        # The items. The order corresponds one-to-one with Command.Items, matching by the same index starting from the first element.
        self.items = items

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

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.items = []
        if m.get('Items') is not None:
            for k1 in m.get('Items'):
                temp_model = main_models.BatchCreateDerivedIndexesResponseBodyDataItems()
                self.items.append(temp_model.from_map(k1))

        return self

class BatchCreateDerivedIndexesResponseBodyDataItems(DaraModel):
    def __init__(
        self,
        derived_index_id: int = None,
        domain_summary_id: int = None,
    ):
        # The ID of the newly created derived metric for this item. It can be used individually for UpdateDerivedIndex, or aggregated into DerivedIndexIdList to call SubmitDerivedIndex.
        self.derived_index_id = derived_index_id
        # The ID of the aggregate table to which this item belongs. Multiple items may share the same aggregate table. Pass this value to the ModelId parameter of GetSummaryTable. Do not put it into DerivedIndexIdList.
        self.domain_summary_id = domain_summary_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.derived_index_id is not None:
            result['DerivedIndexId'] = self.derived_index_id

        if self.domain_summary_id is not None:
            result['DomainSummaryId'] = self.domain_summary_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DerivedIndexId') is not None:
            self.derived_index_id = m.get('DerivedIndexId')

        if m.get('DomainSummaryId') is not None:
            self.domain_summary_id = m.get('DomainSummaryId')

        return self

