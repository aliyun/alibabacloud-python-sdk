# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CleanRoomRunAsset(DaraModel):
    def __init__(
        self,
        asset_version: int = None,
        ref: str = None,
        snapshot_id: int = None,
    ):
        # 运行启动时冻结的资产可见范围版本号。
        self.asset_version = asset_version
        # 资产引用名称，格式为 <参与方别名>.<资产别名>。
        self.ref = ref
        # 运行启动时冻结的源托管 Paimon 表快照 ID，确保整次运行读取一致的数据视图。
        self.snapshot_id = snapshot_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.asset_version is not None:
            result['assetVersion'] = self.asset_version

        if self.ref is not None:
            result['ref'] = self.ref

        if self.snapshot_id is not None:
            result['snapshotId'] = self.snapshot_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('assetVersion') is not None:
            self.asset_version = m.get('assetVersion')

        if m.get('ref') is not None:
            self.ref = m.get('ref')

        if m.get('snapshotId') is not None:
            self.snapshot_id = m.get('snapshotId')

        return self

