# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class BrandKnowledgeOperation(DaraModel):
    def __init__(
        self,
        document_id: str = None,
        status: str = None,
        task_id: str = None,
    ):
        # The knowledge base document ID.
        self.document_id = document_id
        # The processing status after the material operation.
        self.status = status
        # The task ID used to query the processing progress.
        self.task_id = task_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.document_id is not None:
            result['DocumentId'] = self.document_id

        if self.status is not None:
            result['Status'] = self.status

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DocumentId') is not None:
            self.document_id = m.get('DocumentId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        return self

