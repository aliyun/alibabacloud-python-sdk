# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyTransitRouterCapacityReservationsShrinkRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        deployment_sets_shrink: str = None,
        minimum_transit_router_capacities_shrink: str = None,
        reset_capacity_reservations_shrink: str = None,
        transit_router_id: str = None,
        version: str = None,
    ):
        # The client token that is used to ensure the idempotence of the request.
        # 
        # You can generate the token value on your client and ensure that the value is unique across different requests. The client token can contain only ASCII characters.
        # 
        # > If you do not specify this parameter, the system automatically uses the RequestId of the API request as the client token. The RequestId of each API request may be different.
        self.client_token = client_token
        # The deployment sets specified for the capacity reservation.
        self.deployment_sets_shrink = deployment_sets_shrink
        # The reserved capacity information for each zone.
        self.minimum_transit_router_capacities_shrink = minimum_transit_router_capacities_shrink
        # The capacity reservations to be canceled.
        self.reset_capacity_reservations_shrink = reset_capacity_reservations_shrink
        # The transit router instance ID.
        # 
        # This parameter is required.
        self.transit_router_id = transit_router_id
        self.version = version

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.deployment_sets_shrink is not None:
            result['DeploymentSets'] = self.deployment_sets_shrink

        if self.minimum_transit_router_capacities_shrink is not None:
            result['MinimumTransitRouterCapacities'] = self.minimum_transit_router_capacities_shrink

        if self.reset_capacity_reservations_shrink is not None:
            result['ResetCapacityReservations'] = self.reset_capacity_reservations_shrink

        if self.transit_router_id is not None:
            result['TransitRouterId'] = self.transit_router_id

        if self.version is not None:
            result['Version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('DeploymentSets') is not None:
            self.deployment_sets_shrink = m.get('DeploymentSets')

        if m.get('MinimumTransitRouterCapacities') is not None:
            self.minimum_transit_router_capacities_shrink = m.get('MinimumTransitRouterCapacities')

        if m.get('ResetCapacityReservations') is not None:
            self.reset_capacity_reservations_shrink = m.get('ResetCapacityReservations')

        if m.get('TransitRouterId') is not None:
            self.transit_router_id = m.get('TransitRouterId')

        if m.get('Version') is not None:
            self.version = m.get('Version')

        return self

