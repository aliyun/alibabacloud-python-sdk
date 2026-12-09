# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GymAsset(DaraModel):
    def __init__(
        self,
        asset_id: str = None,
        available: bool = None,
        byte_size: int = None,
        can_preview: bool = None,
        content: str = None,
        digest: str = None,
        name: str = None,
        reason: str = None,
        relative_path: str = None,
        selectable: bool = None,
        target_id: str = None,
        version: str = None,
    ):
        # The asset ID in the snapshot.
        self.asset_id = asset_id
        # Indicates whether the asset is available.
        self.available = available
        # The size of the asset, in bytes.
        self.byte_size = byte_size
        # Indicates whether the asset content can be previewed in the current response.
        self.can_preview = can_preview
        # The snapshot content, which is omitted when preview is unavailable or the return budget is exceeded.
        self.content = content
        # The SHA-256 digest of the asset content.
        self.digest = digest
        # The asset name.
        self.name = name
        # The reason why the asset cannot be selected.
        self.reason = reason
        # The relative path of the asset in the snapshot.
        self.relative_path = relative_path
        # Indicates whether the asset can be selected as an optimization target.
        self.selectable = selectable
        # The optimization target identifier, preferring the asset relative path.
        self.target_id = target_id
        # The skill version, applicable only to skill assets.
        self.version = version

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.asset_id is not None:
            result['assetId'] = self.asset_id

        if self.available is not None:
            result['available'] = self.available

        if self.byte_size is not None:
            result['byteSize'] = self.byte_size

        if self.can_preview is not None:
            result['canPreview'] = self.can_preview

        if self.content is not None:
            result['content'] = self.content

        if self.digest is not None:
            result['digest'] = self.digest

        if self.name is not None:
            result['name'] = self.name

        if self.reason is not None:
            result['reason'] = self.reason

        if self.relative_path is not None:
            result['relativePath'] = self.relative_path

        if self.selectable is not None:
            result['selectable'] = self.selectable

        if self.target_id is not None:
            result['targetId'] = self.target_id

        if self.version is not None:
            result['version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('assetId') is not None:
            self.asset_id = m.get('assetId')

        if m.get('available') is not None:
            self.available = m.get('available')

        if m.get('byteSize') is not None:
            self.byte_size = m.get('byteSize')

        if m.get('canPreview') is not None:
            self.can_preview = m.get('canPreview')

        if m.get('content') is not None:
            self.content = m.get('content')

        if m.get('digest') is not None:
            self.digest = m.get('digest')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('reason') is not None:
            self.reason = m.get('reason')

        if m.get('relativePath') is not None:
            self.relative_path = m.get('relativePath')

        if m.get('selectable') is not None:
            self.selectable = m.get('selectable')

        if m.get('targetId') is not None:
            self.target_id = m.get('targetId')

        if m.get('version') is not None:
            self.version = m.get('version')

        return self

