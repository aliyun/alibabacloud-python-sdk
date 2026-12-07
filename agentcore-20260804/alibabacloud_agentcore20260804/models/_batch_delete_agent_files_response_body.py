# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class BatchDeleteAgentFilesResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.BatchDeleteAgentFilesResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The service result code.
        self.code = code
        # The business result of deleting agent files or directories.
        self.data = data
        # The HTTP status code returned by the operation.
        self.http_status_code = http_status_code
        # The result description of the call.
        self.message = message
        # The unique identifier of the request, which can be used to locate the call record.
        self.request_id = request_id
        # Indicates whether the call was successful.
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
            result['code'] = self.code

        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.http_status_code is not None:
            result['httpStatusCode'] = self.http_status_code

        if self.message is not None:
            result['message'] = self.message

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.success is not None:
            result['success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('data') is not None:
            temp_model = main_models.BatchDeleteAgentFilesResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('httpStatusCode') is not None:
            self.http_status_code = m.get('httpStatusCode')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('success') is not None:
            self.success = m.get('success')

        return self

class BatchDeleteAgentFilesResponseBodyData(DaraModel):
    def __init__(
        self,
        mode: str = None,
        results: List[main_models.BatchDeleteAgentFilesResponseBodyDataResults] = None,
        state: str = None,
        task_id: str = None,
    ):
        # The processing mode. Valid values: DONE (the deletion is completed) and TASK (the deletion is processed asynchronously).
        self.mode = mode
        # The list of deletion results returned for each selected item.
        self.results = results
        # The overall status of the deletion.
        self.state = state
        # The ID of the asynchronous task. You can call the GetAgentFileTask operation in the same file space to query the progress and result.
        self.task_id = task_id

    def validate(self):
        if self.results:
            for v1 in self.results:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.mode is not None:
            result['mode'] = self.mode

        result['results'] = []
        if self.results is not None:
            for k1 in self.results:
                result['results'].append(k1.to_map() if k1 else None)

        if self.state is not None:
            result['state'] = self.state

        if self.task_id is not None:
            result['taskId'] = self.task_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('mode') is not None:
            self.mode = m.get('mode')

        self.results = []
        if m.get('results') is not None:
            for k1 in m.get('results'):
                temp_model = main_models.BatchDeleteAgentFilesResponseBodyDataResults()
                self.results.append(temp_model.from_map(k1))

        if m.get('state') is not None:
            self.state = m.get('state')

        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')

        return self

class BatchDeleteAgentFilesResponseBodyDataResults(DaraModel):
    def __init__(
        self,
        code: str = None,
        failed_paths: List[str] = None,
        path: str = None,
        status: str = None,
    ):
        # The service error code returned when the deletion of the item fails.
        self.code = code
        # The list of paths that failed to be deleted during recursive deletion.
        self.failed_paths = failed_paths
        # The path of the item in the selected file space. A directory path must end with a forward slash (/).
        self.path = path
        # The deletion result status of a single item.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.failed_paths is not None:
            result['failedPaths'] = self.failed_paths

        if self.path is not None:
            result['path'] = self.path

        if self.status is not None:
            result['status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('failedPaths') is not None:
            self.failed_paths = m.get('failedPaths')

        if m.get('path') is not None:
            self.path = m.get('path')

        if m.get('status') is not None:
            self.status = m.get('status')

        return self

