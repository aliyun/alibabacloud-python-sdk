# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ProcessApprovalRequest(DaraModel):
    def __init__(
        self,
        approval_req_id: str = None,
        decision: str = None,
        post_approval_execution_mode: str = None,
    ):
        # The ID of the approval ticket. The value can be up to 128 characters in length.
        # 
        # This parameter is required.
        self.approval_req_id = approval_req_id
        # The action to perform on the approval ticket. Valid values:
        # - Approve: Approves the ticket. Only designated approvers can approve the ticket.
        # - Reject: Rejects the ticket. Only designated approvers can reject the ticket.
        # - Recall: Recalls the ticket. Only the initiator can recall the ticket.
        # 
        # This parameter is required.
        self.decision = decision
        # The execution mode after the approval ticket is approved.
        self.post_approval_execution_mode = post_approval_execution_mode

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

        if self.post_approval_execution_mode is not None:
            result['PostApprovalExecutionMode'] = self.post_approval_execution_mode

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ApprovalReqId') is not None:
            self.approval_req_id = m.get('ApprovalReqId')

        if m.get('Decision') is not None:
            self.decision = m.get('Decision')

        if m.get('PostApprovalExecutionMode') is not None:
            self.post_approval_execution_mode = m.get('PostApprovalExecutionMode')

        return self

