# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ats20261111 import models as main_models
from darabonba.model import DaraModel

class ListFeatureDesignCasesResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListFeatureDesignCasesResponseBodyData = None,
        request_id: str = None,
    ):
        # This parameter is required.
        self.data = data
        # This parameter is required.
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
            result['Data'] = self.data.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            temp_model = main_models.ListFeatureDesignCasesResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class ListFeatureDesignCasesResponseBodyData(DaraModel):
    def __init__(
        self,
        has_more: bool = None,
        items: List[main_models.ListFeatureDesignCasesResponseBodyDataItems] = None,
        max_results: int = None,
        next_token: str = None,
    ):
        # This parameter is required.
        self.has_more = has_more
        # This parameter is required.
        self.items = items
        # 本页最多返回的条数，默认 20。
        # 
        # This parameter is required.
        self.max_results = max_results
        # 同一 Action 和筛选条件下上一页返回的游标。
        self.next_token = next_token

    def validate(self):
        if self.items:
            for v1 in self.items:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.has_more is not None:
            result['HasMore'] = self.has_more

        result['Items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['Items'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('HasMore') is not None:
            self.has_more = m.get('HasMore')

        self.items = []
        if m.get('Items') is not None:
            for k1 in m.get('Items'):
                temp_model = main_models.ListFeatureDesignCasesResponseBodyDataItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        return self

class ListFeatureDesignCasesResponseBodyDataItems(DaraModel):
    def __init__(
        self,
        case_ref: main_models.ListFeatureDesignCasesResponseBodyDataItemsCaseRef = None,
        enabled: bool = None,
        feature_id: str = None,
        name: str = None,
        priority: str = None,
        relation_source: str = None,
        type: str = None,
    ):
        # 该固定用例版本的已验证引用。
        # 
        # This parameter is required.
        self.case_ref = case_ref
        # This parameter is required.
        self.enabled = enabled
        # 功能目录中的真实功能 UUID。
        # 
        # This parameter is required.
        self.feature_id = feature_id
        # This parameter is required.
        self.name = name
        # This parameter is required.
        self.priority = priority
        # 用例版本与功能的显式关联来源。
        # 
        # This parameter is required.
        self.relation_source = relation_source
        # This parameter is required.
        self.type = type

    def validate(self):
        if self.case_ref:
            self.case_ref.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.case_ref is not None:
            result['CaseRef'] = self.case_ref.to_map()

        if self.enabled is not None:
            result['Enabled'] = self.enabled

        if self.feature_id is not None:
            result['FeatureId'] = self.feature_id

        if self.name is not None:
            result['Name'] = self.name

        if self.priority is not None:
            result['Priority'] = self.priority

        if self.relation_source is not None:
            result['RelationSource'] = self.relation_source

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CaseRef') is not None:
            temp_model = main_models.ListFeatureDesignCasesResponseBodyDataItemsCaseRef()
            self.case_ref = temp_model.from_map(m.get('CaseRef'))

        if m.get('Enabled') is not None:
            self.enabled = m.get('Enabled')

        if m.get('FeatureId') is not None:
            self.feature_id = m.get('FeatureId')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Priority') is not None:
            self.priority = m.get('Priority')

        if m.get('RelationSource') is not None:
            self.relation_source = m.get('RelationSource')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class ListFeatureDesignCasesResponseBodyDataItemsCaseRef(DaraModel):
    def __init__(
        self,
        case_id: int = None,
        case_version: int = None,
        content_digest: str = None,
        git_commit: str = None,
        git_path: str = None,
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
        # 
        # This parameter is required.
        self.content_digest = content_digest
        # 保存用例正文的固定 Git 提交。
        # 
        # This parameter is required.
        self.git_commit = git_commit
        # This parameter is required.
        self.git_path = git_path
        # 已授权工作空间 UUID。
        # 
        # This parameter is required.
        self.workspace_id = workspace_id

    def validate(self):
        pass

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

        if self.git_commit is not None:
            result['GitCommit'] = self.git_commit

        if self.git_path is not None:
            result['GitPath'] = self.git_path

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

        if m.get('GitCommit') is not None:
            self.git_commit = m.get('GitCommit')

        if m.get('GitPath') is not None:
            self.git_path = m.get('GitPath')

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

