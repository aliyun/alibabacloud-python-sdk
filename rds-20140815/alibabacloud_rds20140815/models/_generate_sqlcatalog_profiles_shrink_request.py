# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GenerateSQLCatalogProfilesShrinkRequest(DaraModel):
    def __init__(
        self,
        dbinstance_id: str = None,
        force: bool = None,
        region_id: str = None,
        template_ids_shrink: str = None,
    ):
        # The ID of the ApsaraDB RDS instance.
        # 
        # This parameter is required.
        self.dbinstance_id = dbinstance_id
        # Specifies whether to forcibly regenerate existing profiles. Default value: false.
        self.force = force
        # The region ID.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The IDs of the templates for which you want to generate profiles. You can specify 1 to 100 template IDs.
        # 
        # This parameter is required.
        self.template_ids_shrink = template_ids_shrink

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dbinstance_id is not None:
            result['DBInstanceId'] = self.dbinstance_id

        if self.force is not None:
            result['Force'] = self.force

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.template_ids_shrink is not None:
            result['TemplateIds'] = self.template_ids_shrink

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DBInstanceId') is not None:
            self.dbinstance_id = m.get('DBInstanceId')

        if m.get('Force') is not None:
            self.force = m.get('Force')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('TemplateIds') is not None:
            self.template_ids_shrink = m.get('TemplateIds')

        return self

