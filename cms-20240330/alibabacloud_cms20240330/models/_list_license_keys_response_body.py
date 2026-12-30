# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class ListLicenseKeysResponseBody(DaraModel):
    def __init__(
        self,
        data: List[main_models.ListLicenseKeysResponseBodyData] = None,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
    ):
        # The list of collection credential metadata in the workspace. The plaintext of the credentials is not included.
        self.data = data
        # The maximum number of results to return per page.
        self.max_results = max_results
        # The token for the next page.
        self.next_token = next_token
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.data:
            for v1 in self.data:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['data'] = []
        if self.data is not None:
            for k1 in self.data:
                result['data'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.data = []
        if m.get('data') is not None:
            for k1 in m.get('data'):
                temp_model = main_models.ListLicenseKeysResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class ListLicenseKeysResponseBodyData(DaraModel):
    def __init__(
        self,
        created_at: str = None,
        description: str = None,
        is_default: bool = None,
        key_name: str = None,
        updated_at: str = None,
    ):
        # The time when the credential was created.
        self.created_at = created_at
        # The description of the collection credential. If no description is provided, null is returned.
        self.description = description
        # Indicates whether the credential is the default collection credential.
        self.is_default = is_default
        # The name of the collection credential. The name is case-sensitive and must be 1 to 32 characters in length.
        self.key_name = key_name
        # The time when the credential was last modified.
        self.updated_at = updated_at

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.created_at is not None:
            result['createdAt'] = self.created_at

        if self.description is not None:
            result['description'] = self.description

        if self.is_default is not None:
            result['isDefault'] = self.is_default

        if self.key_name is not None:
            result['keyName'] = self.key_name

        if self.updated_at is not None:
            result['updatedAt'] = self.updated_at

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('isDefault') is not None:
            self.is_default = m.get('isDefault')

        if m.get('keyName') is not None:
            self.key_name = m.get('keyName')

        if m.get('updatedAt') is not None:
            self.updated_at = m.get('updatedAt')

        return self

