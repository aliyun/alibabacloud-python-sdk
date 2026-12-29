# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from alibabacloud_agentloop20260520 import models as main_models
from darabonba.model import DaraModel

class GetLoopieThreadResponseBody(DaraModel):
    def __init__(
        self,
        attributes: Dict[str, str] = None,
        create_time: str = None,
        request_id: str = None,
        status: str = None,
        thread_id: str = None,
        title: str = None,
        update_time: str = None,
        variables: main_models.GetLoopieThreadResponseBodyVariables = None,
        version: int = None,
    ):
        # The thread attributes. For a global assistant thread, the entry_type is global_assistant. The agentspace and business_region fields represent the business workspace and region, respectively.
        self.attributes = attributes
        # The time when the thread was created.
        self.create_time = create_time
        # The unique identifier of the request, which is used for troubleshooting.
        self.request_id = request_id
        # The thread status, such as active or archived. The status of a thread with completed conversations may be archived. If the status is not set, this field may be empty.
        self.status = status
        # The thread ID.
        self.thread_id = thread_id
        # The thread title.
        self.title = title
        # The time when the thread was last updated.
        self.update_time = update_time
        # The project and workspace information associated with the thread.
        self.variables = variables
        # The thread version number. The server generates this value when a thread is created or updated. The value may be a 19-digit integer. Read this value as a 64-bit signed integer.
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

        if self.request_id is not None:
            result['requestId'] = self.request_id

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

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('threadId') is not None:
            self.thread_id = m.get('threadId')

        if m.get('title') is not None:
            self.title = m.get('title')

        if m.get('updateTime') is not None:
            self.update_time = m.get('updateTime')

        if m.get('variables') is not None:
            temp_model = main_models.GetLoopieThreadResponseBodyVariables()
            self.variables = temp_model.from_map(m.get('variables'))

        if m.get('version') is not None:
            self.version = m.get('version')

        return self

class GetLoopieThreadResponseBodyVariables(DaraModel):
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

