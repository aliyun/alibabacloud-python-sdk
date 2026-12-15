# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_accessanalyzer20240201 import models as main_models
from darabonba.model import DaraModel

class CreateAnalyzerRequest(DaraModel):
    def __init__(
        self,
        analyzer_name: str = None,
        configuration: main_models.CreateAnalyzerRequestConfiguration = None,
        scope: str = None,
        type: str = None,
    ):
        # The name of the Analyzer.
        # 
        # This parameter is required.
        self.analyzer_name = analyzer_name
        # The configuration information of the Analyzer instance.
        self.configuration = configuration
        # The scan scope of the Analyzer. Valid values:
        # - Account: account
        # - ResourceDirectory: resource directory
        self.scope = scope
        # The type of the Analyzer. Valid values:
        # - ExternalAccess: external access
        # - OverPrivileged: over-privileged access
        self.type = type

    def validate(self):
        if self.configuration:
            self.configuration.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.analyzer_name is not None:
            result['AnalyzerName'] = self.analyzer_name

        if self.configuration is not None:
            result['Configuration'] = self.configuration.to_map()

        if self.scope is not None:
            result['Scope'] = self.scope

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AnalyzerName') is not None:
            self.analyzer_name = m.get('AnalyzerName')

        if m.get('Configuration') is not None:
            temp_model = main_models.CreateAnalyzerRequestConfiguration()
            self.configuration = temp_model.from_map(m.get('Configuration'))

        if m.get('Scope') is not None:
            self.scope = m.get('Scope')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class CreateAnalyzerRequestConfiguration(DaraModel):
    def __init__(
        self,
        over_privileged_configuration: main_models.CreateAnalyzerRequestConfigurationOverPrivilegedConfiguration = None,
    ):
        # The configuration information for the OverPrivileged type.
        self.over_privileged_configuration = over_privileged_configuration

    def validate(self):
        if self.over_privileged_configuration:
            self.over_privileged_configuration.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.over_privileged_configuration is not None:
            result['OverPrivilegedConfiguration'] = self.over_privileged_configuration.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('OverPrivilegedConfiguration') is not None:
            temp_model = main_models.CreateAnalyzerRequestConfigurationOverPrivilegedConfiguration()
            self.over_privileged_configuration = temp_model.from_map(m.get('OverPrivilegedConfiguration'))

        return self



class CreateAnalyzerRequestConfigurationOverPrivilegedConfiguration(DaraModel):
    def __init__(
        self,
        unused_access_age: int = None,
    ):
        # The dormant storage period. Default value: 90 days. Valid values: 1 to 365 days.
        self.unused_access_age = unused_access_age

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.unused_access_age is not None:
            result['UnusedAccessAge'] = self.unused_access_age

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('UnusedAccessAge') is not None:
            self.unused_access_age = m.get('UnusedAccessAge')

        return self

