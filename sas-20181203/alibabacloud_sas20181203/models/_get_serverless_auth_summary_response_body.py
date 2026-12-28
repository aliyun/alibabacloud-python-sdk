# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_sas20181203 import models as main_models
from darabonba.model import DaraModel

class GetServerlessAuthSummaryResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetServerlessAuthSummaryResponseBodyData = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The returned data details.
        self.data = data
        # The ID of the request.
        self.request_id = request_id
        # Indicates whether the API call was successful. Valid values:
        # - **true**: Successful.
        # - **false**: Failed.
        self.success = success

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            temp_model = main_models.GetServerlessAuthSummaryResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class GetServerlessAuthSummaryResponseBodyData(DaraModel):
    def __init__(
        self,
        auto_bind: int = None,
        has_pre_bind_setting: bool = None,
        is_post_paid: bool = None,
        is_serverless_post_paid_valid: bool = None,
        post_paid_module_switch: str = None,
        post_paid_open_time: int = None,
        post_paid_status: int = None,
        postpaid_instance_id: str = None,
        region_id: str = None,
        total_bind_app_count: int = None,
        total_bind_core_count: int = None,
        total_bind_instance_count: int = None,
        total_un_bind_app_count: int = None,
        total_un_bind_core_count: int = None,
        total_un_bind_instance_count: int = None,
    ):
        # Specifies whether automatic binding is enabled. Valid values:
        # 
        # - **0**: Disabled.
        # - **1**: Enabled.
        self.auto_bind = auto_bind
        # Specifies whether pre-bound asset configurations exist. Pre-binding refers to the asset binding configurations selected in advance during purchase. Valid values:
        # - **0**: Does not exist.
        # - **1**: Exists.
        self.has_pre_bind_setting = has_pre_bind_setting
        # Specifies whether the instance is a pay-as-you-go instance. Valid values:
        # 
        # - **true**: Yes.
        # - **false**: No.
        self.is_post_paid = is_post_paid
        # The pay-as-you-go status of Serverless. Valid values:
        # - **true**: Active.
        # - **false**: Inactive.
        self.is_serverless_post_paid_valid = is_serverless_post_paid_valid
        # The pay-as-you-go module switch. Valid values:
        # 
        # - **VUL**: Vulnerability fixing module.
        # - **CSPM**: Cloud Security Posture Management (CSPM) module.
        # - **AGENTLESS**: Agentless detection module.
        # - **SERVERLESS**: Serverless security module.
        # - **CTDR**: Cloud Threat Detection and Response (CTDR) module.
        self.post_paid_module_switch = post_paid_module_switch
        # The time when the pay-as-you-go billing method was activated. Unit: milliseconds.
        self.post_paid_open_time = post_paid_open_time
        # The pay-as-you-go instance status. Valid values:
        # - **1**: Active.
        # - **2**: Stopped due to overdue payment.
        self.post_paid_status = post_paid_status
        # The pay-as-you-go instance ID.
        self.postpaid_instance_id = postpaid_instance_id
        # The region ID.
        self.region_id = region_id
        # The total number of bound applications.
        self.total_bind_app_count = total_bind_app_count
        # The total number of bound cores.
        self.total_bind_core_count = total_bind_core_count
        # The total number of bound instances.
        self.total_bind_instance_count = total_bind_instance_count
        # The total number of unbound applications.
        self.total_un_bind_app_count = total_un_bind_app_count
        # The total number of unbound cores.
        self.total_un_bind_core_count = total_un_bind_core_count
        # The total number of unbound instances.
        self.total_un_bind_instance_count = total_un_bind_instance_count

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auto_bind is not None:
            result['AutoBind'] = self.auto_bind

        if self.has_pre_bind_setting is not None:
            result['HasPreBindSetting'] = self.has_pre_bind_setting

        if self.is_post_paid is not None:
            result['IsPostPaid'] = self.is_post_paid

        if self.is_serverless_post_paid_valid is not None:
            result['IsServerlessPostPaidValid'] = self.is_serverless_post_paid_valid

        if self.post_paid_module_switch is not None:
            result['PostPaidModuleSwitch'] = self.post_paid_module_switch

        if self.post_paid_open_time is not None:
            result['PostPaidOpenTime'] = self.post_paid_open_time

        if self.post_paid_status is not None:
            result['PostPaidStatus'] = self.post_paid_status

        if self.postpaid_instance_id is not None:
            result['PostpaidInstanceId'] = self.postpaid_instance_id

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.total_bind_app_count is not None:
            result['TotalBindAppCount'] = self.total_bind_app_count

        if self.total_bind_core_count is not None:
            result['TotalBindCoreCount'] = self.total_bind_core_count

        if self.total_bind_instance_count is not None:
            result['TotalBindInstanceCount'] = self.total_bind_instance_count

        if self.total_un_bind_app_count is not None:
            result['TotalUnBindAppCount'] = self.total_un_bind_app_count

        if self.total_un_bind_core_count is not None:
            result['TotalUnBindCoreCount'] = self.total_un_bind_core_count

        if self.total_un_bind_instance_count is not None:
            result['TotalUnBindInstanceCount'] = self.total_un_bind_instance_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AutoBind') is not None:
            self.auto_bind = m.get('AutoBind')

        if m.get('HasPreBindSetting') is not None:
            self.has_pre_bind_setting = m.get('HasPreBindSetting')

        if m.get('IsPostPaid') is not None:
            self.is_post_paid = m.get('IsPostPaid')

        if m.get('IsServerlessPostPaidValid') is not None:
            self.is_serverless_post_paid_valid = m.get('IsServerlessPostPaidValid')

        if m.get('PostPaidModuleSwitch') is not None:
            self.post_paid_module_switch = m.get('PostPaidModuleSwitch')

        if m.get('PostPaidOpenTime') is not None:
            self.post_paid_open_time = m.get('PostPaidOpenTime')

        if m.get('PostPaidStatus') is not None:
            self.post_paid_status = m.get('PostPaidStatus')

        if m.get('PostpaidInstanceId') is not None:
            self.postpaid_instance_id = m.get('PostpaidInstanceId')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('TotalBindAppCount') is not None:
            self.total_bind_app_count = m.get('TotalBindAppCount')

        if m.get('TotalBindCoreCount') is not None:
            self.total_bind_core_count = m.get('TotalBindCoreCount')

        if m.get('TotalBindInstanceCount') is not None:
            self.total_bind_instance_count = m.get('TotalBindInstanceCount')

        if m.get('TotalUnBindAppCount') is not None:
            self.total_un_bind_app_count = m.get('TotalUnBindAppCount')

        if m.get('TotalUnBindCoreCount') is not None:
            self.total_un_bind_core_count = m.get('TotalUnBindCoreCount')

        if m.get('TotalUnBindInstanceCount') is not None:
            self.total_un_bind_instance_count = m.get('TotalUnBindInstanceCount')

        return self

