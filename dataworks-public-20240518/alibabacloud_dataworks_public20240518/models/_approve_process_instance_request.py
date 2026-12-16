# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ApproveProcessInstanceRequest(DaraModel):
    def __init__(
        self,
        approval_action: str = None,
        approval_comment: str = None,
        client_token: str = None,
        new_expiration: int = None,
        process_instance_id: str = None,
    ):
        # The approval action. Valid values:
        # 
        # - Agree: Approves the request.
        # 
        # - Deny: Rejects the request.
        # 
        # This parameter is required.
        self.approval_action = approval_action
        # The approval comment.
        # 
        # This parameter is required.
        self.approval_comment = approval_comment
        # The idempotency token. A UUID is recommended.
        self.client_token = client_token
        # The new expiration time of the authorization. The value is a timestamp in milliseconds.
        self.new_expiration = new_expiration
        # The process instance ID. Approval tickets from both the new and legacy Security Center are supported.
        # 
        # Call the [ListPendingApprovals](https://api.aliyun.com/document/dataworks-public/2024-05-18/ListPendingApprovals) operation with the same caller identity and filter the results by the `DefSchema` and `ResourceType` of the application ticket, such as `DefSchema=MaxCompute` and `ResourceType=["table"]`. Obtain the value from `Data.Data[].ProcessInstanceId` of the target record. When you call the [ListMyRelatedApprovals](https://api.aliyun.com/document/dataworks-public/2024-05-18/ListMyRelatedApprovals) operation, you can also specify `Statuses=["WaitApproval"]` to filter pending approval records. The return path for the process instance ID is the same.
        # 
        # This parameter is required.
        self.process_instance_id = process_instance_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.approval_action is not None:
            result['ApprovalAction'] = self.approval_action

        if self.approval_comment is not None:
            result['ApprovalComment'] = self.approval_comment

        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.new_expiration is not None:
            result['NewExpiration'] = self.new_expiration

        if self.process_instance_id is not None:
            result['ProcessInstanceId'] = self.process_instance_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ApprovalAction') is not None:
            self.approval_action = m.get('ApprovalAction')

        if m.get('ApprovalComment') is not None:
            self.approval_comment = m.get('ApprovalComment')

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('NewExpiration') is not None:
            self.new_expiration = m.get('NewExpiration')

        if m.get('ProcessInstanceId') is not None:
            self.process_instance_id = m.get('ProcessInstanceId')

        return self

