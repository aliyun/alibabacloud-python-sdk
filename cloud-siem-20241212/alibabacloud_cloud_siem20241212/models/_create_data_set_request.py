# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cloud_siem20241212 import models as main_models
from darabonba.model import DaraModel

class CreateDataSetRequest(DaraModel):
    def __init__(
        self,
        data_set_description: str = None,
        data_set_field_key_name: str = None,
        data_set_field_names: str = None,
        data_set_file_name: str = None,
        data_set_name: str = None,
        data_set_status: int = None,
        data_set_type: str = None,
        ip_whitelist_recognizers: List[main_models.CreateDataSetRequestIpWhitelistRecognizers] = None,
        lang: str = None,
        region_id: str = None,
        role_for: int = None,
    ):
        # The description of the dataset.
        self.data_set_description = data_set_description
        # The name of the unique key for the dataset.
        # 
        # This parameter is required.
        self.data_set_field_key_name = data_set_field_key_name
        # The JSON string array used to create an empty dataset. The array can contain up to 10 unique fields and must include DataSetFieldKeyName. This parameter is required if no file is uploaded.
        self.data_set_field_names = data_set_field_names
        # The name of the uploaded dataset file.
        self.data_set_file_name = data_set_file_name
        # The name of the dataset.
        # 
        # This parameter is required.
        self.data_set_name = data_set_name
        # The status of the dataset. Valid values:
        # - 0: Deleted.
        # - 1: Enabled.
        self.data_set_status = data_set_status
        # The type of the dataset. Valid values:
        # - custom: Custom.
        # - preset: Preset.
        self.data_set_type = data_set_type
        # The list of recognizers.
        self.ip_whitelist_recognizers = ip_whitelist_recognizers
        # The language of the response message. Valid values:
        # - **zh** (default): Chinese.
        # - **en**: English.
        # Note: This parameter is actually required. If it is omitted, the API returns a 400 error: "The specified Lang can not be empty."
        self.lang = lang
        # The region where the data management center of Threat Analysis is located. Select the region of the management center based on the region where your assets are located. Valid values:
        # - cn-hangzhou: Assets are located in the Chinese mainland.
        # - ap-southeast-1: Assets are located outside the Chinese mainland.
        self.region_id = region_id
        # The ID of the user whose perspective the administrator switches to.
        self.role_for = role_for

    def validate(self):
        if self.ip_whitelist_recognizers:
            for v1 in self.ip_whitelist_recognizers:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data_set_description is not None:
            result['DataSetDescription'] = self.data_set_description

        if self.data_set_field_key_name is not None:
            result['DataSetFieldKeyName'] = self.data_set_field_key_name

        if self.data_set_field_names is not None:
            result['DataSetFieldNames'] = self.data_set_field_names

        if self.data_set_file_name is not None:
            result['DataSetFileName'] = self.data_set_file_name

        if self.data_set_name is not None:
            result['DataSetName'] = self.data_set_name

        if self.data_set_status is not None:
            result['DataSetStatus'] = self.data_set_status

        if self.data_set_type is not None:
            result['DataSetType'] = self.data_set_type

        result['IpWhitelistRecognizers'] = []
        if self.ip_whitelist_recognizers is not None:
            for k1 in self.ip_whitelist_recognizers:
                result['IpWhitelistRecognizers'].append(k1.to_map() if k1 else None)

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.role_for is not None:
            result['RoleFor'] = self.role_for

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DataSetDescription') is not None:
            self.data_set_description = m.get('DataSetDescription')

        if m.get('DataSetFieldKeyName') is not None:
            self.data_set_field_key_name = m.get('DataSetFieldKeyName')

        if m.get('DataSetFieldNames') is not None:
            self.data_set_field_names = m.get('DataSetFieldNames')

        if m.get('DataSetFileName') is not None:
            self.data_set_file_name = m.get('DataSetFileName')

        if m.get('DataSetName') is not None:
            self.data_set_name = m.get('DataSetName')

        if m.get('DataSetStatus') is not None:
            self.data_set_status = m.get('DataSetStatus')

        if m.get('DataSetType') is not None:
            self.data_set_type = m.get('DataSetType')

        self.ip_whitelist_recognizers = []
        if m.get('IpWhitelistRecognizers') is not None:
            for k1 in m.get('IpWhitelistRecognizers'):
                temp_model = main_models.CreateDataSetRequestIpWhitelistRecognizers()
                self.ip_whitelist_recognizers.append(temp_model.from_map(k1))

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('RoleFor') is not None:
            self.role_for = m.get('RoleFor')

        return self

class CreateDataSetRequestIpWhitelistRecognizers(DaraModel):
    def __init__(
        self,
        auto_recognize_status: str = None,
        ip_whitelist_recognizer_type: str = None,
        recognize_scope: str = None,
    ):
        # The status of automatic recognition. Valid values:
        # - enabled: Enabled.
        # - disabled: Disabled.
        self.auto_recognize_status = auto_recognize_status
        # The type of IP address recognized by the recognizer. Valid values:
        # - sas_vulnerability_scanner_ip: the IP addresses of the Security Center vulnerability web scanner.
        # - waf_back_source_ip: the back-to-origin IP addresses of Web Application Firewall (WAF).
        # - ddos_back_source_ip: the back-to-origin IP addresses of Anti-DDoS.
        # - esa_back_source_ip: the back-to-origin IP addresses of Edge Secure Acceleration (ESA) nodes.
        # - ecs_public_ip: the public IP addresses of Elastic Compute Service (ECS) instances.
        # - slb_public_ip: the public IP addresses of load balancing SLB instances.
        # - vpc_eip: the elastic IP addresses (EIPs).
        # - cdn_back_source_ip: the back-to-origin IP addresses of Alibaba Cloud Content Delivery Network (CDN).
        # - ga_back_source_ip: the back-to-origin IP addresses of Global Accelerator (GA).
        self.ip_whitelist_recognizer_type = ip_whitelist_recognizer_type
        # The scope of recognition. Valid values:
        # - current_account: Only the current account.
        # - rd_accounts: Accounts in the resource directory.
        self.recognize_scope = recognize_scope

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auto_recognize_status is not None:
            result['AutoRecognizeStatus'] = self.auto_recognize_status

        if self.ip_whitelist_recognizer_type is not None:
            result['IpWhitelistRecognizerType'] = self.ip_whitelist_recognizer_type

        if self.recognize_scope is not None:
            result['RecognizeScope'] = self.recognize_scope

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AutoRecognizeStatus') is not None:
            self.auto_recognize_status = m.get('AutoRecognizeStatus')

        if m.get('IpWhitelistRecognizerType') is not None:
            self.ip_whitelist_recognizer_type = m.get('IpWhitelistRecognizerType')

        if m.get('RecognizeScope') is not None:
            self.recognize_scope = m.get('RecognizeScope')

        return self

