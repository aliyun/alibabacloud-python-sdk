# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class AlertTargetConflictCandidate(DaraModel):
    def __init__(
        self,
        candidate_ref: str = None,
        gmt_modified: str = None,
        identifier: str = None,
        name: str = None,
        observed_at: str = None,
        origin_kind: str = None,
        origins: List[main_models.AlertTargetConflictOrigin] = None,
        source: str = None,
    ):
        # 绑定当前结果版本和 ObjectKey 的不透明引用，不是长期业务 ID 或授权凭据。
        self.candidate_ref = candidate_ref
        # ISO 8601 格式，包含时区；按实际数据库时区和精度解释，不是 DTS 追平时间，可为空。
        self.gmt_modified = gmt_modified
        # 新检测原样保存并返回本候选的原标识变体，不脱敏，不用于替代不透明 ObjectKey。
        self.identifier = identifier
        # 新检测原样保存并返回候选名称，不脱敏；按纯文本展示，不执行其中的 HTML。
        self.name = name
        # ISO 8601 格式，包含时区；本次检测最后完整观察该候选的时间。
        self.observed_at = observed_at
        # 例如 DIRECT_WEBHOOK、CONTACT_CALLBACK；区分独立对象与联系人派生产物。
        self.origin_kind = origin_kind
        # 等价候选可以保留多个原点；新检测的原点业务标识与名称原样保存并返回，不脱敏，不返回物理行 ID。
        self.origins = origins
        # CMS、ARMS 或 OBS；是结果元数据，不是可选择检测范围的客户入参。
        self.source = source

    def validate(self):
        if self.origins:
            for v1 in self.origins:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.candidate_ref is not None:
            result['candidateRef'] = self.candidate_ref

        if self.gmt_modified is not None:
            result['gmtModified'] = self.gmt_modified

        if self.identifier is not None:
            result['identifier'] = self.identifier

        if self.name is not None:
            result['name'] = self.name

        if self.observed_at is not None:
            result['observedAt'] = self.observed_at

        if self.origin_kind is not None:
            result['originKind'] = self.origin_kind

        result['origins'] = []
        if self.origins is not None:
            for k1 in self.origins:
                result['origins'].append(k1.to_map() if k1 else None)

        if self.source is not None:
            result['source'] = self.source

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('candidateRef') is not None:
            self.candidate_ref = m.get('candidateRef')

        if m.get('gmtModified') is not None:
            self.gmt_modified = m.get('gmtModified')

        if m.get('identifier') is not None:
            self.identifier = m.get('identifier')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('observedAt') is not None:
            self.observed_at = m.get('observedAt')

        if m.get('originKind') is not None:
            self.origin_kind = m.get('originKind')

        self.origins = []
        if m.get('origins') is not None:
            for k1 in m.get('origins'):
                temp_model = main_models.AlertTargetConflictOrigin()
                self.origins.append(temp_model.from_map(k1))

        if m.get('source') is not None:
            self.source = m.get('source')

        return self

