# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class ApplyAlertRuleTemplateResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ApplyAlertRuleTemplateResponseBodyData = None,
        request_id: str = None,
    ):
        # The application result of the alert rule template. When executed synchronously, this includes the rule processing statistics, processing details, and information about the successfully applied templates.
        self.data = data
        # The unique identifier of the request.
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
            temp_model = main_models.ApplyAlertRuleTemplateResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class ApplyAlertRuleTemplateResponseBodyData(DaraModel):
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
        # The number of failures recorded during the template conversion phase.
        self.convert_failed = convert_failed
        # The list of template information corresponding to the alert rules that are successfully created or updated. This list is empty when no rules are successfully created or updated.
        self.data = data
        # The number of alert rules that fail to be applied.
        self.failed = failed
        # The list of processing details, such as the reasons for filter misses or alert rule delivery failures. This list is empty when there are no details.
        self.messages = messages
        # The number of alert rules that are skipped during the current processing.
        self.skipped = skipped
        # The number of alert rules that are successfully created.
        self.success = success
        # The total number of alert rules that enter the application process after conversion.
        self.total = total
        # The number of existing alert rules that are successfully updated.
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

