# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_websitebuild20250429 import models as main_models
from darabonba.model import DaraModel

class BatchUpsertAppDatabaseRecordsResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.BatchUpsertAppDatabaseRecordsResponseBodyData = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The error code returned when the request fails.
        self.code = code
        # The results of batch creating or updating site content records.
        self.data = data
        # The error message returned when the request fails.
        self.message = message
        # The unique identifier of the request, which can be used for troubleshooting.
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
            temp_model = main_models.BatchUpsertAppDatabaseRecordsResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class BatchUpsertAppDatabaseRecordsResponseBodyData(DaraModel):
    def __init__(
        self,
        failed_count: int = None,
        results: List[Dict[str, Any]] = None,
        skipped_count: int = None,
        success_count: int = None,
        total_count: int = None,
    ):
        # The number of records that failed to be processed.
        self.failed_count = failed_count
        # The processing results of individual records. Locate the input record by the original sequence number and determine whether it was successful based on the status.
        self.results = results
        # The number of records skipped according to the processing strategy.
        self.skipped_count = skipped_count
        # The number of records that were successfully created or updated.
        self.success_count = success_count
        # The total number of records submitted in this batch.
        self.total_count = total_count

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.failed_count is not None:
            result['FailedCount'] = self.failed_count

        if self.results is not None:
            result['Results'] = self.results

        if self.skipped_count is not None:
            result['SkippedCount'] = self.skipped_count

        if self.success_count is not None:
            result['SuccessCount'] = self.success_count

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FailedCount') is not None:
            self.failed_count = m.get('FailedCount')

        if m.get('Results') is not None:
            self.results = m.get('Results')

        if m.get('SkippedCount') is not None:
            self.skipped_count = m.get('SkippedCount')

        if m.get('SuccessCount') is not None:
            self.success_count = m.get('SuccessCount')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

