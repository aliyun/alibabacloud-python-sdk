# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeRdGlobalConfigRequest(DaraModel):
    def __init__(
        self,
        code: str = None,
        source_ip: str = None,
        sub_code: str = None,
    ):
        # The code of the global configuration item. Valid values:
        # - **PropertyScheduleConfig**: the scheduled collection configuration for Asset Fingerprints.
        # - **AssetRefreshConfig**: the custom cycle configuration for asset refresh.
        # - **SuspiciousOverallConfig**: the proactive defense switch configuration.
        # - **CommonOverallConfig**: the general global switch configuration.
        # - **ClientConfSetup**: the client resource configuration.
        # - **ServiceTrailStatus**: the ActionTrail data delivery (service trail) switch.
        # - **PostPaidAutoBindConfig**: the automatic edition binding configuration for pay-as-you-go servers.
        # This parameter is required. If this parameter is left empty, an invalid parameter error is returned.
        # 
        # This parameter is required.
        self.code = code
        # The source IP address.
        self.source_ip = source_ip
        # The code of the child configuration item. This parameter is optional and is used together with Code to locate a global configuration record. The valid values are determined by the convention when you invoke the API.
        self.sub_code = sub_code

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.source_ip is not None:
            result['SourceIp'] = self.source_ip

        if self.sub_code is not None:
            result['SubCode'] = self.sub_code

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('SourceIp') is not None:
            self.source_ip = m.get('SourceIp')

        if m.get('SubCode') is not None:
            self.sub_code = m.get('SubCode')

        return self

