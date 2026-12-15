# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ValidatePolicyRequest(DaraModel):
    def __init__(
        self,
        max_results: int = None,
        next_token: str = None,
        policy_document: str = None,
        policy_type: str = None,
        validate_policy_resource_type: str = None,
    ):
        # The maximum number of validation results to return in a single request.
        self.max_results = max_results
        # The pagination token. Leave this parameter empty for the first request. For subsequent requests, use the NextToken value returned in the previous response.
        self.next_token = next_token
        # The content of the access policy to validate. The maximum length is 61,440 characters.
        # 
        # This parameter is required.
        self.policy_document = policy_document
        # The policy type.
        # 
        # This parameter is required.
        self.policy_type = policy_type
        # The resource type. This parameter can be specified only when PolicyType is set to ResourceBasedPolicy. This parameter is used for more precise resource policy validation.
        self.validate_policy_resource_type = validate_policy_resource_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.policy_document is not None:
            result['PolicyDocument'] = self.policy_document

        if self.policy_type is not None:
            result['PolicyType'] = self.policy_type

        if self.validate_policy_resource_type is not None:
            result['ValidatePolicyResourceType'] = self.validate_policy_resource_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('PolicyDocument') is not None:
            self.policy_document = m.get('PolicyDocument')

        if m.get('PolicyType') is not None:
            self.policy_type = m.get('PolicyType')

        if m.get('ValidatePolicyResourceType') is not None:
            self.validate_policy_resource_type = m.get('ValidatePolicyResourceType')

        return self

