# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class Audit(DaraModel):
    def __init__(
        self,
        log_mode: str = None,
    ):
        # The log delivery. To deliver migration logs to Simple Log Service (SLS), you must create the AliyunOSSImportSlsAuditRole role and grant permissions to the role. Valid values:
        # - off: Logs are not delivered.
        # - basic: Only file migration failure logs are delivered.
        # - detail: Both file migration success and failure logs are delivered.
        self.log_mode = log_mode

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.log_mode is not None:
            result['LogMode'] = self.log_mode

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('LogMode') is not None:
            self.log_mode = m.get('LogMode')

        return self

