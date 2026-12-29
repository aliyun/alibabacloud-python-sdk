# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyVulConfigRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        config: str = None,
        dry_run: bool = None,
        resource_directory_account_id: str = None,
        type: str = None,
    ):
        # The client token that is used to ensure the idempotence of the request. You can use different tokens for different requests. The token can contain only ASCII characters and cannot exceed 64 characters in length.
        self.client_token = client_token
        # Specifies whether to enable or disable vulnerability detection. Valid values:
        # 
        # - **on**: Enables vulnerability detection.
        # - **off**: Disables vulnerability detection.
        # 
        # > If the type is real risk, valid values:
        # > - **real**: Real-risk vulnerabilities.
        # > - **all**: All vulnerabilities.
        self.config = config
        # Specifies whether to perform only a dry run. Valid values:
        # - true: Performs only a dry run and does not perform the actual operation.
        # - false: Performs the actual operation.
        self.dry_run = dry_run
        self.resource_directory_account_id = resource_directory_account_id
        # The type of vulnerability to modify. Valid values:
        # 
        # - **cve**: Linux vulnerability.
        # - **sys**: Windows vulnerability.
        # - **cms**: Web-CMS vulnerability.
        # - **emg**: Emergency vulnerability.
        # - **app**: Application vulnerability.
        # - **yum**: YUM/APT source configuration.
        # - **scanMode**: Real risk.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.config is not None:
            result['Config'] = self.config

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('Config') is not None:
            self.config = m.get('Config')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

