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
        # 采集模块。省略时使用 cpu-stack 和 gpu-kernel。模块名称区分大小写，同一请求中不能重复。未指定 gpu-kernel 时，CMS 补齐默认的 gpu-kernel 配置。
        self.modules = modules
        # Continuous 的采集窗口，单位为秒，范围为 5–300。省略时使用 30 秒。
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
        # 支持 gpucuda-metric、cpu-stack 和 gpu-kernel。GpuKernel 是 gpu-kernel 的别名。
        # 
        # This parameter is required.
        self.name = name
        # gpu-kernel 支持配置模块参数。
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
        # 模块参数名称。同一模块内名称不能重复。
        # 
        # This parameter is required.
        self.key = key
        # 按参数名传字符串。backend 支持 NonCupti 和 CuptiCoolBPF，默认 NonCupti。cudaGraphEnabled 支持 true 和 false，默认 false，为 true 时须指定 CuptiCoolBPF。samplingFrequency 支持 1–1000 Hz 的整数，可带 Hz 后缀，默认 100。samplingProbability 支持 0–100 的整数，默认 10，仅 NonCupti 后端使用。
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

