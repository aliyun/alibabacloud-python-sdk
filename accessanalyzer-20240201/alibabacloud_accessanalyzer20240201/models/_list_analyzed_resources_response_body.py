# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_accessanalyzer20240201 import models as main_models
from darabonba.model import DaraModel

class ListAnalyzedResourcesResponseBody(DaraModel):
    def __init__(
        self,
        analyzed_resources: List[main_models.ListAnalyzedResourcesResponseBodyAnalyzedResources] = None,
        next_token: str = None,
        request_id: str = None,
    ):
        # The list of analyzed resources.
        self.analyzed_resources = analyzed_resources
        # The pagination token.
        self.next_token = next_token
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.analyzed_resources:
            for v1 in self.analyzed_resources:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['AnalyzedResources'] = []
        if self.analyzed_resources is not None:
            for k1 in self.analyzed_resources:
                result['AnalyzedResources'].append(k1.to_map() if k1 else None)

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.analyzed_resources = []
        if m.get('AnalyzedResources') is not None:
            for k1 in m.get('AnalyzedResources'):
                temp_model = main_models.ListAnalyzedResourcesResponseBodyAnalyzedResources()
                self.analyzed_resources.append(temp_model.from_map(k1))

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class ListAnalyzedResourcesResponseBodyAnalyzedResources(DaraModel):
    def __init__(
        self,
        resource_arn: str = None,
        resource_owner_account: str = None,
        resource_type: str = None,
    ):
        # The resource ARN.
        self.resource_arn = resource_arn
        # The ID of the account that owns the resource.
        self.resource_owner_account = resource_owner_account
        # The resource type.
        self.resource_type = resource_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.resource_arn is not None:
            result['ResourceArn'] = self.resource_arn

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_type is not None:
            result['ResourceType'] = self.resource_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ResourceArn') is not None:
            self.resource_arn = m.get('ResourceArn')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceType') is not None:
            self.resource_type = m.get('ResourceType')

        return self

