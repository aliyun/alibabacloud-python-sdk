# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class RecheckSatelliteExtensionResponseBody(DaraModel):
    def __init__(
        self,
        config_revision: int = None,
        request_id: str = None,
    ):
        # The extension configuration version after the recheck request is written. You can poll GetSatelliteExtension to check the recheck result. When appliedConfigRevision is greater than or equal to this value and the state.status of the extension is no longer STARTING, the state indicates the result of this recheck. If syncStatus is OFFLINE or NO_MACHINE, the recheck is not executed, and you can stop polling.
        self.config_revision = config_revision
        # The request ID.
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.config_revision is not None:
            result['configRevision'] = self.config_revision

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('configRevision') is not None:
            self.config_revision = m.get('configRevision')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

