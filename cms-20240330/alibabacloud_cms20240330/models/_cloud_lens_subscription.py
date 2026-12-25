# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CloudLensSubscription(DaraModel):
    def __init__(
        self,
        auto_integration: bool = None,
        bind_storage_instance_id: str = None,
        edition: str = None,
        entity_type: str = None,
        instance_id: str = None,
        owner_instance_id: str = None,
        product: str = None,
        region_id: str = None,
        scope: str = None,
        source: str = None,
        status: str = None,
        subscription_id: str = None,
        workspace: str = None,
    ):
        self.auto_integration = auto_integration
        self.bind_storage_instance_id = bind_storage_instance_id
        self.edition = edition
        self.entity_type = entity_type
        self.instance_id = instance_id
        self.owner_instance_id = owner_instance_id
        self.product = product
        self.region_id = region_id
        self.scope = scope
        self.source = source
        self.status = status
        self.subscription_id = subscription_id
        self.workspace = workspace

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auto_integration is not None:
            result['autoIntegration'] = self.auto_integration

        if self.bind_storage_instance_id is not None:
            result['bindStorageInstanceId'] = self.bind_storage_instance_id

        if self.edition is not None:
            result['edition'] = self.edition

        if self.entity_type is not None:
            result['entityType'] = self.entity_type

        if self.instance_id is not None:
            result['instanceId'] = self.instance_id

        if self.owner_instance_id is not None:
            result['ownerInstanceId'] = self.owner_instance_id

        if self.product is not None:
            result['product'] = self.product

        if self.region_id is not None:
            result['regionId'] = self.region_id

        if self.scope is not None:
            result['scope'] = self.scope

        if self.source is not None:
            result['source'] = self.source

        if self.status is not None:
            result['status'] = self.status

        if self.subscription_id is not None:
            result['subscriptionId'] = self.subscription_id

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('autoIntegration') is not None:
            self.auto_integration = m.get('autoIntegration')

        if m.get('bindStorageInstanceId') is not None:
            self.bind_storage_instance_id = m.get('bindStorageInstanceId')

        if m.get('edition') is not None:
            self.edition = m.get('edition')

        if m.get('entityType') is not None:
            self.entity_type = m.get('entityType')

        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')

        if m.get('ownerInstanceId') is not None:
            self.owner_instance_id = m.get('ownerInstanceId')

        if m.get('product') is not None:
            self.product = m.get('product')

        if m.get('regionId') is not None:
            self.region_id = m.get('regionId')

        if m.get('scope') is not None:
            self.scope = m.get('scope')

        if m.get('source') is not None:
            self.source = m.get('source')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('subscriptionId') is not None:
            self.subscription_id = m.get('subscriptionId')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

