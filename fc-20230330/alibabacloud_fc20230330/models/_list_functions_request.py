# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_fc20230330 import models as main_models
from darabonba.model import DaraModel

class ListFunctionsRequest(DaraModel):
    def __init__(
        self,
        description: str = None,
        fc_version: str = None,
        function_name: str = None,
        gpu_type: str = None,
        limit: int = None,
        next_token: str = None,
        prefix: str = None,
        resource_group_id: str = None,
        runtime: str = None,
        tags: List[main_models.Tag] = None,
    ):
        # The function descriptions used for filtering.
        self.description = description
        # The version to which the function belongs. Valid values:
        # - v3: Lists only Function Compute 3.0 functions.
        # - v2: Lists only Function Compute 2.0 functions.
        # 
        # If you leave this parameter empty, both Function Compute 3.0 and Function Compute 2.0 functions are listed.
        self.fc_version = fc_version
        # The name of the function.
        self.function_name = function_name
        # The GPU types of the functions used for filtering.
        self.gpu_type = gpu_type
        # The number of functions to return. Minimum value: 1. Maximum value: 100.
        self.limit = limit
        # The pagination token.
        self.next_token = next_token
        # The prefix of the function name.
        self.prefix = prefix
        # The ID of the resource group.
        self.resource_group_id = resource_group_id
        # The function runtimes used for filtering.
        self.runtime = runtime
        # The function tags used for filtering.
        self.tags = tags

    def validate(self):
        if self.tags:
            for v1 in self.tags:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['description'] = self.description

        if self.fc_version is not None:
            result['fcVersion'] = self.fc_version

        if self.function_name is not None:
            result['functionName'] = self.function_name

        if self.gpu_type is not None:
            result['gpuType'] = self.gpu_type

        if self.limit is not None:
            result['limit'] = self.limit

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.prefix is not None:
            result['prefix'] = self.prefix

        if self.resource_group_id is not None:
            result['resourceGroupId'] = self.resource_group_id

        if self.runtime is not None:
            result['runtime'] = self.runtime

        result['tags'] = []
        if self.tags is not None:
            for k1 in self.tags:
                result['tags'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('fcVersion') is not None:
            self.fc_version = m.get('fcVersion')

        if m.get('functionName') is not None:
            self.function_name = m.get('functionName')

        if m.get('gpuType') is not None:
            self.gpu_type = m.get('gpuType')

        if m.get('limit') is not None:
            self.limit = m.get('limit')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('prefix') is not None:
            self.prefix = m.get('prefix')

        if m.get('resourceGroupId') is not None:
            self.resource_group_id = m.get('resourceGroupId')

        if m.get('runtime') is not None:
            self.runtime = m.get('runtime')

        self.tags = []
        if m.get('tags') is not None:
            for k1 in m.get('tags'):
                temp_model = main_models.Tag()
                self.tags.append(temp_model.from_map(k1))

        return self

