# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dlfnext20250310 import models as main_models
from darabonba.model import DaraModel

class CleanRoomAnalysis(DaraModel):
    def __init__(
        self,
        analysis_id: str = None,
        approval_status: str = None,
        clean_room_id: str = None,
        content: str = None,
        content_sha_256: str = None,
        created_at: int = None,
        created_by: str = None,
        latest_revision: int = None,
        name: str = None,
        outputs: List[main_models.CleanRoomAnalysisOutput] = None,
        parameters: List[main_models.CleanRoomAnalysisParameter] = None,
        referenced_assets: List[str] = None,
        reviews: List[main_models.CleanRoomReview] = None,
        runner_alias: str = None,
        runtime_type: str = None,
        type: str = None,
        updated_at: int = None,
        updated_by: str = None,
        uploader_alias: str = None,
    ):
        # 分析唯一标识，由服务端生成，格式为 cra- 加 UUID。
        self.analysis_id = analysis_id
        # 最新版本的审批状态，取值：PENDING_REVIEW（待审批）、APPROVED（已批准）、REJECTED（已拒绝）、SUPERSEDED（已被新版本取代）。
        self.approval_status = approval_status
        # 分析所属 Clean Room 的 ID。
        self.clean_room_id = clean_room_id
        # 最新版本的分析代码内容（敏感字段），仅 GetCleanRoomAnalysis 返回。
        self.content = content
        # 最新版本分析代码内容的 64 位小写十六进制 SHA-256 校验值。
        self.content_sha_256 = content_sha_256
        # 分析创建时间，Unix 毫秒时间戳。
        self.created_at = created_at
        # 创建该分析的调用方主体 ARN。
        self.created_by = created_by
        # 当前最新修订版本号，从 1 开始递增，最多 10 个版本。
        self.latest_revision = latest_revision
        # 分析名称，在同一 Clean Room 内唯一，匹配 [A-Za-z][A-Za-z0-9_]{0,127}。
        self.name = name
        # 最新版本声明的输出表定义，SQL 分析必须且仅声明 1 张输出表。
        self.outputs = outputs
        # 最新版本声明的可传入运行时参数定义，最多 50 个。
        self.parameters = parameters
        # 最新版本代码读取的资产列表，每项格式为 <参与方别名>.<资产别名>。
        self.referenced_assets = referenced_assets
        # 最新版本收到的各参与方审批记录列表，仅 GetCleanRoomAnalysis 返回。
        self.reviews = reviews
        # 最新版本允许发起运行的唯一参与方别名。
        self.runner_alias = runner_alias
        # 最新版本指定的计算运行时类型，当前取值：MANAGED_SANDBOX。
        self.runtime_type = runtime_type
        # 分析语言类型，当前取值：SQL。
        self.type = type
        # 分析最近一次更新时间，Unix 毫秒时间戳。
        self.updated_at = updated_at
        # 最近一次更新该分析的调用方主体 ARN。
        self.updated_by = updated_by
        # 创建该分析的参与方别名。
        self.uploader_alias = uploader_alias

    def validate(self):
        if self.outputs:
            for v1 in self.outputs:
                 if v1:
                    v1.validate()
        if self.parameters:
            for v1 in self.parameters:
                 if v1:
                    v1.validate()
        if self.reviews:
            for v1 in self.reviews:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.analysis_id is not None:
            result['analysisId'] = self.analysis_id

        if self.approval_status is not None:
            result['approvalStatus'] = self.approval_status

        if self.clean_room_id is not None:
            result['cleanRoomId'] = self.clean_room_id

        if self.content is not None:
            result['content'] = self.content

        if self.content_sha_256 is not None:
            result['contentSha256'] = self.content_sha_256

        if self.created_at is not None:
            result['createdAt'] = self.created_at

        if self.created_by is not None:
            result['createdBy'] = self.created_by

        if self.latest_revision is not None:
            result['latestRevision'] = self.latest_revision

        if self.name is not None:
            result['name'] = self.name

        result['outputs'] = []
        if self.outputs is not None:
            for k1 in self.outputs:
                result['outputs'].append(k1.to_map() if k1 else None)

        result['parameters'] = []
        if self.parameters is not None:
            for k1 in self.parameters:
                result['parameters'].append(k1.to_map() if k1 else None)

        if self.referenced_assets is not None:
            result['referencedAssets'] = self.referenced_assets

        result['reviews'] = []
        if self.reviews is not None:
            for k1 in self.reviews:
                result['reviews'].append(k1.to_map() if k1 else None)

        if self.runner_alias is not None:
            result['runnerAlias'] = self.runner_alias

        if self.runtime_type is not None:
            result['runtimeType'] = self.runtime_type

        if self.type is not None:
            result['type'] = self.type

        if self.updated_at is not None:
            result['updatedAt'] = self.updated_at

        if self.updated_by is not None:
            result['updatedBy'] = self.updated_by

        if self.uploader_alias is not None:
            result['uploaderAlias'] = self.uploader_alias

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('analysisId') is not None:
            self.analysis_id = m.get('analysisId')

        if m.get('approvalStatus') is not None:
            self.approval_status = m.get('approvalStatus')

        if m.get('cleanRoomId') is not None:
            self.clean_room_id = m.get('cleanRoomId')

        if m.get('content') is not None:
            self.content = m.get('content')

        if m.get('contentSha256') is not None:
            self.content_sha_256 = m.get('contentSha256')

        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')

        if m.get('createdBy') is not None:
            self.created_by = m.get('createdBy')

        if m.get('latestRevision') is not None:
            self.latest_revision = m.get('latestRevision')

        if m.get('name') is not None:
            self.name = m.get('name')

        self.outputs = []
        if m.get('outputs') is not None:
            for k1 in m.get('outputs'):
                temp_model = main_models.CleanRoomAnalysisOutput()
                self.outputs.append(temp_model.from_map(k1))

        self.parameters = []
        if m.get('parameters') is not None:
            for k1 in m.get('parameters'):
                temp_model = main_models.CleanRoomAnalysisParameter()
                self.parameters.append(temp_model.from_map(k1))

        if m.get('referencedAssets') is not None:
            self.referenced_assets = m.get('referencedAssets')

        self.reviews = []
        if m.get('reviews') is not None:
            for k1 in m.get('reviews'):
                temp_model = main_models.CleanRoomReview()
                self.reviews.append(temp_model.from_map(k1))

        if m.get('runnerAlias') is not None:
            self.runner_alias = m.get('runnerAlias')

        if m.get('runtimeType') is not None:
            self.runtime_type = m.get('runtimeType')

        if m.get('type') is not None:
            self.type = m.get('type')

        if m.get('updatedAt') is not None:
            self.updated_at = m.get('updatedAt')

        if m.get('updatedBy') is not None:
            self.updated_by = m.get('updatedBy')

        if m.get('uploaderAlias') is not None:
            self.uploader_alias = m.get('uploaderAlias')

        return self

