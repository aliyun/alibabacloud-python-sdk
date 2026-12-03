# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyCloudDriveServiceRequest(DaraModel):
    def __init__(
        self,
        allow_client_display: str = None,
        auto_create_user_enable: str = None,
        auto_create_user_max_size: int = None,
        cds_id: str = None,
        cds_name: str = None,
        max_size: int = None,
        region_id: str = None,
    ):
        # Specifies whether to allow users to log on to the cloud disk by using a software client.
        self.allow_client_display = allow_client_display
        # Specifies whether to automatically create a personal space for a cloud disk user after the user is successfully added in user management.
        self.auto_create_user_enable = auto_create_user_enable
        # The maximum personal space capacity for a user during the automatic creation of a cloud disk user, in bytes.
        self.auto_create_user_max_size = auto_create_user_max_size
        # The ID of the Wuying cloud disk.
        # 
        # This parameter is required.
        self.cds_id = cds_id
        # The name of the Wuying cloud disk.
        self.cds_name = cds_name
        # The maximum storage capacity of the cloud disk, in bytes.
        self.max_size = max_size
        # The region ID.
        # 
        # This parameter is required.
        self.region_id = region_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.allow_client_display is not None:
            result['AllowClientDisplay'] = self.allow_client_display

        if self.auto_create_user_enable is not None:
            result['AutoCreateUserEnable'] = self.auto_create_user_enable

        if self.auto_create_user_max_size is not None:
            result['AutoCreateUserMaxSize'] = self.auto_create_user_max_size

        if self.cds_id is not None:
            result['CdsId'] = self.cds_id

        if self.cds_name is not None:
            result['CdsName'] = self.cds_name

        if self.max_size is not None:
            result['MaxSize'] = self.max_size

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AllowClientDisplay') is not None:
            self.allow_client_display = m.get('AllowClientDisplay')

        if m.get('AutoCreateUserEnable') is not None:
            self.auto_create_user_enable = m.get('AutoCreateUserEnable')

        if m.get('AutoCreateUserMaxSize') is not None:
            self.auto_create_user_max_size = m.get('AutoCreateUserMaxSize')

        if m.get('CdsId') is not None:
            self.cds_id = m.get('CdsId')

        if m.get('CdsName') is not None:
            self.cds_name = m.get('CdsName')

        if m.get('MaxSize') is not None:
            self.max_size = m.get('MaxSize')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        return self

