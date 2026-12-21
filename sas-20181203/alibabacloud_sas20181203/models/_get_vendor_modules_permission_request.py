# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetVendorModulesPermissionRequest(DaraModel):
    def __init__(
        self,
        vendor: str = None,
    ):
        # The cloud provider identifier. Required. The value is validated against the provider enumeration in a case-insensitive manner. If the value is invalid, the error code -101 (InvalidParameter) is returned. Valid values:
        # - **ALIYUN**: Alibaba Cloud
        # - **OUT**: Off-cloud
        # - **IDC**: IDC
        # - **Tencent**: Tencent Cloud
        # - **HUAWEICLOUD**: Huawei Cloud
        # - **Azure**: Microsoft Azure
        # - **IMPORT**: Import
        # - **AWS**: AWS
        # - **TRIPARTITE**: Third-party
        # - **SAE**: SAE
        # - **PAI**: PAI
        # - **FLINK**: FLINK
        # - **CHAITIN**: Chaitin Technology
        # - **FORTINET**: Fortinet
        # - **THREATBOOK**: ThreatBook
        # - **APACHE**: APACHE
        # - **AWS_S3**: AWS_S3
        # - **SALESFORCE**: SALESFORCE
        # - **LARK**: LARK
        # - **AKAMAI**: AKAMAI
        # - **SERVICENOW**: SERVICENOW
        # - **ATLASSIAN**: ATLASSIAN
        # - **AZURE_BLOB**: AZURE_BLOB
        # - **WIZ**: Wiz
        # - **CROWDSTRIKE**: CROWDSTRIKE
        # - **OPENCTI**: OPENCTI
        # - **ECD**: WUYING Workspace
        # - **WUYING_WORKSTATION_JVS_CLAW**: WUYING Workstation
        # - **BM_LINGJUN**: Lingjun
        # - **SASE_EDR**: SASE_EDR
        # - **ACS**: ACS
        # - **VOLCENGINE**: Volcengine
        # - **RDS_CUSTOM**: Semi-managed RDS
        # - **google**: Google Cloud
        # - **StateCloud**: e-Surfing Cloud
        # - **BaiduCloud**: Baidu AI Cloud
        # - **UCloud**: UCloud
        # - **KingsoftCloud**: Kingsoft Cloud
        # - **OracleCloud**: Oracle Cloud
        # - **ALIYUN_ENS**: Alibaba Cloud ENS
        # - **Dify**: Dify
        # - **Bailian**: Bailian
        # - **PAIAgent**: PAIAgent
        # - **VolcanoCloud**: VolcanoCloud
        # - **OpenClaw**: OpenClaw
        # - **AgentRun**: AgentRun
        # Permission data is returned only for providers configured in the server-side permission configuration for multi-cloud authorization scenarios. For other valid values, the Data parameter is empty.
        # 
        # This parameter is required.
        self.vendor = vendor

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.vendor is not None:
            result['Vendor'] = self.vendor

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Vendor') is not None:
            self.vendor = m.get('Vendor')

        return self

