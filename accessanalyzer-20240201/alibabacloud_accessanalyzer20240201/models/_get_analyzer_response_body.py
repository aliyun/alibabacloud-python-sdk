# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_accessanalyzer20240201 import models as main_models
from darabonba.model import DaraModel

class GetAnalyzerResponseBody(DaraModel):
    def __init__(
        self,
        analyzer: main_models.GetAnalyzerResponseBodyAnalyzer = None,
        request_id: str = None,
    ):
        # The Analyzer information.
        self.analyzer = analyzer
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.analyzer:
            self.analyzer.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.analyzer is not None:
            result['Analyzer'] = self.analyzer.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Analyzer') is not None:
            temp_model = main_models.GetAnalyzerResponseBodyAnalyzer()
            self.analyzer = temp_model.from_map(m.get('Analyzer'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetAnalyzerResponseBodyAnalyzer(DaraModel):
    def __init__(
        self,
        analyzer_error: main_models.GetAnalyzerResponseBodyAnalyzerAnalyzerError = None,
        arn: str = None,
        configuration: main_models.GetAnalyzerResponseBodyAnalyzerConfiguration = None,
        created_time: str = None,
        last_analyzed_resource: main_models.GetAnalyzerResponseBodyAnalyzerLastAnalyzedResource = None,
        name: str = None,
        scope: str = None,
        status: str = None,
        type: str = None,
    ):
        # The fault error message of the Analyzer.
        self.analyzer_error = analyzer_error
        # The ARN of the Analyzer.
        self.arn = arn
        # The configuration of the Analyzer instance.
        self.configuration = configuration
        # The creation time. The time is in ISO 8601 format in UTC.
        self.created_time = created_time
        # The most recent resource analyzed by the Analyzer.
        self.last_analyzed_resource = last_analyzed_resource
        # The Analyzer name.
        self.name = name
        # The scan scope of the Analyzer. Valid values:
        # - Account: account.
        # - ResourceDirectory: resource directory.
        self.scope = scope
        # The status of the Analyzer. Valid values:
        # - Active: Running.
        # - Creating: Being created.
        # - Failed: Failed.
        # - Disabled: Disabled.
        self.status = status
        # The type of the Analyzer. Valid values:
        # - ExternalAccess: external access.
        # - OverPrivileged: over-privileged.
        self.type = type

    def validate(self):
        if self.analyzer_error:
            self.analyzer_error.validate()
        if self.configuration:
            self.configuration.validate()
        if self.last_analyzed_resource:
            self.last_analyzed_resource.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.analyzer_error is not None:
            result['AnalyzerError'] = self.analyzer_error.to_map()

        if self.arn is not None:
            result['Arn'] = self.arn

        if self.configuration is not None:
            result['Configuration'] = self.configuration.to_map()

        if self.created_time is not None:
            result['CreatedTime'] = self.created_time

        if self.last_analyzed_resource is not None:
            result['LastAnalyzedResource'] = self.last_analyzed_resource.to_map()

        if self.name is not None:
            result['Name'] = self.name

        if self.scope is not None:
            result['Scope'] = self.scope

        if self.status is not None:
            result['Status'] = self.status

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AnalyzerError') is not None:
            temp_model = main_models.GetAnalyzerResponseBodyAnalyzerAnalyzerError()
            self.analyzer_error = temp_model.from_map(m.get('AnalyzerError'))

        if m.get('Arn') is not None:
            self.arn = m.get('Arn')

        if m.get('Configuration') is not None:
            temp_model = main_models.GetAnalyzerResponseBodyAnalyzerConfiguration()
            self.configuration = temp_model.from_map(m.get('Configuration'))

        if m.get('CreatedTime') is not None:
            self.created_time = m.get('CreatedTime')

        if m.get('LastAnalyzedResource') is not None:
            temp_model = main_models.GetAnalyzerResponseBodyAnalyzerLastAnalyzedResource()
            self.last_analyzed_resource = temp_model.from_map(m.get('LastAnalyzedResource'))

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Scope') is not None:
            self.scope = m.get('Scope')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class GetAnalyzerResponseBodyAnalyzerLastAnalyzedResource(DaraModel):
    def __init__(
        self,
        analyzed_time: str = None,
        resource_arn: str = None,
    ):
        # The time when the analysis was last run. The time is in ISO 8601 format in UTC.
        self.analyzed_time = analyzed_time
        # The ARN of the most recent resource analyzed by the Analyzer.
        self.resource_arn = resource_arn

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.analyzed_time is not None:
            result['AnalyzedTime'] = self.analyzed_time

        if self.resource_arn is not None:
            result['ResourceArn'] = self.resource_arn

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AnalyzedTime') is not None:
            self.analyzed_time = m.get('AnalyzedTime')

        if m.get('ResourceArn') is not None:
            self.resource_arn = m.get('ResourceArn')

        return self

class GetAnalyzerResponseBodyAnalyzerConfiguration(DaraModel):
    def __init__(
        self,
        over_privileged_configuration: main_models.GetAnalyzerResponseBodyAnalyzerConfigurationOverPrivilegedConfiguration = None,
    ):
        # The configuration for the OverPrivileged type.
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
            temp_model = main_models.GetAnalyzerResponseBodyAnalyzerConfigurationOverPrivilegedConfiguration()
            self.over_privileged_configuration = temp_model.from_map(m.get('OverPrivilegedConfiguration'))

        return self

class GetAnalyzerResponseBodyAnalyzerConfigurationOverPrivilegedConfiguration(DaraModel):
    def __init__(
        self,
        unused_access_age: int = None,
    ):
        # The time period used to calculate unused access.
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

class GetAnalyzerResponseBodyAnalyzerAnalyzerError(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
    ):
        # The error code.
        self.code = code
        # The error message.
        self.message = message

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.message is not None:
            result['Message'] = self.message

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        return self

