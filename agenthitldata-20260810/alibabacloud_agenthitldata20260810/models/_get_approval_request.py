# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetApprovalRequest(DaraModel):
    def __init__(
        self,
        approval_req_id: str = None,
    ):
        # The ID of the approval request. The ID can be up to 128 characters in length.
        # 
        # This parameter is required.
        self.approval_req_id = approval_req_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.approval_req_id is not None:
            result['ApprovalReqId'] = self.approval_req_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ApprovalReqId') is not None:
            self.approval_req_id = m.get('ApprovalReqId')

        return self

