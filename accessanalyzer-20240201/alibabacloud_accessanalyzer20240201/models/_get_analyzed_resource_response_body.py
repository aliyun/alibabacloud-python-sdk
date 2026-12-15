# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_accessanalyzer20240201 import models as main_models
from darabonba.model import DaraModel

class GetAnalyzedResourceResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        resource: main_models.GetAnalyzedResourceResponseBodyResource = None,
    ):
        # The request ID.
        self.request_id = request_id
        # The details of the analyzed resource.
        self.resource = resource

    def validate(self):
        if self.resource:
            self.resource.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.resource is not None:
            result['Resource'] = self.resource.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Resource') is not None:
            temp_model = main_models.GetAnalyzedResourceResponseBodyResource()
            self.resource = temp_model.from_map(m.get('Resource'))

        return self

class GetAnalyzedResourceResponseBodyResource(DaraModel):
    def __init__(
        self,
        actions: List[str] = None,
        analyzed_time: str = None,
        created_time: str = None,
        error: str = None,
        is_public: bool = None,
        resource_arn: str = None,
        resource_owner_account: str = None,
        resource_type: str = None,
        source_types: List[str] = None,
        status: str = None,
        updated_time: str = None,
    ):
        # The list of actions that external principals are allowed to perform on the resource. This parameter is returned only when an external access finding exists for the resource.
        self.actions = actions
        # The time when the resource was last analyzed. The time is in ISO 8601 format in UTC.
        self.analyzed_time = analyzed_time
        # The time when the finding for the resource was created. The time is in ISO 8601 format in UTC.
        self.created_time = created_time
        # The reason for the analysis error, if an error occurred during analysis.
        self.error = error
        # Indicates whether all external access is allowed.
        self.is_public = is_public
        # The resource ARN.
        self.resource_arn = resource_arn
        # The ID of the account that owns the resource.
        self.resource_owner_account = resource_owner_account
        # The resource type.
        self.resource_type = resource_type
        # The exposure paths. This parameter has a value only when the resource type is OSS Bucket.
        self.source_types = source_types
        # The current status of the finding generated from the analyzed resource.
        self.status = status
        # The time when the finding for the resource was updated. The time is in ISO 8601 format in UTC.
        self.updated_time = updated_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.actions is not None:
            result['Actions'] = self.actions

        if self.analyzed_time is not None:
            result['AnalyzedTime'] = self.analyzed_time

        if self.created_time is not None:
            result['CreatedTime'] = self.created_time

        if self.error is not None:
            result['Error'] = self.error

        if self.is_public is not None:
            result['IsPublic'] = self.is_public

        if self.resource_arn is not None:
            result['ResourceArn'] = self.resource_arn

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_type is not None:
            result['ResourceType'] = self.resource_type

        if self.source_types is not None:
            result['SourceTypes'] = self.source_types

        if self.status is not None:
            result['Status'] = self.status

        if self.updated_time is not None:
            result['UpdatedTime'] = self.updated_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Actions') is not None:
            self.actions = m.get('Actions')

        if m.get('AnalyzedTime') is not None:
            self.analyzed_time = m.get('AnalyzedTime')

        if m.get('CreatedTime') is not None:
            self.created_time = m.get('CreatedTime')

        if m.get('Error') is not None:
            self.error = m.get('Error')

        if m.get('IsPublic') is not None:
            self.is_public = m.get('IsPublic')

        if m.get('ResourceArn') is not None:
            self.resource_arn = m.get('ResourceArn')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceType') is not None:
            self.resource_type = m.get('ResourceType')

        if m.get('SourceTypes') is not None:
            self.source_types = m.get('SourceTypes')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('UpdatedTime') is not None:
            self.updated_time = m.get('UpdatedTime')

        return self

