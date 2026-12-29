# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_osssddp20240222 import models as main_models
from darabonba.model import DaraModel

class SddpBatchCreateTasksResponseBody(DaraModel):
    def __init__(
        self,
        failed_count: int = None,
        items: List[main_models.SddpBatchCreateTasksResponseBodyItems] = None,
        request_id: str = None,
        success_count: int = None,
    ):
        # The number of buckets for which task creation failed.
        self.failed_count = failed_count
        # The processing results of each bucket, returned in the same order as the input in BucketList.
        self.items = items
        # The unique identifier of the request, which can be used to query the call history.
        self.request_id = request_id
        # The number of buckets that were successfully processed, including buckets for which an existing task ID is returned.
        self.success_count = success_count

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
        if self.failed_count is not None:
            result['FailedCount'] = self.failed_count

        result['Items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['Items'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success_count is not None:
            result['SuccessCount'] = self.success_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FailedCount') is not None:
            self.failed_count = m.get('FailedCount')

        self.items = []
        if m.get('Items') is not None:
            for k1 in m.get('Items'):
                temp_model = main_models.SddpBatchCreateTasksResponseBodyItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('SuccessCount') is not None:
            self.success_count = m.get('SuccessCount')

        return self



class SddpBatchCreateTasksResponseBodyItems(DaraModel):
    def __init__(
        self,
        bucket_name: str = None,
        code: str = None,
        message: str = None,
        success: bool = None,
        task_id: int = None,
    ):
        # The name of the OSS bucket.
        self.bucket_name = bucket_name
        # The error code returned when the bucket fails to be processed.
        self.code = code
        # The error message returned when the bucket fails to be processed.
        self.message = message
        # Indicates whether the bucket was successfully processed. A value of true indicates that a task ID is returned. A value of false indicates that the processing failed.
        self.success = success
        # The task ID returned when the processing is successful. You can use it to query or manage the task for the bucket.
        self.task_id = task_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bucket_name is not None:
            result['BucketName'] = self.bucket_name

        if self.code is not None:
            result['Code'] = self.code

        if self.message is not None:
            result['Message'] = self.message

        if self.success is not None:
            result['Success'] = self.success

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BucketName') is not None:
            self.bucket_name = m.get('BucketName')

        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        return self

