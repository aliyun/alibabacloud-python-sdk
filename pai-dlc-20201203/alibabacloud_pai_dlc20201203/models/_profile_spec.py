# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_pai_dlc20201203 import models as main_models
from darabonba.model import DaraModel

class ProfileSpec(DaraModel):
    def __init__(
        self,
        modules: List[main_models.ProfileSpecModules] = None,
        window_seconds: int = None,
    ):
        # The collection modules. Default value: cpu-stack and gpu-kernel. Module names are case-sensitive and must be unique within the same request. If gpu-kernel is not specified, CMS adds the default gpu-kernel configuration.
        self.modules = modules
        # The continuous capture window, in seconds. Valid values: 5 to 300. Default value: 30.
        self.window_seconds = window_seconds

    def validate(self):
        if self.modules:
            for v1 in self.modules:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Modules'] = []
        if self.modules is not None:
            for k1 in self.modules:
                result['Modules'].append(k1.to_map() if k1 else None)

        if self.window_seconds is not None:
            result['WindowSeconds'] = self.window_seconds

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.modules = []
        if m.get('Modules') is not None:
            for k1 in m.get('Modules'):
                temp_model = main_models.ProfileSpecModules()
                self.modules.append(temp_model.from_map(k1))

        if m.get('WindowSeconds') is not None:
            self.window_seconds = m.get('WindowSeconds')

        return self

class ProfileSpecModules(DaraModel):
    def __init__(
        self,
        name: str = None,
        params: List[main_models.ProfileSpecModulesParams] = None,
    ):
        # The name of the collection module. Valid values: gpucuda-metric, cpu-stack, and gpu-kernel. GpuKernel is an alias for gpu-kernel.
        # 
        # This parameter is required.
        self.name = name
        # The parameters for the gpu-kernel module.
        self.params = params

    def validate(self):
        if self.params:
            for v1 in self.params:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.name is not None:
            result['Name'] = self.name

        result['Params'] = []
        if self.params is not None:
            for k1 in self.params:
                result['Params'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Name') is not None:
            self.name = m.get('Name')

        self.params = []
        if m.get('Params') is not None:
            for k1 in m.get('Params'):
                temp_model = main_models.ProfileSpecModulesParams()
                self.params.append(temp_model.from_map(k1))

        return self

class ProfileSpecModulesParams(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The name of the module parameter. Parameter names must be unique within the same module.
        # 
        # This parameter is required.
        self.key = key
        # The value of the module parameter, specified as a string based on the parameter name. For backend, valid values are NonCupti and CuptiCoolBPF. Default value: NonCupti. For cudaGraphEnabled, valid values are true and false. Default value: false. If this parameter is set to true, you must specify CuptiCoolBPF for backend. For samplingFrequency, valid values are integers from 1 to 1000, and the Hz suffix is supported. Default value: 100. For samplingProbability, valid values are integers from 0 to 100. Default value: 10. This parameter is used only for the NonCupti backend.
        # 
        # This parameter is required.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['Key'] = self.key

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

