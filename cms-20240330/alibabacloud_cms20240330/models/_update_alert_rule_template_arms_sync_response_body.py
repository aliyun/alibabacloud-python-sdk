# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class UpdateAlertRuleTemplateArmsSyncResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.UpdateAlertRuleTemplateArmsSyncResponseBodyData = None,
        request_id: str = None,
    ):
        # The synchronization statistics for ARMS alert rule templates.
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
            temp_model = main_models.UpdateAlertRuleTemplateArmsSyncResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class UpdateAlertRuleTemplateArmsSyncResponseBodyData(DaraModel):
    def __init__(
        self,
        convert_failed: int = None,
        failed: int = None,
        skipped: int = None,
        success: int = None,
        total: int = None,
        updated: int = None,
    ):
        # The number of ARMS alert rule templates that failed to be converted to CloudMonitor 2.0 templates.
        self.convert_failed = convert_failed
        # The number of ARMS alert rule templates for which exceptions occurred when querying, creating, or updating CloudMonitor 2.0 templates.
        self.failed = failed
        # The number of ARMS alert rule templates skipped during the synchronization.
        self.skipped = skipped
        # The number of CloudMonitor 2.0 alert rule templates created during the synchronization.
        self.success = success
        # The total number of ARMS alert rule templates under the current user queried at the beginning of the synchronization.
        self.total = total
        # The number of existing CloudMonitor 2.0 alert rule templates updated during the synchronization.
        self.updated = updated

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.convert_failed is not None:
            result['convertFailed'] = self.convert_failed

        if self.failed is not None:
            result['failed'] = self.failed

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

        if m.get('failed') is not None:
            self.failed = m.get('failed')

        if m.get('skipped') is not None:
            self.skipped = m.get('skipped')

        if m.get('success') is not None:
            self.success = m.get('success')

        if m.get('total') is not None:
            self.total = m.get('total')

        if m.get('updated') is not None:
            self.updated = m.get('updated')

        return self

