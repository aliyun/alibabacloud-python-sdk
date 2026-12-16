# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_aligenieoauth2_1_0 import models as main_models
from darabonba.model import DaraModel

class GetUserBasicInfoResponseBody(DaraModel):
    def __init__(
        self,
        avatar_url: str = None,
        nickname: str = None,
        open_id: str = None,
        request_id: str = None,
        union_ids: List[main_models.GetUserBasicInfoResponseBodyUnionIds] = None,
    ):
        # Profile picture URL
        self.avatar_url = avatar_url
        # User nickname
        self.nickname = nickname
        # User open ID
        self.open_id = open_id
        # Request ID
        self.request_id = request_id
        # List of user union IDs
        self.union_ids = union_ids

    def validate(self):
        if self.union_ids:
            for v1 in self.union_ids:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.avatar_url is not None:
            result['AvatarUrl'] = self.avatar_url

        if self.nickname is not None:
            result['Nickname'] = self.nickname

        if self.open_id is not None:
            result['OpenId'] = self.open_id

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        result['UnionIds'] = []
        if self.union_ids is not None:
            for k1 in self.union_ids:
                result['UnionIds'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AvatarUrl') is not None:
            self.avatar_url = m.get('AvatarUrl')

        if m.get('Nickname') is not None:
            self.nickname = m.get('Nickname')

        if m.get('OpenId') is not None:
            self.open_id = m.get('OpenId')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        self.union_ids = []
        if m.get('UnionIds') is not None:
            for k1 in m.get('UnionIds'):
                temp_model = main_models.GetUserBasicInfoResponseBodyUnionIds()
                self.union_ids.append(temp_model.from_map(k1))

        return self

class GetUserBasicInfoResponseBodyUnionIds(DaraModel):
    def __init__(
        self,
        organization_id: str = None,
        union_id: str = None,
    ):
        # Organization ID
        self.organization_id = organization_id
        # union ID
        self.union_id = union_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.organization_id is not None:
            result['OrganizationId'] = self.organization_id

        if self.union_id is not None:
            result['UnionId'] = self.union_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('OrganizationId') is not None:
            self.organization_id = m.get('OrganizationId')

        if m.get('UnionId') is not None:
            self.union_id = m.get('UnionId')

        return self

