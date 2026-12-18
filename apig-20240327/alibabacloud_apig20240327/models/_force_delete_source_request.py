# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ForceDeleteSourceRequest(DaraModel):
    def __init__(
        self,
        confirmation_token: str = None,
        dry_run: bool = None,
    ):
        # The short-lived confirmation token returned by the preview. This parameter is required when dryRun is set to false.
        self.confirmation_token = confirmation_token
        # Specifies whether to run in preview mode. A value of true indicates preview only. A value of false indicates that the user has verified and confirmed the deletion.
        # 
        # This parameter is required.
        self.dry_run = dry_run

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.confirmation_token is not None:
            result['confirmationToken'] = self.confirmation_token

        if self.dry_run is not None:
            result['dryRun'] = self.dry_run

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('confirmationToken') is not None:
            self.confirmation_token = m.get('confirmationToken')

        if m.get('dryRun') is not None:
            self.dry_run = m.get('dryRun')

        return self

