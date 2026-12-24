# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ResumeBatchRequest(DaraModel):
    def __init__(
        self,
        id: str = None,
        project_name: str = None,
    ):
        # The ID of the batch task. For more information about how to obtain the batch task ID, see [Create a batch task](https://help.aliyun.com/document_detail/606694.html).
        # 
        # This parameter is required.
        self.id = id
        # The name of the project. For more information about how to obtain the project name, see [Create a project](https://help.aliyun.com/document_detail/478153.html).
        # 
        # This parameter is required.
        self.project_name = project_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.id is not None:
            result['Id'] = self.id

        if self.project_name is not None:
            result['ProjectName'] = self.project_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('ProjectName') is not None:
            self.project_name = m.get('ProjectName')

        return self

