# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetDataIngestionRequest(DaraModel):
    def __init__(
        self,
        data_ingestion_id: str = None,
        lang: str = None,
        region_id: str = None,
        role_for: int = None,
    ):
        # The ID of the data ingestion that you want to query.
        # 
        # This parameter is required.
        self.data_ingestion_id = data_ingestion_id
        # The display language of the returned content. Valid values:
        # - zh: Chinese.
        # - en: English.
        self.lang = lang
        # The region ID.
        self.region_id = region_id
        # The user ID for the member perspective.
        self.role_for = role_for

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data_ingestion_id is not None:
            result['DataIngestionId'] = self.data_ingestion_id

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.role_for is not None:
            result['RoleFor'] = self.role_for

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DataIngestionId') is not None:
            self.data_ingestion_id = m.get('DataIngestionId')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('RoleFor') is not None:
            self.role_for = m.get('RoleFor')

        return self

