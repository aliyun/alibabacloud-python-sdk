# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agenthitldata20260810 import models as main_models
from darabonba.model import DaraModel

class GetApprovalResponseBody(DaraModel):
    def __init__(
        self,
        action_plan: str = None,
        agent_scene: str = None,
        approval_req_id: str = None,
        approved_at: str = None,
        approver_principal_id: str = None,
        approver_principal_name: str = None,
        approver_principal_type: str = None,
        assigned_approver_info: main_models.GetApprovalResponseBodyAssignedApproverInfo = None,
        client_agent_name: str = None,
        created_at: str = None,
        description: str = None,
        expired_at: str = None,
        post_approval_execution: main_models.GetApprovalResponseBodyPostApprovalExecution = None,
        region_id: str = None,
        request_id: str = None,
        requester_principal_id: str = None,
        requester_principal_name: str = None,
        requester_principal_type: str = None,
        risk_summary: str = None,
        server_agent_name: str = None,
        status: str = None,
        title: str = None,
    ):
        # The action plan submitted for approval, which lists the actions to be executed.
        self.action_plan = action_plan
        # The execution scenario of the agent. Valid values:
        # - Chat
        # - ScheduledTask
        self.agent_scene = agent_scene
        # The ID of the approval request. You can use this ID to query the details of the approval request or process the approval request.
        self.approval_req_id = approval_req_id
        # The time when the approval request was actually processed. This field may have a value when the request is approved, rejected, or recalled. Approval requests created in a region use UTC time. The Z in the example indicates UTC.
        self.approved_at = approved_at
        # The ID of the principal that actually approved, rejected, or recalled the request.
        self.approver_principal_id = approver_principal_id
        # The name of the RAM user who actually processed the approval request. This field is returned only when the username can be queried.
        self.approver_principal_name = approver_principal_name
        # The type of the principal that actually processed the approval request. This type is used together with ApproverPrincipalId to identify the actual processor.
        self.approver_principal_type = approver_principal_type
        # The information about the assigned approvers configured for the approval request.
        self.assigned_approver_info = assigned_approver_info
        # The name of the client agent that initiated the operation.
        self.client_agent_name = client_agent_name
        # The time when the approval request was created. Approval requests created in a region use UTC time. The Z in the example indicates UTC.
        self.created_at = created_at
        # The description of the action plan provided by the initiator when submitting the approval request.
        self.description = description
        # The expiration time of the approval request. Approval requests created in a region use UTC time. The Z in the example indicates UTC.
        self.expired_at = expired_at
        # The information about the post-approval execution policy, including the supported execution modes, the default execution mode, and the selected execution mode after approval. This field is returned only when a post-approval execution policy is configured during the creation of the approval request.
        self.post_approval_execution = post_approval_execution
        # The ID of the Alibaba Cloud region to which the approval request belongs.
        self.region_id = region_id
        # The ID of the request. You can use the ID to correlate requests and troubleshoot issues.
        self.request_id = request_id
        # The ID of the principal that initiated the approval request. This ID is used together with RequesterPrincipalType to identify the initiator.
        self.requester_principal_id = requester_principal_id
        # The name of the RAM user who initiated the approval request. This field is returned only when the username can be queried.
        self.requester_principal_name = requester_principal_name
        # The type of the principal that initiated the approval request. Valid values:
        # - sub: RAM user.
        # - customer: Alibaba Cloud account.
        # - AssumedRoleUser: session principal that assumes a RAM role.
        self.requester_principal_type = requester_principal_type
        # The risk summary of the action plan, which summarizes the actions in the plan and the actions that require approval.
        self.risk_summary = risk_summary
        # The name of the server agent involved in the operation.
        self.server_agent_name = server_agent_name
        # The current status of the approval request. Valid values:
        # - PENDING: The request is pending.
        # - APPROVED: The request is approved.
        # - REJECTED: The request is rejected.
        # - RECALLED: The request is recalled.
        # - EXPIRED: The request has expired.
        self.status = status
        # The title of the approval request, which summarizes the action plan submitted for approval.
        self.title = title

    def validate(self):
        if self.assigned_approver_info:
            self.assigned_approver_info.validate()
        if self.post_approval_execution:
            self.post_approval_execution.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.action_plan is not None:
            result['ActionPlan'] = self.action_plan

        if self.agent_scene is not None:
            result['AgentScene'] = self.agent_scene

        if self.approval_req_id is not None:
            result['ApprovalReqId'] = self.approval_req_id

        if self.approved_at is not None:
            result['ApprovedAt'] = self.approved_at

        if self.approver_principal_id is not None:
            result['ApproverPrincipalId'] = self.approver_principal_id

        if self.approver_principal_name is not None:
            result['ApproverPrincipalName'] = self.approver_principal_name

        if self.approver_principal_type is not None:
            result['ApproverPrincipalType'] = self.approver_principal_type

        if self.assigned_approver_info is not None:
            result['AssignedApproverInfo'] = self.assigned_approver_info.to_map()

        if self.client_agent_name is not None:
            result['ClientAgentName'] = self.client_agent_name

        if self.created_at is not None:
            result['CreatedAt'] = self.created_at

        if self.description is not None:
            result['Description'] = self.description

        if self.expired_at is not None:
            result['ExpiredAt'] = self.expired_at

        if self.post_approval_execution is not None:
            result['PostApprovalExecution'] = self.post_approval_execution.to_map()

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.requester_principal_id is not None:
            result['RequesterPrincipalId'] = self.requester_principal_id

        if self.requester_principal_name is not None:
            result['RequesterPrincipalName'] = self.requester_principal_name

        if self.requester_principal_type is not None:
            result['RequesterPrincipalType'] = self.requester_principal_type

        if self.risk_summary is not None:
            result['RiskSummary'] = self.risk_summary

        if self.server_agent_name is not None:
            result['ServerAgentName'] = self.server_agent_name

        if self.status is not None:
            result['Status'] = self.status

        if self.title is not None:
            result['Title'] = self.title

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ActionPlan') is not None:
            self.action_plan = m.get('ActionPlan')

        if m.get('AgentScene') is not None:
            self.agent_scene = m.get('AgentScene')

        if m.get('ApprovalReqId') is not None:
            self.approval_req_id = m.get('ApprovalReqId')

        if m.get('ApprovedAt') is not None:
            self.approved_at = m.get('ApprovedAt')

        if m.get('ApproverPrincipalId') is not None:
            self.approver_principal_id = m.get('ApproverPrincipalId')

        if m.get('ApproverPrincipalName') is not None:
            self.approver_principal_name = m.get('ApproverPrincipalName')

        if m.get('ApproverPrincipalType') is not None:
            self.approver_principal_type = m.get('ApproverPrincipalType')

        if m.get('AssignedApproverInfo') is not None:
            temp_model = main_models.GetApprovalResponseBodyAssignedApproverInfo()
            self.assigned_approver_info = temp_model.from_map(m.get('AssignedApproverInfo'))

        if m.get('ClientAgentName') is not None:
            self.client_agent_name = m.get('ClientAgentName')

        if m.get('CreatedAt') is not None:
            self.created_at = m.get('CreatedAt')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('ExpiredAt') is not None:
            self.expired_at = m.get('ExpiredAt')

        if m.get('PostApprovalExecution') is not None:
            temp_model = main_models.GetApprovalResponseBodyPostApprovalExecution()
            self.post_approval_execution = temp_model.from_map(m.get('PostApprovalExecution'))

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('RequesterPrincipalId') is not None:
            self.requester_principal_id = m.get('RequesterPrincipalId')

        if m.get('RequesterPrincipalName') is not None:
            self.requester_principal_name = m.get('RequesterPrincipalName')

        if m.get('RequesterPrincipalType') is not None:
            self.requester_principal_type = m.get('RequesterPrincipalType')

        if m.get('RiskSummary') is not None:
            self.risk_summary = m.get('RiskSummary')

        if m.get('ServerAgentName') is not None:
            self.server_agent_name = m.get('ServerAgentName')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Title') is not None:
            self.title = m.get('Title')

        return self

class GetApprovalResponseBodyPostApprovalExecution(DaraModel):
    def __init__(
        self,
        default_mode: str = None,
        selected_mode: str = None,
        supported_modes: List[str] = None,
    ):
        # The default post-approval execution mode for the approval request. This default value is used when you call ProcessApproval to approve the request without specifying an execution mode. Valid values:
        # - RequireConfirm: Secondary confirmation is required before execution after the request is approved.
        # - AutoExecute: The request is automatically executed after approval without secondary confirmation.
        self.default_mode = default_mode
        # The actual post-approval execution mode selected when the request is approved. This field is returned only when the status of the approval request is APPROVED and the execution mode is recorded. Valid values:
        # - RequireConfirm: Secondary confirmation is required before execution after the request is approved.
        # - AutoExecute: The request is automatically executed after approval without secondary confirmation.
        self.selected_mode = selected_mode
        # The list of post-approval execution modes supported by the approval request.
        self.supported_modes = supported_modes

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.default_mode is not None:
            result['DefaultMode'] = self.default_mode

        if self.selected_mode is not None:
            result['SelectedMode'] = self.selected_mode

        if self.supported_modes is not None:
            result['SupportedModes'] = self.supported_modes

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DefaultMode') is not None:
            self.default_mode = m.get('DefaultMode')

        if m.get('SelectedMode') is not None:
            self.selected_mode = m.get('SelectedMode')

        if m.get('SupportedModes') is not None:
            self.supported_modes = m.get('SupportedModes')

        return self

class GetApprovalResponseBodyAssignedApproverInfo(DaraModel):
    def __init__(
        self,
        approvers: List[main_models.GetApprovalResponseBodyAssignedApproverInfoApprovers] = None,
    ):
        # The list of assigned approvers. Each item describes a principal assigned to process the request.
        self.approvers = approvers

    def validate(self):
        if self.approvers:
            for v1 in self.approvers:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Approvers'] = []
        if self.approvers is not None:
            for k1 in self.approvers:
                result['Approvers'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.approvers = []
        if m.get('Approvers') is not None:
            for k1 in m.get('Approvers'):
                temp_model = main_models.GetApprovalResponseBodyAssignedApproverInfoApprovers()
                self.approvers.append(temp_model.from_map(k1))

        return self



class GetApprovalResponseBodyAssignedApproverInfoApprovers(DaraModel):
    def __init__(
        self,
        approver_principal_id: str = None,
        approver_principal_name: str = None,
        approver_principal_type: str = None,
    ):
        # The ID of the assigned approver.
        self.approver_principal_id = approver_principal_id
        # The name of the RAM user who is the assigned approver. This field is returned only when the username can be queried.
        self.approver_principal_name = approver_principal_name
        # The type of the assigned approver.
        self.approver_principal_type = approver_principal_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.approver_principal_id is not None:
            result['ApproverPrincipalId'] = self.approver_principal_id

        if self.approver_principal_name is not None:
            result['ApproverPrincipalName'] = self.approver_principal_name

        if self.approver_principal_type is not None:
            result['ApproverPrincipalType'] = self.approver_principal_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ApproverPrincipalId') is not None:
            self.approver_principal_id = m.get('ApproverPrincipalId')

        if m.get('ApproverPrincipalName') is not None:
            self.approver_principal_name = m.get('ApproverPrincipalName')

        if m.get('ApproverPrincipalType') is not None:
            self.approver_principal_type = m.get('ApproverPrincipalType')

        return self

