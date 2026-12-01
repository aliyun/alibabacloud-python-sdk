# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_aisc20260101 import models as main_models
from darabonba.model import DaraModel

class GenerateRelayPollerScriptResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GenerateRelayPollerScriptResponseBodyData = None,
        request_id: str = None,
    ):
        # The generation result, which contains the target identifier, the normalized platform, and the installation script.
        self.data = data
        # The request ID. You can use this ID for troubleshooting and log tracing.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            temp_model = main_models.GenerateRelayPollerScriptResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GenerateRelayPollerScriptResponseBodyData(DaraModel):
    def __init__(
        self,
        platform: str = None,
        script: str = None,
        target_id: str = None,
    ):
        # The normalized target platform in the operating system-architecture format.
        self.platform = platform
        # The installation script content (bash). The script contains a one-time access code, a temporary download link for the poller binary (signed and valid for 1 hour), and a checksum. The script does not contain the actual endpoint or credentials of the target, which are interactively entered during installation. The script carries access credential semantics. Transmit it through a trusted channel and re-download the script to obtain a new one after use.
        self.script = script
        # The scan target identifier echoed from the request.
        self.target_id = target_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.platform is not None:
            result['Platform'] = self.platform

        if self.script is not None:
            result['Script'] = self.script

        if self.target_id is not None:
            result['TargetId'] = self.target_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Platform') is not None:
            self.platform = m.get('Platform')

        if m.get('Script') is not None:
            self.script = m.get('Script')

        if m.get('TargetId') is not None:
            self.target_id = m.get('TargetId')

        return self

