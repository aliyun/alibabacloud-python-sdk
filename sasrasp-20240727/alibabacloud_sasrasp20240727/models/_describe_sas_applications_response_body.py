# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sasrasp20240727 import models as main_models
from darabonba.model import DaraModel

class DescribeSasApplicationsResponseBody(DaraModel):
    def __init__(
        self,
        applications: List[main_models.DescribeSasApplicationsResponseBodyApplications] = None,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
        total_count: int = None,
    ):
        # The application information.
        self.applications = applications
        # This parameter is not returned currently.
        self.max_results = max_results
        # This parameter is not returned currently.
        self.next_token = next_token
        # The unique request ID.
        self.request_id = request_id
        # The total number of application groups that meet the query conditions. If a sort field is specified, TotalCount still returns the total number of matched application groups.
        self.total_count = total_count

    def validate(self):
        if self.applications:
            for v1 in self.applications:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Applications'] = []
        if self.applications is not None:
            for k1 in self.applications:
                result['Applications'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.applications = []
        if m.get('Applications') is not None:
            for k1 in m.get('Applications'):
                temp_model = main_models.DescribeSasApplicationsResponseBodyApplications()
                self.applications.append(temp_model.from_map(k1))

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class DescribeSasApplicationsResponseBodyApplications(DaraModel):
    def __init__(
        self,
        application_config: main_models.DescribeSasApplicationsResponseBodyApplicationsApplicationConfig = None,
        application_id: str = None,
        application_name: str = None,
        application_note: str = None,
        rasp_type: str = None,
    ):
        # The application configuration.
        self.application_config = application_config
        # The application ID.
        self.application_id = application_id
        # The name of the application group.
        self.application_name = application_name
        # The remark.
        self.application_note = application_note
        # The application language.
        self.rasp_type = rasp_type

    def validate(self):
        if self.application_config:
            self.application_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.application_config is not None:
            result['ApplicationConfig'] = self.application_config.to_map()

        if self.application_id is not None:
            result['ApplicationId'] = self.application_id

        if self.application_name is not None:
            result['ApplicationName'] = self.application_name

        if self.application_note is not None:
            result['ApplicationNote'] = self.application_note

        if self.rasp_type is not None:
            result['RaspType'] = self.rasp_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ApplicationConfig') is not None:
            temp_model = main_models.DescribeSasApplicationsResponseBodyApplicationsApplicationConfig()
            self.application_config = temp_model.from_map(m.get('ApplicationConfig'))

        if m.get('ApplicationId') is not None:
            self.application_id = m.get('ApplicationId')

        if m.get('ApplicationName') is not None:
            self.application_name = m.get('ApplicationName')

        if m.get('ApplicationNote') is not None:
            self.application_note = m.get('ApplicationNote')

        if m.get('RaspType') is not None:
            self.rasp_type = m.get('RaspType')

        return self

class DescribeSasApplicationsResponseBodyApplicationsApplicationConfig(DaraModel):
    def __init__(
        self,
        check_timeout: int = None,
        check_types: List[str] = None,
        close_mem: bool = None,
        close_mem_enable: str = None,
        close_weak: bool = None,
        close_weak_enable: str = None,
        custom_header: str = None,
        dubbo_enable: bool = None,
        monitor_cpu_max: int = None,
        monitor_enable: bool = None,
        monitor_jvm_memory_available_min: int = None,
        monitor_jvm_memory_percent_max: int = None,
        multipart_hardening: bool = None,
        protection_mode: str = None,
        protection_switch: bool = None,
        rule_group_id: str = None,
        urlcheck_timeout: int = None,
        whitelist_aiswitch: bool = None,
    ):
        # The detection timeout period. Unit: milliseconds.
        self.check_timeout = check_timeout
        # The check types.
        self.check_types = check_types
        # Specifies whether to disable in-memory webshell detection. This parameter applies only to Java applications. Valid values:
        # - true: Disable detection.
        # - false: Enable detection.
        self.close_mem = close_mem
        # Specifies whether to disable in-memory webshell detection. This parameter applies only to Java applications. Valid values:
        # - true: Disable detection.
        # - false: Enable detection.
        self.close_mem_enable = close_mem_enable
        # Specifies whether to disable weakness detection. This parameter applies only to Java application groups. Valid values:
        # - true: Disable detection.
        # - false: Enable detection.
        self.close_weak = close_weak
        # Specifies whether to disable weakness detection. This parameter applies only to Java application groups. Valid values:
        # - true: Disable detection.
        # - false: Enable detection.
        self.close_weak_enable = close_weak_enable
        # The method used to determine the source IP address. A value of default indicates that the default request header configuration is used.
        self.custom_header = custom_header
        # Specifies whether to enable the Java RASP probe to detect the Dubbo protocol. This parameter applies only to Java applications. Valid values:
        # - true: Enabled.
        # - false: Disabled.
        self.dubbo_enable = dubbo_enable
        # The maximum CPU usage ratio in the host or container environment.
        self.monitor_cpu_max = monitor_cpu_max
        # The runtime circuit breaking configuration switch. Valid values:
        # - true: Enabled.
        # - false: Disabled.
        self.monitor_enable = monitor_enable
        # The lower limit of the remaining JVM heap memory that triggers runtime circuit breaking. Unit: MB.
        self.monitor_jvm_memory_available_min = monitor_jvm_memory_available_min
        # The maximum percentage of JVM memory usage to monitor. The value is an integer percentage. For example, 95 indicates 95%.
        self.monitor_jvm_memory_percent_max = monitor_jvm_memory_percent_max
        # The PHP multipart hardening switch. This parameter applies only to PHP application groups. Valid values:
        # - true: Enabled.
        # - false: Disabled.
        self.multipart_hardening = multipart_hardening
        # The protection pattern. Valid values:
        # - monitor: Monitoring.
        # - block: Blocking.
        self.protection_mode = protection_mode
        # The protection status. Valid values:
        # - true: Enabled.
        # - false: Disabled.
        self.protection_switch = protection_switch
        # The ID of the mitigation policies group.
        self.rule_group_id = rule_group_id
        # The URL request timeout period. Unit: milliseconds. Default value: 200.
        self.urlcheck_timeout = urlcheck_timeout
        # The intelligent whitelisting switch. After this feature is enabled, the large language model can automatically generate intelligent whitelists for alerts generated by the application group to assist in protection. Valid values:
        # - true: Enabled.
        # - false: Disabled.
        self.whitelist_aiswitch = whitelist_aiswitch

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.check_timeout is not None:
            result['CheckTimeout'] = self.check_timeout

        if self.check_types is not None:
            result['CheckTypes'] = self.check_types

        if self.close_mem is not None:
            result['CloseMem'] = self.close_mem

        if self.close_mem_enable is not None:
            result['CloseMemEnable'] = self.close_mem_enable

        if self.close_weak is not None:
            result['CloseWeak'] = self.close_weak

        if self.close_weak_enable is not None:
            result['CloseWeakEnable'] = self.close_weak_enable

        if self.custom_header is not None:
            result['CustomHeader'] = self.custom_header

        if self.dubbo_enable is not None:
            result['DubboEnable'] = self.dubbo_enable

        if self.monitor_cpu_max is not None:
            result['MonitorCpuMax'] = self.monitor_cpu_max

        if self.monitor_enable is not None:
            result['MonitorEnable'] = self.monitor_enable

        if self.monitor_jvm_memory_available_min is not None:
            result['MonitorJvmMemoryAvailableMin'] = self.monitor_jvm_memory_available_min

        if self.monitor_jvm_memory_percent_max is not None:
            result['MonitorJvmMemoryPercentMax'] = self.monitor_jvm_memory_percent_max

        if self.multipart_hardening is not None:
            result['MultipartHardening'] = self.multipart_hardening

        if self.protection_mode is not None:
            result['ProtectionMode'] = self.protection_mode

        if self.protection_switch is not None:
            result['ProtectionSwitch'] = self.protection_switch

        if self.rule_group_id is not None:
            result['RuleGroupId'] = self.rule_group_id

        if self.urlcheck_timeout is not None:
            result['URLCheckTimeout'] = self.urlcheck_timeout

        if self.whitelist_aiswitch is not None:
            result['WhitelistAISwitch'] = self.whitelist_aiswitch

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CheckTimeout') is not None:
            self.check_timeout = m.get('CheckTimeout')

        if m.get('CheckTypes') is not None:
            self.check_types = m.get('CheckTypes')

        if m.get('CloseMem') is not None:
            self.close_mem = m.get('CloseMem')

        if m.get('CloseMemEnable') is not None:
            self.close_mem_enable = m.get('CloseMemEnable')

        if m.get('CloseWeak') is not None:
            self.close_weak = m.get('CloseWeak')

        if m.get('CloseWeakEnable') is not None:
            self.close_weak_enable = m.get('CloseWeakEnable')

        if m.get('CustomHeader') is not None:
            self.custom_header = m.get('CustomHeader')

        if m.get('DubboEnable') is not None:
            self.dubbo_enable = m.get('DubboEnable')

        if m.get('MonitorCpuMax') is not None:
            self.monitor_cpu_max = m.get('MonitorCpuMax')

        if m.get('MonitorEnable') is not None:
            self.monitor_enable = m.get('MonitorEnable')

        if m.get('MonitorJvmMemoryAvailableMin') is not None:
            self.monitor_jvm_memory_available_min = m.get('MonitorJvmMemoryAvailableMin')

        if m.get('MonitorJvmMemoryPercentMax') is not None:
            self.monitor_jvm_memory_percent_max = m.get('MonitorJvmMemoryPercentMax')

        if m.get('MultipartHardening') is not None:
            self.multipart_hardening = m.get('MultipartHardening')

        if m.get('ProtectionMode') is not None:
            self.protection_mode = m.get('ProtectionMode')

        if m.get('ProtectionSwitch') is not None:
            self.protection_switch = m.get('ProtectionSwitch')

        if m.get('RuleGroupId') is not None:
            self.rule_group_id = m.get('RuleGroupId')

        if m.get('URLCheckTimeout') is not None:
            self.urlcheck_timeout = m.get('URLCheckTimeout')

        if m.get('WhitelistAISwitch') is not None:
            self.whitelist_aiswitch = m.get('WhitelistAISwitch')

        return self

