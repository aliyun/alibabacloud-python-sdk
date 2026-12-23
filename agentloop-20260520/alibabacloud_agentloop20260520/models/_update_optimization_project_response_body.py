# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_agentloop20260520 import models as main_models
from darabonba.model import DaraModel

class UpdateOptimizationProjectResponseBody(DaraModel):
    def __init__(
        self,
        project: main_models.OptimizationProject = None,
        request_id: str = None,
    ):
        # The details of the optimization project.
        self.project = project
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.project:
            self.project.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.project is not None:
            result['project'] = self.project.to_map()

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('project') is not None:
            temp_model = main_models.OptimizationProject()
            self.project = temp_model.from_map(m.get('project'))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

