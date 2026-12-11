# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetSnapshotErrorFileDownloadLinkRequest(DaraModel):
    def __init__(
        self,
        client_id: str = None,
        error_file: str = None,
        token: str = None,
        vault_id: str = None,
    ):
        # The ID of the backup client. Optional.
        self.client_id = client_id
        # The file that records backup failure information, including information about partially completed backups. Set the value to the ErrorFile field returned by operations such as ListSnapshots. The value is typically the backup job ID with a .csv suffix. Temporary report files that start with temp/ are also supported.
        self.error_file = error_file
        # **[Deprecated]** Do not specify this parameter.
        self.token = token
        # The ID of the backup vault. Optional.
        self.vault_id = vault_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_id is not None:
            result['ClientId'] = self.client_id

        if self.error_file is not None:
            result['ErrorFile'] = self.error_file

        if self.token is not None:
            result['Token'] = self.token

        if self.vault_id is not None:
            result['VaultId'] = self.vault_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientId') is not None:
            self.client_id = m.get('ClientId')

        if m.get('ErrorFile') is not None:
            self.error_file = m.get('ErrorFile')

        if m.get('Token') is not None:
            self.token = m.get('Token')

        if m.get('VaultId') is not None:
            self.vault_id = m.get('VaultId')

        return self

