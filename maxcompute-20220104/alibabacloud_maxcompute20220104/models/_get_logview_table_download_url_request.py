# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetLogviewTableDownloadUrlRequest(DaraModel):
    def __init__(
        self,
        extend_params: str = None,
        use_vpc_endpoint: bool = None,
    ):
        # The JSON string of extended parameters. Both keys and values are strings. You can use the version key to specify the version of the LogView table data.
        self.extend_params = extend_params
        # Specifies whether to generate a VPC download URL. A value of true indicates that a VPC endpoint is used. Default value: false.
        self.use_vpc_endpoint = use_vpc_endpoint

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.extend_params is not None:
            result['extendParams'] = self.extend_params

        if self.use_vpc_endpoint is not None:
            result['useVpcEndpoint'] = self.use_vpc_endpoint

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('extendParams') is not None:
            self.extend_params = m.get('extendParams')

        if m.get('useVpcEndpoint') is not None:
            self.use_vpc_endpoint = m.get('useVpcEndpoint')

        return self

