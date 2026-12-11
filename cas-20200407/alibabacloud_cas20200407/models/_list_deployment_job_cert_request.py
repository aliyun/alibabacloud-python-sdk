# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListDeploymentJobCertRequest(DaraModel):
    def __init__(
        self,
        job_id: int = None,
    ):
        # The ID of the deployment task. The ID is the task **ID** returned by [CreateDeploymentJob](https://help.aliyun.com/document_detail/2712234.html). You can also obtain the ID by calling the [ListDeploymentJob](https://help.aliyun.com/document_detail/2712223.html) operation.
        # 
        # This parameter is required.
        self.job_id = job_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.job_id is not None:
            result['JobId'] = self.job_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('JobId') is not None:
            self.job_id = m.get('JobId')

        return self

