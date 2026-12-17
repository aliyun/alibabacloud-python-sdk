# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sas20181203 import models as main_models
from darabonba.model import DaraModel

class ListPluginSupportKernelStatusResponseBody(DaraModel):
    def __init__(
        self,
        list: List[main_models.ListPluginSupportKernelStatusResponseBodyList] = None,
        request_id: str = None,
    ):
        # The list of information about the kernels supported by the plugin.
        self.list = list
        # Id of the request
        self.request_id = request_id

    def validate(self):
        if self.list:
            for v1 in self.list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['List'] = []
        if self.list is not None:
            for k1 in self.list:
                result['List'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.list = []
        if m.get('List') is not None:
            for k1 in m.get('List'):
                temp_model = main_models.ListPluginSupportKernelStatusResponseBodyList()
                self.list.append(temp_model.from_map(k1))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class ListPluginSupportKernelStatusResponseBodyList(DaraModel):
    def __init__(
        self,
        plugin_name: str = None,
        support: bool = None,
    ):
        # The name of the plugin type. Valid values:
        # 
        # - **alihips**: Executes the virus and trojan protection feature.
        # - **alisecguard**: Executes the attack prevention feature.
        # - **alinet**: Protects servers against network-side attacks.
        # - **aliwebguard**: Executes the file tamper-proofing feature.
        self.plugin_name = plugin_name
        # Indicates whether the plugin is supported. Valid values:
        # 
        # - **true**: Supported.
        # - **false**: Not supported.
        self.support = support

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.plugin_name is not None:
            result['PluginName'] = self.plugin_name

        if self.support is not None:
            result['Support'] = self.support

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PluginName') is not None:
            self.plugin_name = m.get('PluginName')

        if m.get('Support') is not None:
            self.support = m.get('Support')

        return self

