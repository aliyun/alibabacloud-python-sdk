# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetArtifactRequest(DaraModel):
    def __init__(
        self,
        artifact_path: str = None,
    ):
        # The path of the artifact file to download relative to the root directory of the digital worker files, including the file name. Use a forward slash (/) to separate multiple directory levels. The path cannot start with a forward slash (/) or contain two consecutive periods (..).
        # 
        # This parameter is required.
        self.artifact_path = artifact_path

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.artifact_path is not None:
            result['artifactPath'] = self.artifact_path

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('artifactPath') is not None:
            self.artifact_path = m.get('artifactPath')

        return self

