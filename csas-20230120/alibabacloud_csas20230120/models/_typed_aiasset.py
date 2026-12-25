# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_csas20230120 import models as main_models
from darabonba.model import DaraModel

class TypedAIAsset(DaraModel):
    def __init__(
        self,
        access_type: str = None,
        agent_id: str = None,
        config_path: str = None,
        description: str = None,
        endpoint: str = None,
        endpoint_type: str = None,
        first_seen: str = None,
        form: str = None,
        id: str = None,
        identity_identifiers: main_models.TypedAIAssetIdentityIdentifiers = None,
        install_path: str = None,
        instance_local_id: str = None,
        last_check_time: str = None,
        last_detect_task_id: str = None,
        last_seen: str = None,
        matched_rules: List[str] = None,
        mcp_id: str = None,
        product_code: str = None,
        provider_id: str = None,
        provider_name: str = None,
        provider_name_cn: str = None,
        provider_name_en: str = None,
        provider_type: str = None,
        recognition_evidence: main_models.TypedAIAssetRecognitionEvidence = None,
        recognition_status: str = None,
        risk_info: main_models.TypedAIAssetRiskInfo = None,
        risk_level: str = None,
        scan_id: str = None,
        source_type: str = None,
        standard_sha_256: str = None,
        transport: str = None,
        vendor: int = None,
        version: str = None,
    ):
        self.access_type = access_type
        self.agent_id = agent_id
        self.config_path = config_path
        self.description = description
        self.endpoint = endpoint
        self.endpoint_type = endpoint_type
        self.first_seen = first_seen
        self.form = form
        self.id = id
        self.identity_identifiers = identity_identifiers
        self.install_path = install_path
        self.instance_local_id = instance_local_id
        self.last_check_time = last_check_time
        self.last_detect_task_id = last_detect_task_id
        self.last_seen = last_seen
        self.matched_rules = matched_rules
        self.mcp_id = mcp_id
        self.product_code = product_code
        self.provider_id = provider_id
        self.provider_name = provider_name
        self.provider_name_cn = provider_name_cn
        self.provider_name_en = provider_name_en
        self.provider_type = provider_type
        self.recognition_evidence = recognition_evidence
        self.recognition_status = recognition_status
        self.risk_info = risk_info
        self.risk_level = risk_level
        self.scan_id = scan_id
        self.source_type = source_type
        self.standard_sha_256 = standard_sha_256
        self.transport = transport
        self.vendor = vendor
        self.version = version

    def validate(self):
        if self.identity_identifiers:
            self.identity_identifiers.validate()
        if self.recognition_evidence:
            self.recognition_evidence.validate()
        if self.risk_info:
            self.risk_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_type is not None:
            result['AccessType'] = self.access_type

        if self.agent_id is not None:
            result['AgentId'] = self.agent_id

        if self.config_path is not None:
            result['ConfigPath'] = self.config_path

        if self.description is not None:
            result['Description'] = self.description

        if self.endpoint is not None:
            result['Endpoint'] = self.endpoint

        if self.endpoint_type is not None:
            result['EndpointType'] = self.endpoint_type

        if self.first_seen is not None:
            result['FirstSeen'] = self.first_seen

        if self.form is not None:
            result['Form'] = self.form

        if self.id is not None:
            result['Id'] = self.id

        if self.identity_identifiers is not None:
            result['IdentityIdentifiers'] = self.identity_identifiers.to_map()

        if self.install_path is not None:
            result['InstallPath'] = self.install_path

        if self.instance_local_id is not None:
            result['InstanceLocalId'] = self.instance_local_id

        if self.last_check_time is not None:
            result['LastCheckTime'] = self.last_check_time

        if self.last_detect_task_id is not None:
            result['LastDetectTaskId'] = self.last_detect_task_id

        if self.last_seen is not None:
            result['LastSeen'] = self.last_seen

        if self.matched_rules is not None:
            result['MatchedRules'] = self.matched_rules

        if self.mcp_id is not None:
            result['McpId'] = self.mcp_id

        if self.product_code is not None:
            result['ProductCode'] = self.product_code

        if self.provider_id is not None:
            result['ProviderId'] = self.provider_id

        if self.provider_name is not None:
            result['ProviderName'] = self.provider_name

        if self.provider_name_cn is not None:
            result['ProviderNameCn'] = self.provider_name_cn

        if self.provider_name_en is not None:
            result['ProviderNameEn'] = self.provider_name_en

        if self.provider_type is not None:
            result['ProviderType'] = self.provider_type

        if self.recognition_evidence is not None:
            result['RecognitionEvidence'] = self.recognition_evidence.to_map()

        if self.recognition_status is not None:
            result['RecognitionStatus'] = self.recognition_status

        if self.risk_info is not None:
            result['RiskInfo'] = self.risk_info.to_map()

        if self.risk_level is not None:
            result['RiskLevel'] = self.risk_level

        if self.scan_id is not None:
            result['ScanId'] = self.scan_id

        if self.source_type is not None:
            result['SourceType'] = self.source_type

        if self.standard_sha_256 is not None:
            result['StandardSha256'] = self.standard_sha_256

        if self.transport is not None:
            result['Transport'] = self.transport

        if self.vendor is not None:
            result['Vendor'] = self.vendor

        if self.version is not None:
            result['Version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessType') is not None:
            self.access_type = m.get('AccessType')

        if m.get('AgentId') is not None:
            self.agent_id = m.get('AgentId')

        if m.get('ConfigPath') is not None:
            self.config_path = m.get('ConfigPath')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Endpoint') is not None:
            self.endpoint = m.get('Endpoint')

        if m.get('EndpointType') is not None:
            self.endpoint_type = m.get('EndpointType')

        if m.get('FirstSeen') is not None:
            self.first_seen = m.get('FirstSeen')

        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('IdentityIdentifiers') is not None:
            temp_model = main_models.TypedAIAssetIdentityIdentifiers()
            self.identity_identifiers = temp_model.from_map(m.get('IdentityIdentifiers'))

        if m.get('InstallPath') is not None:
            self.install_path = m.get('InstallPath')

        if m.get('InstanceLocalId') is not None:
            self.instance_local_id = m.get('InstanceLocalId')

        if m.get('LastCheckTime') is not None:
            self.last_check_time = m.get('LastCheckTime')

        if m.get('LastDetectTaskId') is not None:
            self.last_detect_task_id = m.get('LastDetectTaskId')

        if m.get('LastSeen') is not None:
            self.last_seen = m.get('LastSeen')

        if m.get('MatchedRules') is not None:
            self.matched_rules = m.get('MatchedRules')

        if m.get('McpId') is not None:
            self.mcp_id = m.get('McpId')

        if m.get('ProductCode') is not None:
            self.product_code = m.get('ProductCode')

        if m.get('ProviderId') is not None:
            self.provider_id = m.get('ProviderId')

        if m.get('ProviderName') is not None:
            self.provider_name = m.get('ProviderName')

        if m.get('ProviderNameCn') is not None:
            self.provider_name_cn = m.get('ProviderNameCn')

        if m.get('ProviderNameEn') is not None:
            self.provider_name_en = m.get('ProviderNameEn')

        if m.get('ProviderType') is not None:
            self.provider_type = m.get('ProviderType')

        if m.get('RecognitionEvidence') is not None:
            temp_model = main_models.TypedAIAssetRecognitionEvidence()
            self.recognition_evidence = temp_model.from_map(m.get('RecognitionEvidence'))

        if m.get('RecognitionStatus') is not None:
            self.recognition_status = m.get('RecognitionStatus')

        if m.get('RiskInfo') is not None:
            temp_model = main_models.TypedAIAssetRiskInfo()
            self.risk_info = temp_model.from_map(m.get('RiskInfo'))

        if m.get('RiskLevel') is not None:
            self.risk_level = m.get('RiskLevel')

        if m.get('ScanId') is not None:
            self.scan_id = m.get('ScanId')

        if m.get('SourceType') is not None:
            self.source_type = m.get('SourceType')

        if m.get('StandardSha256') is not None:
            self.standard_sha_256 = m.get('StandardSha256')

        if m.get('Transport') is not None:
            self.transport = m.get('Transport')

        if m.get('Vendor') is not None:
            self.vendor = m.get('Vendor')

        if m.get('Version') is not None:
            self.version = m.get('Version')

        return self

class TypedAIAssetRiskInfo(DaraModel):
    def __init__(
        self,
        high_risk_cnt: int = None,
        low_risk_cnt: int = None,
        medium_risk_cnt: int = None,
    ):
        self.high_risk_cnt = high_risk_cnt
        self.low_risk_cnt = low_risk_cnt
        self.medium_risk_cnt = medium_risk_cnt

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.high_risk_cnt is not None:
            result['highRiskCnt'] = self.high_risk_cnt

        if self.low_risk_cnt is not None:
            result['lowRiskCnt'] = self.low_risk_cnt

        if self.medium_risk_cnt is not None:
            result['mediumRiskCnt'] = self.medium_risk_cnt

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('highRiskCnt') is not None:
            self.high_risk_cnt = m.get('highRiskCnt')

        if m.get('lowRiskCnt') is not None:
            self.low_risk_cnt = m.get('lowRiskCnt')

        if m.get('mediumRiskCnt') is not None:
            self.medium_risk_cnt = m.get('mediumRiskCnt')

        return self

class TypedAIAssetRecognitionEvidence(DaraModel):
    def __init__(
        self,
        agent_declaration: List[main_models.TypedAIAssetRecognitionEvidenceAgentDeclaration] = None,
        autonomous_execution: List[main_models.TypedAIAssetRecognitionEvidenceAutonomousExecution] = None,
        model_call: List[main_models.TypedAIAssetRecognitionEvidenceModelCall] = None,
        state_management: List[main_models.TypedAIAssetRecognitionEvidenceStateManagement] = None,
        tool_call: List[main_models.TypedAIAssetRecognitionEvidenceToolCall] = None,
    ):
        self.agent_declaration = agent_declaration
        self.autonomous_execution = autonomous_execution
        self.model_call = model_call
        self.state_management = state_management
        self.tool_call = tool_call

    def validate(self):
        if self.agent_declaration:
            for v1 in self.agent_declaration:
                 if v1:
                    v1.validate()
        if self.autonomous_execution:
            for v1 in self.autonomous_execution:
                 if v1:
                    v1.validate()
        if self.model_call:
            for v1 in self.model_call:
                 if v1:
                    v1.validate()
        if self.state_management:
            for v1 in self.state_management:
                 if v1:
                    v1.validate()
        if self.tool_call:
            for v1 in self.tool_call:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['agent_declaration'] = []
        if self.agent_declaration is not None:
            for k1 in self.agent_declaration:
                result['agent_declaration'].append(k1.to_map() if k1 else None)

        result['autonomous_execution'] = []
        if self.autonomous_execution is not None:
            for k1 in self.autonomous_execution:
                result['autonomous_execution'].append(k1.to_map() if k1 else None)

        result['model_call'] = []
        if self.model_call is not None:
            for k1 in self.model_call:
                result['model_call'].append(k1.to_map() if k1 else None)

        result['state_management'] = []
        if self.state_management is not None:
            for k1 in self.state_management:
                result['state_management'].append(k1.to_map() if k1 else None)

        result['tool_call'] = []
        if self.tool_call is not None:
            for k1 in self.tool_call:
                result['tool_call'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.agent_declaration = []
        if m.get('agent_declaration') is not None:
            for k1 in m.get('agent_declaration'):
                temp_model = main_models.TypedAIAssetRecognitionEvidenceAgentDeclaration()
                self.agent_declaration.append(temp_model.from_map(k1))

        self.autonomous_execution = []
        if m.get('autonomous_execution') is not None:
            for k1 in m.get('autonomous_execution'):
                temp_model = main_models.TypedAIAssetRecognitionEvidenceAutonomousExecution()
                self.autonomous_execution.append(temp_model.from_map(k1))

        self.model_call = []
        if m.get('model_call') is not None:
            for k1 in m.get('model_call'):
                temp_model = main_models.TypedAIAssetRecognitionEvidenceModelCall()
                self.model_call.append(temp_model.from_map(k1))

        self.state_management = []
        if m.get('state_management') is not None:
            for k1 in m.get('state_management'):
                temp_model = main_models.TypedAIAssetRecognitionEvidenceStateManagement()
                self.state_management.append(temp_model.from_map(k1))

        self.tool_call = []
        if m.get('tool_call') is not None:
            for k1 in m.get('tool_call'):
                temp_model = main_models.TypedAIAssetRecognitionEvidenceToolCall()
                self.tool_call.append(temp_model.from_map(k1))

        return self

class TypedAIAssetRecognitionEvidenceToolCall(DaraModel):
    def __init__(
        self,
        content: str = None,
        source_path: str = None,
    ):
        self.content = content
        self.source_path = source_path

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content is not None:
            result['content'] = self.content

        if self.source_path is not None:
            result['source_path'] = self.source_path

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('content') is not None:
            self.content = m.get('content')

        if m.get('source_path') is not None:
            self.source_path = m.get('source_path')

        return self

class TypedAIAssetRecognitionEvidenceStateManagement(DaraModel):
    def __init__(
        self,
        content: str = None,
        source_path: str = None,
    ):
        self.content = content
        self.source_path = source_path

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content is not None:
            result['content'] = self.content

        if self.source_path is not None:
            result['source_path'] = self.source_path

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('content') is not None:
            self.content = m.get('content')

        if m.get('source_path') is not None:
            self.source_path = m.get('source_path')

        return self

class TypedAIAssetRecognitionEvidenceModelCall(DaraModel):
    def __init__(
        self,
        content: str = None,
        source_path: str = None,
    ):
        self.content = content
        self.source_path = source_path

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content is not None:
            result['content'] = self.content

        if self.source_path is not None:
            result['source_path'] = self.source_path

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('content') is not None:
            self.content = m.get('content')

        if m.get('source_path') is not None:
            self.source_path = m.get('source_path')

        return self

class TypedAIAssetRecognitionEvidenceAutonomousExecution(DaraModel):
    def __init__(
        self,
        content: str = None,
        source_path: str = None,
    ):
        self.content = content
        self.source_path = source_path

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content is not None:
            result['content'] = self.content

        if self.source_path is not None:
            result['source_path'] = self.source_path

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('content') is not None:
            self.content = m.get('content')

        if m.get('source_path') is not None:
            self.source_path = m.get('source_path')

        return self

class TypedAIAssetRecognitionEvidenceAgentDeclaration(DaraModel):
    def __init__(
        self,
        content: str = None,
        source_path: str = None,
    ):
        self.content = content
        self.source_path = source_path

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content is not None:
            result['content'] = self.content

        if self.source_path is not None:
            result['source_path'] = self.source_path

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('content') is not None:
            self.content = m.get('content')

        if m.get('source_path') is not None:
            self.source_path = m.get('source_path')

        return self

class TypedAIAssetIdentityIdentifiers(DaraModel):
    def __init__(
        self,
        desktop_manifest_name: List[str] = None,
        jetbrains_plugin_id: List[str] = None,
        macos_bundle_id: List[str] = None,
        npm_package: List[str] = None,
        pe_product_identity: List[main_models.TypedAIAssetIdentityIdentifiersPeProductIdentity] = None,
        pypi_package: List[str] = None,
        vscode_extension_id: List[str] = None,
        windows_appx_identity: List[main_models.TypedAIAssetIdentityIdentifiersWindowsAppxIdentity] = None,
        windows_package_family_name: List[str] = None,
    ):
        self.desktop_manifest_name = desktop_manifest_name
        self.jetbrains_plugin_id = jetbrains_plugin_id
        self.macos_bundle_id = macos_bundle_id
        self.npm_package = npm_package
        self.pe_product_identity = pe_product_identity
        self.pypi_package = pypi_package
        self.vscode_extension_id = vscode_extension_id
        self.windows_appx_identity = windows_appx_identity
        self.windows_package_family_name = windows_package_family_name

    def validate(self):
        if self.pe_product_identity:
            for v1 in self.pe_product_identity:
                 if v1:
                    v1.validate()
        if self.windows_appx_identity:
            for v1 in self.windows_appx_identity:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.desktop_manifest_name is not None:
            result['desktop_manifest_name'] = self.desktop_manifest_name

        if self.jetbrains_plugin_id is not None:
            result['jetbrains_plugin_id'] = self.jetbrains_plugin_id

        if self.macos_bundle_id is not None:
            result['macos_bundle_id'] = self.macos_bundle_id

        if self.npm_package is not None:
            result['npm_package'] = self.npm_package

        result['pe_product_identity'] = []
        if self.pe_product_identity is not None:
            for k1 in self.pe_product_identity:
                result['pe_product_identity'].append(k1.to_map() if k1 else None)

        if self.pypi_package is not None:
            result['pypi_package'] = self.pypi_package

        if self.vscode_extension_id is not None:
            result['vscode_extension_id'] = self.vscode_extension_id

        result['windows_appx_identity'] = []
        if self.windows_appx_identity is not None:
            for k1 in self.windows_appx_identity:
                result['windows_appx_identity'].append(k1.to_map() if k1 else None)

        if self.windows_package_family_name is not None:
            result['windows_package_family_name'] = self.windows_package_family_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('desktop_manifest_name') is not None:
            self.desktop_manifest_name = m.get('desktop_manifest_name')

        if m.get('jetbrains_plugin_id') is not None:
            self.jetbrains_plugin_id = m.get('jetbrains_plugin_id')

        if m.get('macos_bundle_id') is not None:
            self.macos_bundle_id = m.get('macos_bundle_id')

        if m.get('npm_package') is not None:
            self.npm_package = m.get('npm_package')

        self.pe_product_identity = []
        if m.get('pe_product_identity') is not None:
            for k1 in m.get('pe_product_identity'):
                temp_model = main_models.TypedAIAssetIdentityIdentifiersPeProductIdentity()
                self.pe_product_identity.append(temp_model.from_map(k1))

        if m.get('pypi_package') is not None:
            self.pypi_package = m.get('pypi_package')

        if m.get('vscode_extension_id') is not None:
            self.vscode_extension_id = m.get('vscode_extension_id')

        self.windows_appx_identity = []
        if m.get('windows_appx_identity') is not None:
            for k1 in m.get('windows_appx_identity'):
                temp_model = main_models.TypedAIAssetIdentityIdentifiersWindowsAppxIdentity()
                self.windows_appx_identity.append(temp_model.from_map(k1))

        if m.get('windows_package_family_name') is not None:
            self.windows_package_family_name = m.get('windows_package_family_name')

        return self

class TypedAIAssetIdentityIdentifiersWindowsAppxIdentity(DaraModel):
    def __init__(
        self,
        name: str = None,
        publisher: str = None,
    ):
        self.name = name
        self.publisher = publisher

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.name is not None:
            result['name'] = self.name

        if self.publisher is not None:
            result['publisher'] = self.publisher

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('publisher') is not None:
            self.publisher = m.get('publisher')

        return self

class TypedAIAssetIdentityIdentifiersPeProductIdentity(DaraModel):
    def __init__(
        self,
        company_name: str = None,
        product_name: str = None,
    ):
        self.company_name = company_name
        self.product_name = product_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.company_name is not None:
            result['company_name'] = self.company_name

        if self.product_name is not None:
            result['product_name'] = self.product_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('company_name') is not None:
            self.company_name = m.get('company_name')

        if m.get('product_name') is not None:
            self.product_name = m.get('product_name')

        return self

