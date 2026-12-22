# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SearchCloudGtmInstanceConfigsRequest(DaraModel):
    def __init__(
        self,
        accept_language: str = None,
        available_status: str = None,
        client_token: str = None,
        enable_status: str = None,
        health_status: str = None,
        instance_id: str = None,
        page_number: int = None,
        page_size: int = None,
        remark: str = None,
        schedule_domain_name: str = None,
        schedule_zone_name: str = None,
    ):
        # The language of the returned results. Valid values:
        # 
        # - zh-CN: Chinese.
        # 
        # - en-US: English. This is the default value.
        self.accept_language = accept_language
        # The service availability status of the domain name instance. Valid values:
        # 
        # - available: Available. The domain name is **enabled** and its health status is **normal**. The service availability status of the access domain name is **available**.
        # 
        # - unavailable: Unavailable. The domain name is **disabled** or its health status is **exceptional**. The service availability status of the access domain name is **unavailable**.
        self.available_status = available_status
        # The client token that is used to ensure the idempotence of the request. You can customize the token value, but you must ensure that it is unique across different requests. The token can be up to 64 ASCII characters in length.
        self.client_token = client_token
        # The enablement status of the domain name instance. Valid values:
        # 
        # - enable: The instance is enabled, and the intelligent scheduling policy of the GTM instance takes effect.
        # 
        # - disable: The instance is disabled, and the intelligent scheduling policy of the GTM instance is unavailable.
        self.enable_status = enable_status
        # The health status of the domain name instance. Valid values:
        # 
        # - ok: Normal. All address pools referenced by the access domain name are available.
        # 
        # - ok_alert: Warning. Some address pools referenced by the access domain name are unavailable. In this state, available address pools are resolved normally, and unavailable address pools stop being resolved.
        # 
        # - exceptional: Exceptional. All address pools referenced by the access domain name are unavailable. In this case, addresses from the non-empty address pool with the smallest sequence number referenced by the instance are used for fallback resolution to help clients obtain resolution results as much as possible.
        self.health_status = health_status
        # The instance ID of the Global Traffic Manager (GTM) 3.0.
        self.instance_id = instance_id
        # The page number. Pages start from 1. Default value: 1.
        # 
        # This parameter is required.
        self.page_number = page_number
        # The paging Settings for the number of entries to return on each page in a paged query. Maximum value: **100**. Default value: **20**.
        # 
        # This parameter is required.
        self.page_size = page_size
        # The remark of the domain name instance.
        self.remark = remark
        # The GTM access domain name. The format is the host record of the access domain name (the value of the ScheduleHostname parameter) plus the root domain or subdomain (the value of the ScheduleZoneName parameter).
        self.schedule_domain_name = schedule_domain_name
        # The root domain (such as example.com) or subdomain (such as a.example.com) of the GTM access domain name. In most cases, this is a domain name hosted in the authoritative resolution of the Alibaba Cloud DNS parse console under the account to which the GTM instance belongs.
        self.schedule_zone_name = schedule_zone_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.accept_language is not None:
            result['AcceptLanguage'] = self.accept_language

        if self.available_status is not None:
            result['AvailableStatus'] = self.available_status

        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.enable_status is not None:
            result['EnableStatus'] = self.enable_status

        if self.health_status is not None:
            result['HealthStatus'] = self.health_status

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.remark is not None:
            result['Remark'] = self.remark

        if self.schedule_domain_name is not None:
            result['ScheduleDomainName'] = self.schedule_domain_name

        if self.schedule_zone_name is not None:
            result['ScheduleZoneName'] = self.schedule_zone_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AcceptLanguage') is not None:
            self.accept_language = m.get('AcceptLanguage')

        if m.get('AvailableStatus') is not None:
            self.available_status = m.get('AvailableStatus')

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('EnableStatus') is not None:
            self.enable_status = m.get('EnableStatus')

        if m.get('HealthStatus') is not None:
            self.health_status = m.get('HealthStatus')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('Remark') is not None:
            self.remark = m.get('Remark')

        if m.get('ScheduleDomainName') is not None:
            self.schedule_domain_name = m.get('ScheduleDomainName')

        if m.get('ScheduleZoneName') is not None:
            self.schedule_zone_name = m.get('ScheduleZoneName')

        return self

