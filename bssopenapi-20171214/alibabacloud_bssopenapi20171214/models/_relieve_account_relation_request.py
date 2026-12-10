# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class RelieveAccountRelationRequest(DaraModel):
    def __init__(
        self,
        child_user_id: int = None,
        parent_user_id: int = None,
        relation_id: int = None,
        relation_type: str = None,
        request_id: str = None,
    ):
        # The Alibaba Cloud UID of the linked account. You must specify either the combination of parentUserId, childUserId, and RelationType, or relationId.
        self.child_user_id = child_user_id
        # The Alibaba Cloud UID of the main account. You must specify either the combination of parentUserId, childUserId, and RelationType, or relationId.
        self.parent_user_id = parent_user_id
        # The account association ID. You must specify either the combination of parentUserId, childUserId, and RelationType, or relationId.
        self.relation_id = relation_id
        # The relationship type. Currently, only enterprise_group is supported.
        self.relation_type = relation_type
        # The unique identifier of the request, which is used to trace and troubleshoot issues.
        # 
        # This parameter is required.
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.child_user_id is not None:
            result['ChildUserId'] = self.child_user_id

        if self.parent_user_id is not None:
            result['ParentUserId'] = self.parent_user_id

        if self.relation_id is not None:
            result['RelationId'] = self.relation_id

        if self.relation_type is not None:
            result['RelationType'] = self.relation_type

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ChildUserId') is not None:
            self.child_user_id = m.get('ChildUserId')

        if m.get('ParentUserId') is not None:
            self.parent_user_id = m.get('ParentUserId')

        if m.get('RelationId') is not None:
            self.relation_id = m.get('RelationId')

        if m.get('RelationType') is not None:
            self.relation_type = m.get('RelationType')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

