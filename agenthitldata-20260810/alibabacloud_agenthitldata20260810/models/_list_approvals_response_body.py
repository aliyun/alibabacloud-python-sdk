# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agenthitldata20260810 import models as main_models
from darabonba.model import DaraModel

class ListApprovalsResponseBody(DaraModel):
    def __init__(
        self,
        approvals: List[main_models.ListApprovalsResponseBodyApprovals] = None,
        is_truncated: bool = None,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
    ):
        # The list of approval summaries on the current page.
        self.approvals = approvals
        # Indicates whether there is a next page. Valid values:
        # - true: There is a next page. You can use the returned NextToken to continue the query.
        # - false: The last page is reached.
        self.is_truncated = is_truncated
        # The maximum number of approvals returned per page in the current query.
        self.max_results = max_results
        # The pagination token for the next page. If IsTruncated is true, pass this value as is in the next ListApprovals request. The last page does not have a pagination token. The example is desensitized.
        self.next_token = next_token
        # The ID of the API request, which is used to correlate requests and troubleshoot issues.
        self.request_id = request_id

    def validate(self):
        if self.approvals:
            for v1 in self.approvals:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Approvals'] = []
        if self.approvals is not None:
            for k1 in self.approvals:
                result['Approvals'].append(k1.to_map() if k1 else None)

        if self.is_truncated is not None:
            result['IsTruncated'] = self.is_truncated

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.approvals = []
        if m.get('Approvals') is not None:
            for k1 in m.get('Approvals'):
                temp_model = main_models.ListApprovalsResponseBodyApprovals()
                self.approvals.append(temp_model.from_map(k1))

        if m.get('IsTruncated') is not None:
            self.is_truncated = m.get('IsTruncated')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class ListApprovalsResponseBodyApprovals(DaraModel):
    def __init__(
        self,
        agent_scene: str = None,
        approval_req_id: str = None,
        client_agent_name: str = None,
        created_at: str = None,
        expired_at: str = None,
        region_id: str = None,
        requester_principal_id: str = None,
        requester_principal_type: str = None,
        risk_summary: str = None,
        server_agent_name: str = None,
        status: str = None,
        title: str = None,
    ):
        # The execution scenario of the agent.
        # - Chat
        # - ScheduledTask
        self.agent_scene = agent_scene
        # The approval ID. Use this ID to query approval details or process the approval.
        self.approval_req_id = approval_req_id
        # The name of the client agent that initiated the operation.
        self.client_agent_name = client_agent_name
        # The creation time of the approval. Approvals created in a region use UTC time. The Z in the example indicates UTC.
        self.created_at = created_at
        # The expiration time of the approval. Approvals created in a region use UTC time. The Z in the example indicates UTC.
        self.expired_at = expired_at
        # The ID of the Alibaba Cloud region to which the approval belongs.
        self.region_id = region_id
        # The identifier of the principal that initiated the approval. This identifier is used together with RequesterPrincipalType to identify the initiator.
        self.requester_principal_id = requester_principal_id
        # The type of the principal that initiated the approval. Valid values:
        # - sub: A RAM user.
        # - customer: An Alibaba Cloud account.
        # - AssumedRoleUser: A session principal that assumes a RAM role.
        self.requester_principal_type = requester_principal_type
        # The risk summary of the operation plan, which outlines the actions in the plan and the actions that require approval.
        self.risk_summary = risk_summary
        # The name of the server agent involved in the operation.
        self.server_agent_name = server_agent_name
        # The current status of the approval. Valid values:
        # - PENDING: The approval is pending.
        # - APPROVED: The approval has been approved.
        # - REJECTED: The approval has been rejected.
        # - RECALLED: The approval has been recalled.
        # - EXPIRED: The approval has expired.
        self.status = status
        # The title of the approval, which summarizes the operation plan submitted for approval.
        self.title = title

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_scene is not None:
            result['AgentScene'] = self.agent_scene

        if self.approval_req_id is not None:
            result['ApprovalReqId'] = self.approval_req_id

        if self.client_agent_name is not None:
            result['ClientAgentName'] = self.client_agent_name

        if self.created_at is not None:
            result['CreatedAt'] = self.created_at

        if self.expired_at is not None:
            result['ExpiredAt'] = self.expired_at

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.requester_principal_id is not None:
            result['RequesterPrincipalId'] = self.requester_principal_id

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
        if m.get('AgentScene') is not None:
            self.agent_scene = m.get('AgentScene')

        if m.get('ApprovalReqId') is not None:
            self.approval_req_id = m.get('ApprovalReqId')

        if m.get('ClientAgentName') is not None:
            self.client_agent_name = m.get('ClientAgentName')

        if m.get('CreatedAt') is not None:
            self.created_at = m.get('CreatedAt')

        if m.get('ExpiredAt') is not None:
            self.expired_at = m.get('ExpiredAt')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('RequesterPrincipalId') is not None:
            self.requester_principal_id = m.get('RequesterPrincipalId')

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

