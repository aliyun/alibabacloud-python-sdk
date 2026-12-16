# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AssociateProjectToImageRequest(DaraModel):
    def __init__(
        self,
        id: str = None,
        project_id: int = None,
    ):
        # The ID of the image to associate with the workspace. Only custom images of the current tenant are supported. You can call the [ListImages](https://api.aliyun.com/document/dataworks-public/2024-05-18/ListImages) operation, select the target image where `Official=false` in `PagingInfo.ImageList[]`, and use the `Id` from the same record.
        # 
        # This parameter is required.
        self.id = id
        # The project ID.
        # 
        # This parameter is required.
        self.project_id = project_id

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

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        return self

