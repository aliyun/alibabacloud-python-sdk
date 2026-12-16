# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ExecPipelineRunStageRequest(DaraModel):
    def __init__(
        self,
        code: str = None,
        id: str = None,
        project_id: int = None,
        skip: bool = None,
    ):
        # The code of the deployment pipeline stage. For more information, see the response of the GetPipelineRun operation.
        # 
        # This parameter is required.
        self.code = code
        # The unique identifier of the deployment pipeline.
        # 
        # This parameter is required.
        self.id = id
        # The ID of the DataWorks workspace. You can log on to the [DataWorks console](https://workbench.data.aliyun.com/console) and go to the Workspace Configuration page to obtain the workspace ID.
        # 
        # This parameter is required.
        self.project_id = project_id
        # Specifies whether to skip the DeleteNode stage. A value of true indicates that the deletion is skipped and the node is retained. A value of false or no value indicates that the original logic is executed. This parameter takes effect only for the DeleteNode stage.
        self.skip = skip

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.id is not None:
            result['Id'] = self.id

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        if self.skip is not None:
            result['Skip'] = self.skip

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        if m.get('Skip') is not None:
            self.skip = m.get('Skip')

        return self

