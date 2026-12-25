# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateAddressIpVersionRequest(DaraModel):
    def __init__(
        self,
        address_ip_version: str = None,
        client_token: str = None,
        dry_run: str = None,
        load_balancer_id: str = None,
    ):
        # The target IP address version. A value of `Ipv4` indicates IPv4 single-stack. A value of `DualStack` indicates IPv4 and IPv6 dual-stack.
        # 
        # This parameter is required.
        self.address_ip_version = address_ip_version
        # The client token that is used to ensure the idempotence of the request. You can use the same value when you retry the same request. The token must be 1 to 64 characters in length and can contain only letters, digits, and hyphens (`-`).
        self.client_token = client_token
        # Specifies whether to perform a dry run. A value of `true` indicates that only the request parameters and business conditions are verified. If the verification passes, `DryRunOperation` is returned. If the verification fails, a corresponding error is returned. In both cases, the instance is not changed. A value of `false` is the default value, which indicates that the change is submitted after the verification passes.
        self.dry_run = dry_run
        # The ID of the ALB instance to be changed.
        # 
        # This parameter is required.
        self.load_balancer_id = load_balancer_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.address_ip_version is not None:
            result['AddressIpVersion'] = self.address_ip_version

        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.load_balancer_id is not None:
            result['LoadBalancerId'] = self.load_balancer_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AddressIpVersion') is not None:
            self.address_ip_version = m.get('AddressIpVersion')

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('LoadBalancerId') is not None:
            self.load_balancer_id = m.get('LoadBalancerId')

        return self

