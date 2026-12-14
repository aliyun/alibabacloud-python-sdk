# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any, List

from darabonba.model import DaraModel

class ModifySQLCatalogProfileRequest(DaraModel):
    def __init__(
        self,
        dbinstance_id: str = None,
        expected_profile_version: int = None,
        manual_profile: Dict[str, Any] = None,
        region_id: str = None,
        tags: List[str] = None,
        template_id: str = None,
    ):
        # The RDS instance ID.
        # 
        # This parameter is required.
        self.dbinstance_id = dbinstance_id
        # The profile version that was read, which is used for concurrent update checks.
        # 
        # This parameter is required.
        self.expected_profile_version = expected_profile_version
        # The manually confirmed or revised profile fields. Pass an empty object to clear the manual profile.
        # 
        # This parameter is required.
        self.manual_profile = manual_profile
        # The region ID.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The tags of the template. A maximum of 20 tags are allowed. Pass an empty array to clear the tags.
        # 
        # This parameter is required.
        self.tags = tags
        # The ID of the SQL template.
        # 
        # This parameter is required.
        self.template_id = template_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dbinstance_id is not None:
            result['DBInstanceId'] = self.dbinstance_id

        if self.expected_profile_version is not None:
            result['ExpectedProfileVersion'] = self.expected_profile_version

        if self.manual_profile is not None:
            result['ManualProfile'] = self.manual_profile

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.tags is not None:
            result['Tags'] = self.tags

        if self.template_id is not None:
            result['TemplateId'] = self.template_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DBInstanceId') is not None:
            self.dbinstance_id = m.get('DBInstanceId')

        if m.get('ExpectedProfileVersion') is not None:
            self.expected_profile_version = m.get('ExpectedProfileVersion')

        if m.get('ManualProfile') is not None:
            self.manual_profile = m.get('ManualProfile')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('Tags') is not None:
            self.tags = m.get('Tags')

        if m.get('TemplateId') is not None:
            self.template_id = m.get('TemplateId')

        return self

