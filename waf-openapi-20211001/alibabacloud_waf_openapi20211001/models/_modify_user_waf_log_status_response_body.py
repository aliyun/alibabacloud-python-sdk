# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyUserWafLogStatusResponseBody(DaraModel):
    def __init__(
        self,
        log_store_name: str = None,
        project: str = None,
        project_name: bool = None,
        request_id: str = None,
    ):
        # The name of the Logstore in Simple Log Service.
        self.log_store_name = log_store_name
        # The name of the Simple Log Service project.
        self.project = project
        # **[Deprecated]** This field is deprecated.
        self.project_name = project_name
        # The request ID.
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.log_store_name is not None:
            result['LogStoreName'] = self.log_store_name

        if self.project is not None:
            result['Project'] = self.project

        if self.project_name is not None:
            result['ProjectName'] = self.project_name

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('LogStoreName') is not None:
            self.log_store_name = m.get('LogStoreName')

        if m.get('Project') is not None:
            self.project = m.get('Project')

        if m.get('ProjectName') is not None:
            self.project_name = m.get('ProjectName')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

