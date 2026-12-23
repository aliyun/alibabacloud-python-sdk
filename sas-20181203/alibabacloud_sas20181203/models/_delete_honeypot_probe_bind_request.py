# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteHoneypotProbeBindRequest(DaraModel):
    def __init__(
        self,
        bind_id: str = None,
        lang: str = None,
        probe_id: str = None,
        resource_directory_account_id: int = None,
    ):
        # The unique ID of the service binding record.
        self.bind_id = bind_id
        # Specifies the language of the request and response messages. Default value: **zh**. Valid values:
        # - **zh**: Chinese.
        # - **en**: English.
        self.lang = lang
        # The probe ID. >You can call the [ListHoneypotProbe](~~ListHoneypotProbe~~) operation to obtain this parameter.
        self.probe_id = probe_id
        self.resource_directory_account_id = resource_directory_account_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bind_id is not None:
            result['BindId'] = self.bind_id

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.probe_id is not None:
            result['ProbeId'] = self.probe_id

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BindId') is not None:
            self.bind_id = m.get('BindId')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('ProbeId') is not None:
            self.probe_id = m.get('ProbeId')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        return self

