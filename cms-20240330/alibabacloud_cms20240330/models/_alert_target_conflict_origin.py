# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AlertTargetConflictOrigin(DaraModel):
    def __init__(
        self,
        gmt_modified: str = None,
        identifier: str = None,
        name: str = None,
        origin_kind: str = None,
    ):
        # ISO 8601 格式，包含时区；不是同步完成时间，可为空。
        self.gmt_modified = gmt_modified
        # 新检测原样保存并返回原点业务标识，不脱敏，不返回物理行 ID。
        self.identifier = identifier
        # 新检测原样保存并返回原点名称，不脱敏；按纯文本展示。
        self.name = name
        # 独立对象或派生对象的原点类型，例如 DIRECT_WEBHOOK、CONTACT_CALLBACK。
        self.origin_kind = origin_kind

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.gmt_modified is not None:
            result['gmtModified'] = self.gmt_modified

        if self.identifier is not None:
            result['identifier'] = self.identifier

        if self.name is not None:
            result['name'] = self.name

        if self.origin_kind is not None:
            result['originKind'] = self.origin_kind

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('gmtModified') is not None:
            self.gmt_modified = m.get('gmtModified')

        if m.get('identifier') is not None:
            self.identifier = m.get('identifier')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('originKind') is not None:
            self.origin_kind = m.get('originKind')

        return self

