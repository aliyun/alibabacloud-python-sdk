# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_accessanalyzer20240201 import models as main_models
from darabonba.model import DaraModel

class GetFindingRecommendationResponseBody(DaraModel):
    def __init__(
        self,
        completed_time: str = None,
        error: main_models.GetFindingRecommendationResponseBodyError = None,
        next_token: str = None,
        recommendation_type: str = None,
        recommended_steps: List[main_models.GetFindingRecommendationResponseBodyRecommendedSteps] = None,
        request_id: str = None,
        resource_arn: str = None,
        started_time: str = None,
        status: str = None,
    ):
        # The time when the recommendation was completed.
        self.completed_time = completed_time
        # The error message of the recommendation fault.
        self.error = error
        # The pagination token. This value is returned when more steps are available and can be used in the next request.
        self.next_token = next_token
        # The type of the recommendation.
        self.recommendation_type = recommendation_type
        # The list of recommended steps.
        self.recommended_steps = recommended_steps
        # The request ID.
        self.request_id = request_id
        # The ARN of the resource analyzed in the finding.
        self.resource_arn = resource_arn
        # The time when the recommendation was generated. The time is in ISO 8601 format and in UTC.
        self.started_time = started_time
        # The current status of the governance recommendation.
        self.status = status

    def validate(self):
        if self.error:
            self.error.validate()
        if self.recommended_steps:
            for v1 in self.recommended_steps:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.completed_time is not None:
            result['CompletedTime'] = self.completed_time

        if self.error is not None:
            result['Error'] = self.error.to_map()

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.recommendation_type is not None:
            result['RecommendationType'] = self.recommendation_type

        result['RecommendedSteps'] = []
        if self.recommended_steps is not None:
            for k1 in self.recommended_steps:
                result['RecommendedSteps'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.resource_arn is not None:
            result['ResourceArn'] = self.resource_arn

        if self.started_time is not None:
            result['StartedTime'] = self.started_time

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CompletedTime') is not None:
            self.completed_time = m.get('CompletedTime')

        if m.get('Error') is not None:
            temp_model = main_models.GetFindingRecommendationResponseBodyError()
            self.error = temp_model.from_map(m.get('Error'))

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('RecommendationType') is not None:
            self.recommendation_type = m.get('RecommendationType')

        self.recommended_steps = []
        if m.get('RecommendedSteps') is not None:
            for k1 in m.get('RecommendedSteps'):
                temp_model = main_models.GetFindingRecommendationResponseBodyRecommendedSteps()
                self.recommended_steps.append(temp_model.from_map(k1))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('ResourceArn') is not None:
            self.resource_arn = m.get('ResourceArn')

        if m.get('StartedTime') is not None:
            self.started_time = m.get('StartedTime')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

class GetFindingRecommendationResponseBodyRecommendedSteps(DaraModel):
    def __init__(
        self,
        over_privileged_recommended_step: main_models.GetFindingRecommendationResponseBodyRecommendedStepsOverPrivilegedRecommendedStep = None,
    ):
        # The details of the recommended step for over-privileged access.
        self.over_privileged_recommended_step = over_privileged_recommended_step

    def validate(self):
        if self.over_privileged_recommended_step:
            self.over_privileged_recommended_step.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.over_privileged_recommended_step is not None:
            result['OverPrivilegedRecommendedStep'] = self.over_privileged_recommended_step.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('OverPrivilegedRecommendedStep') is not None:
            temp_model = main_models.GetFindingRecommendationResponseBodyRecommendedStepsOverPrivilegedRecommendedStep()
            self.over_privileged_recommended_step = temp_model.from_map(m.get('OverPrivilegedRecommendedStep'))

        return self

class GetFindingRecommendationResponseBodyRecommendedStepsOverPrivilegedRecommendedStep(DaraModel):
    def __init__(
        self,
        policy_arn: str = None,
        policy_attached_scopes: List[str] = None,
        policy_update_time: str = None,
        recommended_action: str = None,
        recommended_policy_arn: str = None,
        recommended_policy_attached_scopes: List[str] = None,
    ):
        # The ARN of the currently attached policy.
        self.policy_arn = policy_arn
        # The list of authorization scopes for the current policy.
        self.policy_attached_scopes = policy_attached_scopes
        # The time when the policy was last modified. The time is in ISO 8601 format and in UTC.
        self.policy_update_time = policy_update_time
        # The recommended action. Valid values: DETACH_POLICY, ATTACH_POLICY.
        self.recommended_action = recommended_action
        # The ARN of the recommended access policy to grant.
        self.recommended_policy_arn = recommended_policy_arn
        # The list of authorization scopes for the recommended new policy.
        self.recommended_policy_attached_scopes = recommended_policy_attached_scopes

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.policy_arn is not None:
            result['PolicyArn'] = self.policy_arn

        if self.policy_attached_scopes is not None:
            result['PolicyAttachedScopes'] = self.policy_attached_scopes

        if self.policy_update_time is not None:
            result['PolicyUpdateTime'] = self.policy_update_time

        if self.recommended_action is not None:
            result['RecommendedAction'] = self.recommended_action

        if self.recommended_policy_arn is not None:
            result['RecommendedPolicyArn'] = self.recommended_policy_arn

        if self.recommended_policy_attached_scopes is not None:
            result['RecommendedPolicyAttachedScopes'] = self.recommended_policy_attached_scopes

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PolicyArn') is not None:
            self.policy_arn = m.get('PolicyArn')

        if m.get('PolicyAttachedScopes') is not None:
            self.policy_attached_scopes = m.get('PolicyAttachedScopes')

        if m.get('PolicyUpdateTime') is not None:
            self.policy_update_time = m.get('PolicyUpdateTime')

        if m.get('RecommendedAction') is not None:
            self.recommended_action = m.get('RecommendedAction')

        if m.get('RecommendedPolicyArn') is not None:
            self.recommended_policy_arn = m.get('RecommendedPolicyArn')

        if m.get('RecommendedPolicyAttachedScopes') is not None:
            self.recommended_policy_attached_scopes = m.get('RecommendedPolicyAttachedScopes')

        return self

class GetFindingRecommendationResponseBodyError(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
    ):
        # The error code.
        self.code = code
        # The error message.
        self.message = message

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.message is not None:
            result['Message'] = self.message

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        return self

