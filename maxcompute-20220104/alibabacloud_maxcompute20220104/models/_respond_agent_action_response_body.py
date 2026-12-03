# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class RespondAgentActionResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.RespondAgentActionResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The response result.
        self.data = data
        # The error code. This field is not returned if the call is successful. If the call fails, a specific error code is returned to help locate the cause of the error.
        self.error_code = error_code
        # The error message. This field is not returned if the call is successful. If the call fails, a human-readable error description is returned.
        self.error_msg = error_msg
        # The business status code. This field is not returned if the call is successful. If the call fails, the corresponding HTTP error code is returned, such as 400, 403, 404, or 500.
        self.http_code = http_code
        # The request ID, which uniquely identifies the request and can be used for troubleshooting and log correlation.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.error_code is not None:
            result['errorCode'] = self.error_code

        if self.error_msg is not None:
            result['errorMsg'] = self.error_msg

        if self.http_code is not None:
            result['httpCode'] = self.http_code

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = main_models.RespondAgentActionResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')

        if m.get('errorMsg') is not None:
            self.error_msg = m.get('errorMsg')

        if m.get('httpCode') is not None:
            self.http_code = m.get('httpCode')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class RespondAgentActionResponseBodyData(DaraModel):
    def __init__(
        self,
        action_id: str = None,
        approval_kind: str = None,
        conversation_id: str = None,
        decision: str = None,
        response: main_models.RespondAgentActionResponseBodyDataResponse = None,
        run_id: str = None,
        success: bool = None,
    ):
        # The ID of the responded action.
        self.action_id = action_id
        # The action category. Valid values: exec, plugin, and question.
        self.approval_kind = approval_kind
        # The conversation ID.
        self.conversation_id = conversation_id
        # The effective decision. For approval actions, the value is allow-once or deny. For question actions, the value is resolved.
        self.decision = decision
        # The detailed result of the action processing. If the response fails, this field contains the failure reason. Examples include empty_answer (no answer is provided for a question action) and unsupported_decision (the approval decision is not accepted, and allowedDecisions is returned to list the valid values).
        self.response = response
        # The agent run ID to which the action belongs. If no run is associated, an empty string is returned.
        self.run_id = run_id
        # Indicates whether the action was successfully responded to.
        self.success = success

    def validate(self):
        if self.response:
            self.response.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.action_id is not None:
            result['actionId'] = self.action_id

        if self.approval_kind is not None:
            result['approvalKind'] = self.approval_kind

        if self.conversation_id is not None:
            result['conversationId'] = self.conversation_id

        if self.decision is not None:
            result['decision'] = self.decision

        if self.response is not None:
            result['response'] = self.response.to_map()

        if self.run_id is not None:
            result['runId'] = self.run_id

        if self.success is not None:
            result['success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('actionId') is not None:
            self.action_id = m.get('actionId')

        if m.get('approvalKind') is not None:
            self.approval_kind = m.get('approvalKind')

        if m.get('conversationId') is not None:
            self.conversation_id = m.get('conversationId')

        if m.get('decision') is not None:
            self.decision = m.get('decision')

        if m.get('response') is not None:
            temp_model = main_models.RespondAgentActionResponseBodyDataResponse()
            self.response = temp_model.from_map(m.get('response'))

        if m.get('runId') is not None:
            self.run_id = m.get('runId')

        if m.get('success') is not None:
            self.success = m.get('success')

        return self

class RespondAgentActionResponseBodyDataResponse(DaraModel):
    def __init__(
        self,
        id: str = None,
        reason: str = None,
        status: str = None,
    ):
        # The action ID.
        self.id = id
        # The failure reason. For example, empty_answer indicates that no option or text answer was provided for a question action, and unsupported_decision indicates that the approval decision is not within the accepted range.
        self.reason = reason
        # The action processing status, such as resolved.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.id is not None:
            result['id'] = self.id

        if self.reason is not None:
            result['reason'] = self.reason

        if self.status is not None:
            result['status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('reason') is not None:
            self.reason = m.get('reason')

        if m.get('status') is not None:
            self.status = m.get('status')

        return self

