# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class QwenScanDocRequest(DaraModel):
    def __init__(
        self,
        data_base_64: str = None,
        data_type: str = None,
        data_url: str = None,
        input_configs: str = None,
        service_option: str = None,
    ):
        self.data_base_64 = data_base_64
        self.data_type = data_type
        self.data_url = data_url
        self.input_configs = input_configs
        self.service_option = service_option

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data_base_64 is not None:
            result['dataBase64'] = self.data_base_64

        if self.data_type is not None:
            result['dataType'] = self.data_type

        if self.data_url is not None:
            result['dataUrl'] = self.data_url

        if self.input_configs is not None:
            result['inputConfigs'] = self.input_configs

        if self.service_option is not None:
            result['serviceOption'] = self.service_option

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('dataBase64') is not None:
            self.data_base_64 = m.get('dataBase64')

        if m.get('dataType') is not None:
            self.data_type = m.get('dataType')

        if m.get('dataUrl') is not None:
            self.data_url = m.get('dataUrl')

        if m.get('inputConfigs') is not None:
            self.input_configs = m.get('inputConfigs')

        if m.get('serviceOption') is not None:
            self.service_option = m.get('serviceOption')

        return self

