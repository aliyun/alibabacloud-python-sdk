# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class JuiceMeta(DaraModel):
    def __init__(
        self,
        catalog_id: str = None,
        comment: str = None,
        created_at: int = None,
        location: str = None,
        meta_address: str = None,
        name: str = None,
        status: str = None,
        vpc_id: str = None,
        vswitch_id: str = None,
        zone_id: str = None,
    ):
        # The catalog ID.
        self.catalog_id = catalog_id
        # The comment.
        self.comment = comment
        # The creation time. UNIX timestamp in milliseconds.
        self.created_at = created_at
        # The data storage directory.
        self.location = location
        # The file system mount address.
        self.meta_address = meta_address
        # The JuiceMeta instance name.
        self.name = name
        # The instance status. Valid values: CREATING, RUNNING, CREATE_FAILED, DELETING, and DELETE_FAILED.
        self.status = status
        # The VPC ID.
        self.vpc_id = vpc_id
        # The vSwitch ID.
        self.vswitch_id = vswitch_id
        # The zone ID.
        self.zone_id = zone_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.catalog_id is not None:
            result['catalogId'] = self.catalog_id

        if self.comment is not None:
            result['comment'] = self.comment

        if self.created_at is not None:
            result['createdAt'] = self.created_at

        if self.location is not None:
            result['location'] = self.location

        if self.meta_address is not None:
            result['metaAddress'] = self.meta_address

        if self.name is not None:
            result['name'] = self.name

        if self.status is not None:
            result['status'] = self.status

        if self.vpc_id is not None:
            result['vpcId'] = self.vpc_id

        if self.vswitch_id is not None:
            result['vswitchId'] = self.vswitch_id

        if self.zone_id is not None:
            result['zoneId'] = self.zone_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('catalogId') is not None:
            self.catalog_id = m.get('catalogId')

        if m.get('comment') is not None:
            self.comment = m.get('comment')

        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')

        if m.get('location') is not None:
            self.location = m.get('location')

        if m.get('metaAddress') is not None:
            self.meta_address = m.get('metaAddress')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('vpcId') is not None:
            self.vpc_id = m.get('vpcId')

        if m.get('vswitchId') is not None:
            self.vswitch_id = m.get('vswitchId')

        if m.get('zoneId') is not None:
            self.zone_id = m.get('zoneId')

        return self

