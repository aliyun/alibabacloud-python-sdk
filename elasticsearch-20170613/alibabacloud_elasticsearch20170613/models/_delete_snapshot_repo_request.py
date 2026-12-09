# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteSnapshotRepoRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        repo_path: str = None,
    ):
        # The client token that is used to ensure the idempotence of the request. The client generates the token. The token must be unique across different requests and can be up to 64 ASCII characters in length.
        self.client_token = client_token
        # The referenced instance ID. For more information about the parameter, see [ListSnapshotReposByInstanceId](https://help.aliyun.com/document_detail/178513.html).
        # 
        # This parameter is required.
        self.repo_path = repo_path

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['clientToken'] = self.client_token

        if self.repo_path is not None:
            result['repoPath'] = self.repo_path

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')

        if m.get('repoPath') is not None:
            self.repo_path = m.get('repoPath')

        return self

