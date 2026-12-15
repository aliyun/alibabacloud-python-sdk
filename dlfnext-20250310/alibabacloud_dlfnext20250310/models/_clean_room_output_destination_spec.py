# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CleanRoomOutputDestinationSpec(DaraModel):
    def __init__(
        self,
        catalog_id: str = None,
        database_name: str = None,
        destination_type: str = None,
        table_format: str = None,
    ):
        # The ID of the non-shared managed Paimon catalog under the creator account. The ID can be up to 64 characters in length. This parameter is required when destinationType is set to TABLE.
        self.catalog_id = catalog_id
        # The name of the existing non-system database in the destination Paimon catalog. The name can be up to 128 characters in length. This parameter is required when destinationType is set to TABLE.
        self.database_name = database_name
        # The output destination type. Currently, only TABLE is supported.
        # 
        # This parameter is required.
        self.destination_type = destination_type
        # The destination table format. Only PAIMON is supported. Default value: PAIMON.
        self.table_format = table_format

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.catalog_id is not None:
            result['catalogId'] = self.catalog_id

        if self.database_name is not None:
            result['databaseName'] = self.database_name

        if self.destination_type is not None:
            result['destinationType'] = self.destination_type

        if self.table_format is not None:
            result['tableFormat'] = self.table_format

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('catalogId') is not None:
            self.catalog_id = m.get('catalogId')

        if m.get('databaseName') is not None:
            self.database_name = m.get('databaseName')

        if m.get('destinationType') is not None:
            self.destination_type = m.get('destinationType')

        if m.get('tableFormat') is not None:
            self.table_format = m.get('tableFormat')

        return self

