# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetBatchChangeTableOwnerStatusRequest(DaraModel):
    def __init__(
        self,
        batch_id: str = None,
    ):
        # The ID of the batch transfer task. This ID is returned after you call SubmitBatchChangeTableOwner to submit a batch transfer. You can use this ID to poll this operation and query the progress.
        # 
        # This parameter is required.
        self.batch_id = batch_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.batch_id is not None:
            result['BatchId'] = self.batch_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BatchId') is not None:
            self.batch_id = m.get('BatchId')

        return self

