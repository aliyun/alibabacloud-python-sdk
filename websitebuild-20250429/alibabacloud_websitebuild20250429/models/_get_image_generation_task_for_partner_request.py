# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetImageGenerationTaskForPartnerRequest(DaraModel):
    def __init__(
        self,
        task_id: str = None,
    ):
        # Required. The task UUID returned by the submit operation. Only tasks created by the current trusted Alibaba Cloud account can be queried. Tasks from other accounts are treated as non-existent. The original site or metering parameters cannot be overridden.
        # 
        # This parameter is required.
        self.task_id = task_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.task_id is not None:
            result['TaskId'] = self.task_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        return self

