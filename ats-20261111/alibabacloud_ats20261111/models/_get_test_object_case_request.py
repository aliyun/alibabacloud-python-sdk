# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_ats20261111 import models as main_models
from darabonba.model import DaraModel

class GetTestObjectCaseRequest(DaraModel):
    def __init__(
        self,
        case_id: int = None,
        case_version: int = None,
        content_digest: str = None,
        test_object_ref: main_models.GetTestObjectCaseRequestTestObjectRef = None,
        workspace_id: str = None,
    ):
        # 对象管理用例的数值 ID。
        # 
        # This parameter is required.
        self.case_id = case_id
        # 不可变用例版本号。
        # 
        # This parameter is required.
        self.case_version = case_version
        # 该用例版本的 SHA-256 内容摘要。
        self.content_digest = content_digest
        # ListTestObjects 或 GetTestObject 返回的 current_object 引用。
        # 
        # This parameter is required.
        self.test_object_ref = test_object_ref
        # 已授权工作空间 UUID。
        # 
        # This parameter is required.
        self.workspace_id = workspace_id

    def validate(self):
        if self.test_object_ref:
            self.test_object_ref.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.case_id is not None:
            result['CaseId'] = self.case_id

        if self.case_version is not None:
            result['CaseVersion'] = self.case_version

        if self.content_digest is not None:
            result['ContentDigest'] = self.content_digest

        if self.test_object_ref is not None:
            result['TestObjectRef'] = self.test_object_ref.to_map()

        if self.workspace_id is not None:
            result['WorkspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CaseId') is not None:
            self.case_id = m.get('CaseId')

        if m.get('CaseVersion') is not None:
            self.case_version = m.get('CaseVersion')

        if m.get('ContentDigest') is not None:
            self.content_digest = m.get('ContentDigest')

        if m.get('TestObjectRef') is not None:
            temp_model = main_models.GetTestObjectCaseRequestTestObjectRef()
            self.test_object_ref = temp_model.from_map(m.get('TestObjectRef'))

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

class GetTestObjectCaseRequestTestObjectRef(DaraModel):
    def __init__(
        self,
        digest: str = None,
        id: str = None,
        object_type: str = None,
        ref_type: str = None,
        revision: int = None,
    ):
        self.digest = digest
        # This parameter is required.
        self.id = id
        # This parameter is required.
        self.object_type = object_type
        # This parameter is required.
        self.ref_type = ref_type
        self.revision = revision

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.digest is not None:
            result['Digest'] = self.digest

        if self.id is not None:
            result['Id'] = self.id

        if self.object_type is not None:
            result['ObjectType'] = self.object_type

        if self.ref_type is not None:
            result['RefType'] = self.ref_type

        if self.revision is not None:
            result['Revision'] = self.revision

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Digest') is not None:
            self.digest = m.get('Digest')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('ObjectType') is not None:
            self.object_type = m.get('ObjectType')

        if m.get('RefType') is not None:
            self.ref_type = m.get('RefType')

        if m.get('Revision') is not None:
            self.revision = m.get('Revision')

        return self

