# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateCloudGtmAddressPoolLbStrategyRequest(DaraModel):
    def __init__(
        self,
        accept_language: str = None,
        address_lb_strategy: str = None,
        address_pool_id: str = None,
        client_token: str = None,
        sequence_lb_strategy_mode: str = None,
    ):
        # The language in which the response is returned. Valid values:
        # 
        # - zh-CN: Chinese.
        # 
        # - en-US: English. This is the default value.
        self.accept_language = accept_language
        # The load balancing policy for addresses in the address pool. Valid values:
        # 
        # - round_robin: Round-robin. Returns all addresses for DNS resolution requests from any source and rotates the order of all addresses each time.
        # 
        # - sequence: Sequential. Returns the address with the smaller sequence number for DNS resolution requests from any source. The sequence number indicates the priority of the address. A smaller sequence number indicates a higher priority. If the address with the smaller sequence number is unavailable, the address with the next smaller sequence number is returned.
        # 
        # - weight: Weighted. Allows you to set different weights for each address to return addresses based on the weight ratio for DNS resolution queries.
        # 
        # - source_nearest: Nearest access. Uses the intelligent DNS resolution feature. Global Traffic Manager (GTM) returns different addresses based on the source of the DNS resolution request to achieve nearest access for users.
        self.address_lb_strategy = address_lb_strategy
        # The ID of the address pool.
        self.address_pool_id = address_pool_id
        # The client token that is used to ensure the idempotence of the request. The client generates the token and must ensure that it is unique across different requests. The token can be up to 64 ASCII characters in length.
        self.client_token = client_token
        # The service mode for recovering preceding resources when the load balancing policy for addresses is set to sequence. Valid values:
        # 
        # - preemptive: Preemptive mode. When a preceding resource recovers, the address with the smaller sequence number is preferentially used.
        # 
        # - non_preemptive: Non-preemptive mode. When a preceding resource recovers, the current address is still used.
        self.sequence_lb_strategy_mode = sequence_lb_strategy_mode

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.accept_language is not None:
            result['AcceptLanguage'] = self.accept_language

        if self.address_lb_strategy is not None:
            result['AddressLbStrategy'] = self.address_lb_strategy

        if self.address_pool_id is not None:
            result['AddressPoolId'] = self.address_pool_id

        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.sequence_lb_strategy_mode is not None:
            result['SequenceLbStrategyMode'] = self.sequence_lb_strategy_mode

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AcceptLanguage') is not None:
            self.accept_language = m.get('AcceptLanguage')

        if m.get('AddressLbStrategy') is not None:
            self.address_lb_strategy = m.get('AddressLbStrategy')

        if m.get('AddressPoolId') is not None:
            self.address_pool_id = m.get('AddressPoolId')

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('SequenceLbStrategyMode') is not None:
            self.sequence_lb_strategy_mode = m.get('SequenceLbStrategyMode')

        return self

