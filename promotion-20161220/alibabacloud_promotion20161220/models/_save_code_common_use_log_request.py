# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SaveCodeCommonUseLogRequest(DaraModel):
    def __init__(
        self,
        code_id: int = None,
        memo: str = None,
        used_aliyun_id: int = None,
        used_scene: str = None,
        used_time: str = None,
    ):
        # This parameter is required.
        self.code_id = code_id
        self.memo = memo
        # This parameter is required.
        self.used_aliyun_id = used_aliyun_id
        # This parameter is required.
        self.used_scene = used_scene
        # This parameter is required.
        self.used_time = used_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code_id is not None:
            result['codeId'] = self.code_id

        if self.memo is not None:
            result['memo'] = self.memo

        if self.used_aliyun_id is not None:
            result['usedAliyunId'] = self.used_aliyun_id

        if self.used_scene is not None:
            result['usedScene'] = self.used_scene

        if self.used_time is not None:
            result['usedTime'] = self.used_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('codeId') is not None:
            self.code_id = m.get('codeId')

        if m.get('memo') is not None:
            self.memo = m.get('memo')

        if m.get('usedAliyunId') is not None:
            self.used_aliyun_id = m.get('usedAliyunId')

        if m.get('usedScene') is not None:
            self.used_scene = m.get('usedScene')

        if m.get('usedTime') is not None:
            self.used_time = m.get('usedTime')

        return self

