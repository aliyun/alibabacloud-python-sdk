# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class DeleteAScriptsRequest(DaraModel):
    def __init__(
        self,
        ascript_ids: List[str] = None,
        client_token: str = None,
        dry_run: bool = None,
    ):
        # The IDs of the programmable scripts.
        # 
        # This parameter is required.
        self.ascript_ids = ascript_ids
        # The client token that is used to ensure the idempotence of the request. You can generate the value from your client and ensure that the value is unique among different requests. The client token can contain only ASCII characters. If you do not specify this parameter, the system automatically uses the **RequestId** of the API request as the **ClientToken**. The **RequestId** of each API request is unique.
        self.client_token = client_token
        # Specifies whether to perform only a dry run. Valid values:
        # - **true**: performs a dry run and does not delete the programmable scripts. The system checks whether required parameters are specified, the request format, and service limits. If the check fails, the system returns an error. If the check succeeds, the system returns the `DryRunOperation` error code.
        # - **false** (default): performs a regular request. If the check succeeds, the system returns an HTTP 2xx status code and performs the operation.
        self.dry_run = dry_run

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ascript_ids is not None:
            result['AScriptIds'] = self.ascript_ids

        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AScriptIds') is not None:
            self.ascript_ids = m.get('AScriptIds')

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        return self

