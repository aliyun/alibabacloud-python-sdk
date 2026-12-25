# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ApproveOrderRequest(DaraModel):
    def __init__(
        self,
        approval_node_id: int = None,
        approval_node_pos: str = None,
        approval_type: str = None,
        comment: str = None,
        new_approver: int = None,
        new_approver_list: str = None,
        old_approver: int = None,
        real_login_user_uid: str = None,
        tid: int = None,
        workflow_instance_id: int = None,
    ):
        # The ID of the approval node to be added. The node must be a custom approval node. This parameter is required when the ApprovalType parameter is set to ADD_APPROVAL_NODE.
        self.approval_node_id = approval_node_id
        # The position where the approval node is added. This parameter is required when the ApprovalType parameter is set to ADD_APPROVAL_NODE. Valid values:
        # 
        # - **PRE_ADD_APPROVAL_NODE**: add the approval node before the current node
        # - **POST_ADD_APPROVAL_NODE**: add the approval node after the current node
        self.approval_node_pos = approval_node_pos
        # The approval action. Valid values:
        # - **AGREE**: agree
        # - **CANCEL**: cancel
        # - **REJECT**: reject
        # - **TRANSFER**: transfer
        # - **ADD_APPROVAL_NODE**: add an approval node
        # 
        # This parameter is required.
        self.approval_type = approval_type
        # The comment.
        self.comment = comment
        # The ID of the user to whom the ticket is transferred. This parameter is required when the ApprovalType parameter is set to TRANSFER.
        self.new_approver = new_approver
        # > Specify this parameter or the NewApprover parameter when the ApprovalType parameter is set to TRANSFER.
        # 
        # The list of IDs of the users to whom the ticket is transferred. Separate multiple user IDs with commas (,).
        self.new_approver_list = new_approver_list
        # The ID of the user who transfers the ticket. Default value: the ID of the current user. If the current user is an administrator or a database administrator (DBA), you can specify the ID of another relevant user.
        self.old_approver = old_approver
        # The Alibaba Cloud account UID of the user who actually calls the API operation. <props="china">For more information, see [Specify the API caller](https://help.aliyun.com/document_detail/2835451.html).
        self.real_login_user_uid = real_login_user_uid
        # The tenant ID. You can call the [GetUserActiveTenant](https://help.aliyun.com/document_detail/198073.html) operation to obtain the value of this parameter.
        self.tid = tid
        # The workflow instance ID. You can call the [GetOrderBaseInfo](https://help.aliyun.com/document_detail/144642.html) operation to obtain the value of this parameter.
        # 
        # This parameter is required.
        self.workflow_instance_id = workflow_instance_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.approval_node_id is not None:
            result['ApprovalNodeId'] = self.approval_node_id

        if self.approval_node_pos is not None:
            result['ApprovalNodePos'] = self.approval_node_pos

        if self.approval_type is not None:
            result['ApprovalType'] = self.approval_type

        if self.comment is not None:
            result['Comment'] = self.comment

        if self.new_approver is not None:
            result['NewApprover'] = self.new_approver

        if self.new_approver_list is not None:
            result['NewApproverList'] = self.new_approver_list

        if self.old_approver is not None:
            result['OldApprover'] = self.old_approver

        if self.real_login_user_uid is not None:
            result['RealLoginUserUid'] = self.real_login_user_uid

        if self.tid is not None:
            result['Tid'] = self.tid

        if self.workflow_instance_id is not None:
            result['WorkflowInstanceId'] = self.workflow_instance_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ApprovalNodeId') is not None:
            self.approval_node_id = m.get('ApprovalNodeId')

        if m.get('ApprovalNodePos') is not None:
            self.approval_node_pos = m.get('ApprovalNodePos')

        if m.get('ApprovalType') is not None:
            self.approval_type = m.get('ApprovalType')

        if m.get('Comment') is not None:
            self.comment = m.get('Comment')

        if m.get('NewApprover') is not None:
            self.new_approver = m.get('NewApprover')

        if m.get('NewApproverList') is not None:
            self.new_approver_list = m.get('NewApproverList')

        if m.get('OldApprover') is not None:
            self.old_approver = m.get('OldApprover')

        if m.get('RealLoginUserUid') is not None:
            self.real_login_user_uid = m.get('RealLoginUserUid')

        if m.get('Tid') is not None:
            self.tid = m.get('Tid')

        if m.get('WorkflowInstanceId') is not None:
            self.workflow_instance_id = m.get('WorkflowInstanceId')

        return self

