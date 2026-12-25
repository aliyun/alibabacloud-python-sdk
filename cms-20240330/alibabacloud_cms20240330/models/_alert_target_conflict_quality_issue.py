# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AlertTargetConflictQualityIssue(DaraModel):
    def __init__(
        self,
        candidate_ref: str = None,
        field_ref: str = None,
        identifier: str = None,
        issue_code: str = None,
        issue_key: str = None,
        message: str = None,
        name: str = None,
        object_key: str = None,
        object_type: str = None,
        observed_at: str = None,
        origin_kind: str = None,
        source: str = None,
    ):
        # 发生配置质量问题的安全候选引用。
        self.candidate_ref = candidate_ref
        # 关联字段的安全不透明引用，可为空。
        self.field_ref = field_ref
        # 新检测原样保存并返回业务标识，不脱敏。
        self.identifier = identifier
        # 安全配置质量规则码，不包含原始配置或解析异常。
        self.issue_code = issue_code
        # 绑定当前版本的不透明质量提示键。
        self.issue_key = issue_key
        # 安全通用说明，不包含 URL、动态敏感键、凭证或原始配置。
        self.message = message
        # 新检测原样保存并返回对象名称，不脱敏；按纯文本展示。
        self.name = name
        # 关联目标身份的不透明键，不证明本对象同时有内容冲突。
        self.object_key = object_key
        # CONTACT、CONTACT_GROUP、ALERT_ROBOT 或 WEBHOOK。
        self.object_type = object_type
        # ISO 8601 格式，包含时区；生成本提示的完整观察时间。
        self.observed_at = observed_at
        # 区分独立对象和联系人派生产物的安全原点类型。
        self.origin_kind = origin_kind
        # 本轮读取的 CMS/ARMS 来源或其派生产物；不驱动 OBS-only 质量扫描。
        self.source = source

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.candidate_ref is not None:
            result['candidateRef'] = self.candidate_ref

        if self.field_ref is not None:
            result['fieldRef'] = self.field_ref

        if self.identifier is not None:
            result['identifier'] = self.identifier

        if self.issue_code is not None:
            result['issueCode'] = self.issue_code

        if self.issue_key is not None:
            result['issueKey'] = self.issue_key

        if self.message is not None:
            result['message'] = self.message

        if self.name is not None:
            result['name'] = self.name

        if self.object_key is not None:
            result['objectKey'] = self.object_key

        if self.object_type is not None:
            result['objectType'] = self.object_type

        if self.observed_at is not None:
            result['observedAt'] = self.observed_at

        if self.origin_kind is not None:
            result['originKind'] = self.origin_kind

        if self.source is not None:
            result['source'] = self.source

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('candidateRef') is not None:
            self.candidate_ref = m.get('candidateRef')

        if m.get('fieldRef') is not None:
            self.field_ref = m.get('fieldRef')

        if m.get('identifier') is not None:
            self.identifier = m.get('identifier')

        if m.get('issueCode') is not None:
            self.issue_code = m.get('issueCode')

        if m.get('issueKey') is not None:
            self.issue_key = m.get('issueKey')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('objectKey') is not None:
            self.object_key = m.get('objectKey')

        if m.get('objectType') is not None:
            self.object_type = m.get('objectType')

        if m.get('observedAt') is not None:
            self.observed_at = m.get('observedAt')

        if m.get('originKind') is not None:
            self.origin_kind = m.get('originKind')

        if m.get('source') is not None:
            self.source = m.get('source')

        return self

