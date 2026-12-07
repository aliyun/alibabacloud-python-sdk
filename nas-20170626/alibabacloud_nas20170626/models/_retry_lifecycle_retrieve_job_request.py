# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class RetryLifecycleRetrieveJobRequest(DaraModel):
    def __init__(
        self,
        file_system_id: str = None,
        job_id: str = None,
    ):
        # The ID of the file system.
        self.file_system_id = file_system_id
        # The ID of the data retrieval task.
        # 
        # **Scenarios**
        # 
        # You can call this operation to retry a data retrieval task when the task enters the `failed` state. Common causes for a task to enter the `failed` state include:
        # - Backend errors occur during data retrieval from the Infrequent Access (IA) or Archive storage class.
        # - The data retrieval request times out.
        # - Temporary faults in the storage layer or network exceptions.
        # 
        # **Before you begin**
        # 
        # Before calling this operation, call [ListLifecycleRetrieveJobs](https://www.alibabacloud.com/help/en/nas/developer-reference/api-nas-2017-06-26-listlifecycleretrievejobs) to query the task list, confirm that the target task is in the `failed` state, and obtain the JobId of the task to retry.
        # 
        # This parameter is required.
        self.job_id = job_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.file_system_id is not None:
            result['FileSystemId'] = self.file_system_id

        if self.job_id is not None:
            result['JobId'] = self.job_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FileSystemId') is not None:
            self.file_system_id = m.get('FileSystemId')

        if m.get('JobId') is not None:
            self.job_id = m.get('JobId')

        return self

