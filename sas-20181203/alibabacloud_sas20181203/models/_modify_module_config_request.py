# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyModuleConfigRequest(DaraModel):
    def __init__(
        self,
        config_name: str = None,
        module_name: str = None,
        source_ip: str = None,
        uuid_list: str = None,
    ):
        # The name of the configuration item. This is a legacy Server Guard parameter. The current implementation does not differentiate configuration items by this parameter.
        # 
        # This parameter is required.
        self.config_name = config_name
        # The name of the module. This is a legacy Server Guard parameter. The current implementation does not differentiate modules by this parameter.
        # 
        # This parameter is required.
        self.module_name = module_name
        # The source IP address of the request. You do not need to specify this parameter. The system automatically obtains the value.
        self.source_ip = source_ip
        # The list of server UUIDs for which you want to enable the configuration. The value is a string in JSON array format. The scheduled webshell scan feature is enabled for the assets in the list and disabled for all other assets within the account. If the format is invalid, the list_102 (Invalid server list) error is returned.
        self.uuid_list = uuid_list

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.config_name is not None:
            result['ConfigName'] = self.config_name

        if self.module_name is not None:
            result['ModuleName'] = self.module_name

        if self.source_ip is not None:
            result['SourceIp'] = self.source_ip

        if self.uuid_list is not None:
            result['UuidList'] = self.uuid_list

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ConfigName') is not None:
            self.config_name = m.get('ConfigName')

        if m.get('ModuleName') is not None:
            self.module_name = m.get('ModuleName')

        if m.get('SourceIp') is not None:
            self.source_ip = m.get('SourceIp')

        if m.get('UuidList') is not None:
            self.uuid_list = m.get('UuidList')

        return self

