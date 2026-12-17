# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_websitebuild20250429 import models as main_models
from darabonba.model import DaraModel

class BatchUpdateAppDatabaseRecordsResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.BatchUpdateAppDatabaseRecordsResponseBodyData = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The error code returned when the request fails.
        self.code = code
        # The results of the batch update of site content records.
        self.data = data
        # The error message returned when the request fails.
        self.message = message
        # The unique identifier of the request. You can use this ID to troubleshoot issues.
        self.request_id = request_id
        # Indicates whether the request was successful. For batch operations, also check the processing result of each record.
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
            temp_model = main_models.BatchUpdateAppDatabaseRecordsResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class BatchUpdateAppDatabaseRecordsResponseBodyData(DaraModel):
    def __init__(
        self,
        affected_count: int = None,
        failed_items: List[Dict[str, Any]] = None,
        updated_ids: List[str] = None,
    ):
        # The number of records that were successfully updated.
        self.affected_count = affected_count
        # The list of records that failed to update, including the original sequence number, record identifier, and failure cause.
        self.failed_items = failed_items
        # The UUIDs of the records that were successfully updated.
        self.updated_ids = updated_ids

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.affected_count is not None:
            result['AffectedCount'] = self.affected_count

        if self.failed_items is not None:
            result['FailedItems'] = self.failed_items

        if self.updated_ids is not None:
            result['UpdatedIds'] = self.updated_ids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AffectedCount') is not None:
            self.affected_count = m.get('AffectedCount')

        if m.get('FailedItems') is not None:
            self.failed_items = m.get('FailedItems')

        if m.get('UpdatedIds') is not None:
            self.updated_ids = m.get('UpdatedIds')

        return self

