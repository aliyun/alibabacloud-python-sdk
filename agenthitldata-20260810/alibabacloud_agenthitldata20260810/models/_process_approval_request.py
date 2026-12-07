# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ProcessApprovalRequest(DaraModel):
    def __init__(
        self,
        approval_req_id: str = None,
        decision: str = None,
    ):
        # The ID of the approval request. The value can be up to 128 characters in length.
        # 
        # This parameter is required.
        self.approval_req_id = approval_req_id
        # The action to perform on the approval request. Valid values:
        # - Approve: Approves the request. Only designated approvers can approve the request.
        # - Reject: Rejects the request. Only designated approvers can reject the request.
        # - Recall: Recalls the request. Only the initiator can recall the request.
        # 
        # This parameter is required.
        self.decision = decision

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.approval_req_id is not None:
            result['ApprovalReqId'] = self.approval_req_id

        if self.decision is not None:
            result['Decision'] = self.decision

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ApprovalReqId') is not None:
            self.approval_req_id = m.get('ApprovalReqId')

        if m.get('Decision') is not None:
            self.decision = m.get('Decision')

        return self

