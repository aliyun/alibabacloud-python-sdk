# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DissociateProjectFromImageRequest(DaraModel):
    def __init__(
        self,
        id: str = None,
        project_id: int = None,
    ):
        # The image ID. You can only dissociate custom images from workspaces. You can identify the image type based on the Official field returned by ListImages. A value of false indicates a non-official image. To create a custom image, use the DataWorks console.
        # 
        # This parameter is required.
        self.id = id
        # The workspace ID.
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

