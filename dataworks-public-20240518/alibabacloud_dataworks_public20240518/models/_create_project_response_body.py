# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateProjectResponseBody(DaraModel):
    def __init__(
        self,
        id: int = None,
        project_id: int = None,
        request_id: str = None,
    ):
        # The ID of the newly created workspace. After this operation returns, pass this value as the `Id` to [GetProject](https://api.aliyun.com/document/dataworks-public/2024-05-18/GetProject) and check `Project.Status` for the initialization result.
        self.id = id
        # **[Deprecated]** The ID of the DataWorks workspace created in this request. Note: This field is deprecated. Use the Id field instead.
        self.project_id = project_id
        # The request ID. You can use this ID to locate logs and troubleshoot issues.
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.id is not None:
            result['Id'] = self.id

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

