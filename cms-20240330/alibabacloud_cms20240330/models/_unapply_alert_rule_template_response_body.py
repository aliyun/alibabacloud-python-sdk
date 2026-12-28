# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class UnapplyAlertRuleTemplateResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.UnapplyAlertRuleTemplateResponseBodyData = None,
        request_id: str = None,
    ):
        # The processing result of the cancellation, including the alert rule count and processing details. Synchronous calls return the current processing result, while asynchronous calls return the initial result first.
        self.data = data
        # Id of the request
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = main_models.UnapplyAlertRuleTemplateResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class UnapplyAlertRuleTemplateResponseBodyData(DaraModel):
    def __init__(
        self,
        convert_failed: str = None,
        data: List[main_models.AlertRuleTemplate] = None,
        failed: str = None,
        messages: List[str] = None,
        skipped: str = None,
        success: str = None,
        total: str = None,
        updated: str = None,
    ):
        # The number of rules that failed to be converted. This field is 0 in the cancellation process.
        self.convert_failed = convert_failed
        # The list of alert rule templates in the result. An empty list is returned for the cancellation.
        self.data = data
        # The failure count. If a deletion fails or an entire batch is rejected, the count is calculated based on the number of involved rules. If an exception is thrown when querying the rules to be deleted, the count is 1.
        self.failed = failed
        # The list of processing details for the cancellation, which records information such as query exceptions, entire batch rejections, or deletion failures.
        self.messages = messages
        # The number of skipped rules counted in the result. This field is 0 in the cancellation process.
        self.skipped = skipped
        # The number of submitted alert rules in the batches that are successfully returned by the downstream batch deletion.
        self.success = success
        # The number of alert rules included in the current cancellation after querying and filtering.
        self.total = total
        # The number of updated rules. This field is 0 in the cancellation process.
        self.updated = updated

    def validate(self):
        if self.data:
            for v1 in self.data:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.convert_failed is not None:
            result['convertFailed'] = self.convert_failed

        result['data'] = []
        if self.data is not None:
            for k1 in self.data:
                result['data'].append(k1.to_map() if k1 else None)

        if self.failed is not None:
            result['failed'] = self.failed

        if self.messages is not None:
            result['messages'] = self.messages

        if self.skipped is not None:
            result['skipped'] = self.skipped

        if self.success is not None:
            result['success'] = self.success

        if self.total is not None:
            result['total'] = self.total

        if self.updated is not None:
            result['updated'] = self.updated

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('convertFailed') is not None:
            self.convert_failed = m.get('convertFailed')

        self.data = []
        if m.get('data') is not None:
            for k1 in m.get('data'):
                temp_model = main_models.AlertRuleTemplate()
                self.data.append(temp_model.from_map(k1))

        if m.get('failed') is not None:
            self.failed = m.get('failed')

        if m.get('messages') is not None:
            self.messages = m.get('messages')

        if m.get('skipped') is not None:
            self.skipped = m.get('skipped')

        if m.get('success') is not None:
            self.success = m.get('success')

        if m.get('total') is not None:
            self.total = m.get('total')

        if m.get('updated') is not None:
            self.updated = m.get('updated')

        return self

