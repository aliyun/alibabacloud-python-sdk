# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DataEndpointsValue(DaraModel):
    def __init__(
        self,
        share_endpoint: str = None,
        vpc_endpoint: str = None,
    ):
        # The shared public network access endpoint domain name, which is used to call the service API of the management center over the Internet.
        self.share_endpoint = share_endpoint
        # The VPC internal network access endpoint domain name, which is used to call the service API of the management center from the VPC internal network. This endpoint is paired with the ShareEndpoint.
        self.vpc_endpoint = vpc_endpoint

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.share_endpoint is not None:
            result['ShareEndpoint'] = self.share_endpoint

        if self.vpc_endpoint is not None:
            result['VpcEndpoint'] = self.vpc_endpoint

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ShareEndpoint') is not None:
            self.share_endpoint = m.get('ShareEndpoint')

        if m.get('VpcEndpoint') is not None:
            self.vpc_endpoint = m.get('VpcEndpoint')

        return self

