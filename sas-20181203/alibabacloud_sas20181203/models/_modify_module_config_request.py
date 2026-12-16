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
        # This parameter is required.
        self.config_name = config_name
        # This parameter is required.
        self.module_name = module_name
        self.source_ip = source_ip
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

