# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateLoopieArtifactUploadTokenRequest(DaraModel):
    def __init__(
        self,
        artifact_path: str = None,
        name: str = None,
    ):
        # The upload directory. If you leave this parameter empty, the default directory is used. If you specify a value, it must start with upload/ and end with /. The maximum length of the path is 1024 bytes.
        self.artifact_path = artifact_path
        # The business name of the Loopie assistant. Set this parameter to agentloop_bot.
        # 
        # This parameter is required.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.artifact_path is not None:
            result['artifactPath'] = self.artifact_path

        if self.name is not None:
            result['name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('artifactPath') is not None:
            self.artifact_path = m.get('artifactPath')

        if m.get('name') is not None:
            self.name = m.get('name')

        return self

