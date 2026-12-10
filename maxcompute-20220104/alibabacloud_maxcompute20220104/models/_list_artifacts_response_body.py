# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class ListArtifactsResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListArtifactsResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The artifact list and pagination information.
        self.data = data
        # The error code. This field is not returned if the call is successful. If the call fails, a specific error code is returned to help identify the cause of the error.
        self.error_code = error_code
        # The error message. This field is not returned if the call is successful. If the call fails, a human-readable error description is returned.
        self.error_msg = error_msg
        # The business status code. This field is not returned if the call is successful. If the call fails, the corresponding HTTP error code is returned, such as 400, 403, 404, or 500.
        self.http_code = http_code
        # The request ID, which uniquely identifies the request. You can use this ID for troubleshooting and log correlation.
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

        if self.error_code is not None:
            result['errorCode'] = self.error_code

        if self.error_msg is not None:
            result['errorMsg'] = self.error_msg

        if self.http_code is not None:
            result['httpCode'] = self.http_code

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = main_models.ListArtifactsResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')

        if m.get('errorMsg') is not None:
            self.error_msg = m.get('errorMsg')

        if m.get('httpCode') is not None:
            self.http_code = m.get('httpCode')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class ListArtifactsResponseBodyData(DaraModel):
    def __init__(
        self,
        artifacts: List[main_models.ListArtifactsResponseBodyDataArtifacts] = None,
        max_results: int = None,
        next_token: str = None,
        report_content: str = None,
        shared_system_task: bool = None,
    ):
        # The list of artifacts.
        self.artifacts = artifacts
        # The maximum number of entries to return for the current request.
        self.max_results = max_results
        # The pagination token for the next page. An empty string indicates that no more data is available.
        self.next_token = next_token
        # The UTF-8 body of the corresponding HTML or Markdown file returned when reportPath is specified. The maximum size of a single file is 1 MiB.
        self.report_content = report_content
        # Indicates whether the shared read permissions of the main account system task are used.
        self.shared_system_task = shared_system_task

    def validate(self):
        if self.artifacts:
            for v1 in self.artifacts:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['artifacts'] = []
        if self.artifacts is not None:
            for k1 in self.artifacts:
                result['artifacts'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.report_content is not None:
            result['reportContent'] = self.report_content

        if self.shared_system_task is not None:
            result['sharedSystemTask'] = self.shared_system_task

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.artifacts = []
        if m.get('artifacts') is not None:
            for k1 in m.get('artifacts'):
                temp_model = main_models.ListArtifactsResponseBodyDataArtifacts()
                self.artifacts.append(temp_model.from_map(k1))

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('reportContent') is not None:
            self.report_content = m.get('reportContent')

        if m.get('sharedSystemTask') is not None:
            self.shared_system_task = m.get('sharedSystemTask')

        return self

class ListArtifactsResponseBodyDataArtifacts(DaraModel):
    def __init__(
        self,
        artifact_id: str = None,
        content_type: str = None,
        conversation_id: str = None,
        conversation_title: str = None,
        created_at: str = None,
        metadata: Dict[str, Any] = None,
        path: str = None,
        title: str = None,
        type: str = None,
        updated_at: str = None,
    ):
        # The artifact ID, which uniquely identifies an analysis artifact.
        self.artifact_id = artifact_id
        # The MIME type of the artifact content, such as text/markdown, text/csv, or application/json.
        self.content_type = content_type
        # The ID of the conversation in which the artifact was generated.
        self.conversation_id = conversation_id
        # The title of the conversation in which the artifact was generated.
        self.conversation_title = conversation_title
        # The time when the artifact was created. The time is displayed in UTC and follows the RFC 3339 format, such as 2026-08-27T08:53:38.000Z.
        self.created_at = created_at
        # The metadata of the artifact. The content varies based on the artifact type.
        self.metadata = metadata
        # The relative storage path of the artifact file, which is used to retrieve the artifact content.
        self.path = path
        # The title of the artifact.
        self.title = title
        # The artifact type. Valid values: dataset, table, chart, dashboard, report, sql, python, maxframe, and udf.
        self.type = type
        # The time when the artifact was last updated. The time is displayed in UTC and follows the RFC 3339 format, such as 2026-08-27T08:53:38.000Z.
        self.updated_at = updated_at

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.artifact_id is not None:
            result['artifactId'] = self.artifact_id

        if self.content_type is not None:
            result['contentType'] = self.content_type

        if self.conversation_id is not None:
            result['conversationId'] = self.conversation_id

        if self.conversation_title is not None:
            result['conversationTitle'] = self.conversation_title

        if self.created_at is not None:
            result['createdAt'] = self.created_at

        if self.metadata is not None:
            result['metadata'] = self.metadata

        if self.path is not None:
            result['path'] = self.path

        if self.title is not None:
            result['title'] = self.title

        if self.type is not None:
            result['type'] = self.type

        if self.updated_at is not None:
            result['updatedAt'] = self.updated_at

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('artifactId') is not None:
            self.artifact_id = m.get('artifactId')

        if m.get('contentType') is not None:
            self.content_type = m.get('contentType')

        if m.get('conversationId') is not None:
            self.conversation_id = m.get('conversationId')

        if m.get('conversationTitle') is not None:
            self.conversation_title = m.get('conversationTitle')

        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')

        if m.get('metadata') is not None:
            self.metadata = m.get('metadata')

        if m.get('path') is not None:
            self.path = m.get('path')

        if m.get('title') is not None:
            self.title = m.get('title')

        if m.get('type') is not None:
            self.type = m.get('type')

        if m.get('updatedAt') is not None:
            self.updated_at = m.get('updatedAt')

        return self

