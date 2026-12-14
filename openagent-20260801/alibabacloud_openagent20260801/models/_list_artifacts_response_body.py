# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_openagent20260801 import models as main_models
from darabonba.model import DaraModel

class ListArtifactsResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListArtifactsResponseBodyData = None,
        error_code: str = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The paging list and statistics information of regular session artifacts.
        # 
        # This parameter is required.
        self.data = data
        # The business error code. This field is not returned if the request is successful.
        self.error_code = error_code
        # The HTTP status code. This field is not returned if the request is successful.
        self.http_status_code = http_status_code
        # The error message. This field is not returned if the request is successful.
        self.message = message
        # The request ID, which is used to locate and troubleshoot issues.
        # 
        # This parameter is required.
        self.request_id = request_id
        # Indicates whether the request is successful. A value of true indicates success.
        # 
        # This parameter is required.
        self.success = success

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

        if self.error_code is not None:
            result['errorCode'] = self.error_code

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
        if m.get('data') is not None:
            temp_model = main_models.ListArtifactsResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')

        if m.get('httpStatusCode') is not None:
            self.http_status_code = m.get('httpStatusCode')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('success') is not None:
            self.success = m.get('success')

        return self

class ListArtifactsResponseBodyData(DaraModel):
    def __init__(
        self,
        items: List[main_models.ListArtifactsResponseBodyDataItems] = None,
        max_results: int = None,
        next_token: str = None,
        total: int = None,
    ):
        # The list of artifact file records, sorted in descending order by file modification time and record ID.
        # 
        # This parameter is required.
        self.items = items
        # The maximum number of records per page that takes effect for this query.
        # 
        # This parameter is required.
        self.max_results = max_results
        # The pagination cursor for the next page. Returns null if the last page is reached or the result is empty.
        # 
        # This parameter is required.
        self.next_token = next_token
        # The total number of artifacts that meet the current filter conditions.
        # 
        # This parameter is required.
        self.total = total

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
        result['items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['items'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.total is not None:
            result['total'] = self.total

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.items = []
        if m.get('items') is not None:
            for k1 in m.get('items'):
                temp_model = main_models.ListArtifactsResponseBodyDataItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('total') is not None:
            self.total = m.get('total')

        return self

class ListArtifactsResponseBodyDataItems(DaraModel):
    def __init__(
        self,
        file_type: str = None,
        id: str = None,
        job_execution_id: str = None,
        job_schedule_id: str = None,
        modified_at: str = None,
        name: str = None,
        path: str = None,
        session_id: str = None,
        source_name: str = None,
        source_type: str = None,
    ):
        # The type of the artifact file. Valid values: image (images), document (documents), spreadsheet (spreadsheets), ppt (presentations), html (web pages), code (code), and other (others).
        # 
        # This parameter is required.
        self.file_type = file_type
        # The unique identifier of the artifact record, which is a decimal numeric string.
        # 
        # This parameter is required.
        self.id = id
        # The ID of the associated scheduled task execution instance. This value is always null for regular session artifacts.
        # 
        # This parameter is required.
        self.job_execution_id = job_execution_id
        # The ID of the associated scheduled task. This value is always null for regular session artifacts.
        # 
        # This parameter is required.
        self.job_schedule_id = job_schedule_id
        # The last modification time of the artifact file, in ISO 8601 format with millisecond precision (UTC).
        # 
        # This parameter is required.
        self.modified_at = modified_at
        # The actual file name of the artifact.
        # 
        # This parameter is required.
        self.name = name
        # The relative path of the artifact file in the workspace. The original case is preserved.
        # 
        # This parameter is required.
        self.path = path
        # The ID of the session to which the artifact belongs. You can use this ID together with path to call GetWorkspaceFileUrl and obtain a temporary download URL.
        # 
        # This parameter is required.
        self.session_id = session_id
        # The current title of the session to which the artifact belongs. Returns null if the session is unnamed or if the title retrieval times out or is unreachable.
        # 
        # This parameter is required.
        self.source_name = source_name
        # The source type of the artifact. Valid values: CONVERSATION (regular session) and SCHEDULED_TASK (scheduled task). This operation always returns CONVERSATION.
        # 
        # This parameter is required.
        self.source_type = source_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.file_type is not None:
            result['fileType'] = self.file_type

        if self.id is not None:
            result['id'] = self.id

        if self.job_execution_id is not None:
            result['jobExecutionId'] = self.job_execution_id

        if self.job_schedule_id is not None:
            result['jobScheduleId'] = self.job_schedule_id

        if self.modified_at is not None:
            result['modifiedAt'] = self.modified_at

        if self.name is not None:
            result['name'] = self.name

        if self.path is not None:
            result['path'] = self.path

        if self.session_id is not None:
            result['sessionId'] = self.session_id

        if self.source_name is not None:
            result['sourceName'] = self.source_name

        if self.source_type is not None:
            result['sourceType'] = self.source_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('fileType') is not None:
            self.file_type = m.get('fileType')

        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('jobExecutionId') is not None:
            self.job_execution_id = m.get('jobExecutionId')

        if m.get('jobScheduleId') is not None:
            self.job_schedule_id = m.get('jobScheduleId')

        if m.get('modifiedAt') is not None:
            self.modified_at = m.get('modifiedAt')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('path') is not None:
            self.path = m.get('path')

        if m.get('sessionId') is not None:
            self.session_id = m.get('sessionId')

        if m.get('sourceName') is not None:
            self.source_name = m.get('sourceName')

        if m.get('sourceType') is not None:
            self.source_type = m.get('sourceType')

        return self

