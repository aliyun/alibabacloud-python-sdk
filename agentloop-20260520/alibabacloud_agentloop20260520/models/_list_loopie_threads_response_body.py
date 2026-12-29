# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict

from alibabacloud_agentloop20260520 import models as main_models
from darabonba.model import DaraModel

class ListLoopieThreadsResponseBody(DaraModel):
    def __init__(
        self,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
        thread_id: str = None,
        threads: List[main_models.ListLoopieThreadsResponseBodyThreads] = None,
        total: int = None,
    ):
        # The maximum number of records to return per page.
        self.max_results = max_results
        # The pagination token for the next page. If this value is not empty, use it as the nextToken parameter in the next request. If this value is not returned or is empty, stop pagination.
        self.next_token = next_token
        # The unique identifier of the request, which is used for troubleshooting.
        self.request_id = request_id
        # A reserved field. Ignore this field. To read the ID of each session in the list, use the threadId field in the threads array.
        self.thread_id = thread_id
        # The list of sessions on the current page. The list may be empty after filtering. Even so, check the nextToken value.
        self.threads = threads
        # This field is not returned in the current version. Determine whether to continue pagination based on the nextToken value.
        self.total = total

    def validate(self):
        if self.threads:
            for v1 in self.threads:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.thread_id is not None:
            result['threadId'] = self.thread_id

        result['threads'] = []
        if self.threads is not None:
            for k1 in self.threads:
                result['threads'].append(k1.to_map() if k1 else None)

        if self.total is not None:
            result['total'] = self.total

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('threadId') is not None:
            self.thread_id = m.get('threadId')

        self.threads = []
        if m.get('threads') is not None:
            for k1 in m.get('threads'):
                temp_model = main_models.ListLoopieThreadsResponseBodyThreads()
                self.threads.append(temp_model.from_map(k1))

        if m.get('total') is not None:
            self.total = m.get('total')

        return self

class ListLoopieThreadsResponseBodyThreads(DaraModel):
    def __init__(
        self,
        attributes: Dict[str, str] = None,
        create_time: str = None,
        status: str = None,
        thread_id: str = None,
        title: str = None,
        update_time: str = None,
        variables: main_models.ListLoopieThreadsResponseBodyThreadsVariables = None,
        version: int = None,
    ):
        # The session attributes. For global assistant sessions, the entry_type attribute is global_assistant. The agentspace and business_region attributes indicate the business workspace and region, respectively.
        self.attributes = attributes
        # The time when the session was created.
        self.create_time = create_time
        # The session status, such as active or archived. Sessions with completed conversations may have the archived status. This field may be empty if the status is not set.
        self.status = status
        # The session ID.
        self.thread_id = thread_id
        # The session title.
        self.title = title
        # The time when the session was last updated.
        self.update_time = update_time
        # The information about the project and workspace associated with the session.
        self.variables = variables
        # The session version number. The server generates this value when creating or updating a session. The value may be a 19-digit integer. Read this value as a 64-bit signed integer.
        self.version = version

    def validate(self):
        if self.variables:
            self.variables.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.attributes is not None:
            result['attributes'] = self.attributes

        if self.create_time is not None:
            result['createTime'] = self.create_time

        if self.status is not None:
            result['status'] = self.status

        if self.thread_id is not None:
            result['threadId'] = self.thread_id

        if self.title is not None:
            result['title'] = self.title

        if self.update_time is not None:
            result['updateTime'] = self.update_time

        if self.variables is not None:
            result['variables'] = self.variables.to_map()

        if self.version is not None:
            result['version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('attributes') is not None:
            self.attributes = m.get('attributes')

        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('threadId') is not None:
            self.thread_id = m.get('threadId')

        if m.get('title') is not None:
            self.title = m.get('title')

        if m.get('updateTime') is not None:
            self.update_time = m.get('updateTime')

        if m.get('variables') is not None:
            temp_model = main_models.ListLoopieThreadsResponseBodyThreadsVariables()
            self.variables = temp_model.from_map(m.get('variables'))

        if m.get('version') is not None:
            self.version = m.get('version')

        return self

class ListLoopieThreadsResponseBodyThreadsVariables(DaraModel):
    def __init__(
        self,
        project: str = None,
        workspace: str = None,
    ):
        # The project name.
        self.project = project
        # The workspace name.
        self.workspace = workspace

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.project is not None:
            result['project'] = self.project

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('project') is not None:
            self.project = m.get('project')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

