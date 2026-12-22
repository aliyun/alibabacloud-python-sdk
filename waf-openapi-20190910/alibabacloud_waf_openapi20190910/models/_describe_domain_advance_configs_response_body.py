# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_waf_openapi20190910 import models as main_models
from darabonba.model import DaraModel

class DescribeDomainAdvanceConfigsResponseBody(DaraModel):
    def __init__(
        self,
        domain_configs: List[main_models.DescribeDomainAdvanceConfigsResponseBodyDomainConfigs] = None,
        request_id: str = None,
    ):
        # The detailed configuration information of the domain names.
        self.domain_configs = domain_configs
        # The ID of the request.
        self.request_id = request_id

    def validate(self):
        if self.domain_configs:
            for v1 in self.domain_configs:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['DomainConfigs'] = []
        if self.domain_configs is not None:
            for k1 in self.domain_configs:
                result['DomainConfigs'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.domain_configs = []
        if m.get('DomainConfigs') is not None:
            for k1 in m.get('DomainConfigs'):
                temp_model = main_models.DescribeDomainAdvanceConfigsResponseBodyDomainConfigs()
                self.domain_configs.append(temp_model.from_map(k1))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class DescribeDomainAdvanceConfigsResponseBodyDomainConfigs(DaraModel):
    def __init__(
        self,
        domain: str = None,
        profile: main_models.DescribeDomainAdvanceConfigsResponseBodyDomainConfigsProfile = None,
    ):
        # The domain name.
        self.domain = domain
        # The domain configuration.
        self.profile = profile

    def validate(self):
        if self.profile:
            self.profile.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.domain is not None:
            result['Domain'] = self.domain

        if self.profile is not None:
            result['Profile'] = self.profile.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Domain') is not None:
            self.domain = m.get('Domain')

        if m.get('Profile') is not None:
            temp_model = main_models.DescribeDomainAdvanceConfigsResponseBodyDomainConfigsProfile()
            self.profile = temp_model.from_map(m.get('Profile'))

        return self

class DescribeDomainAdvanceConfigsResponseBodyDomainConfigsProfile(DaraModel):
    def __init__(
        self,
        cert_status: int = None,
        cluster_type: int = None,
        cname: str = None,
        exclusive_vip_status: int = None,
        gslbstatus: str = None,
        http_2port: List[int] = None,
        http_port: List[int] = None,
        https_port: List[int] = None,
        ipv_6status: int = None,
        resolved_type: int = None,
        rs: List[str] = None,
        vip_service_status: int = None,
    ):
        # The certificate status, which indicates the HTTPS protocol status. Valid values:
        # 
        # - **0**: abnormal, such as no certificate uploaded or the uploaded certificate is invalid
        # 
        # - **1**: normal, which indicates that a valid certificate is uploaded
        self.cert_status = cert_status
        # The cluster type of the WAF instance. Valid values:
        # 
        # - **0** (default): physical cluster
        # 
        # - **1**: virtual cluster, which refers to a WAF exclusive cluster
        self.cluster_type = cluster_type
        # The CNAME address assigned by the WAF instance for the domain name configuration.
        self.cname = cname
        # Specifies whether an exclusive IP address is used. Valid values:
        # 
        # - **0**: no
        # 
        # - **1**: yes
        self.exclusive_vip_status = exclusive_vip_status
        # Specifies whether intelligent load balancing is enabled. Valid values:
        # 
        # - **off**: no
        # 
        # - **on**: yes
        self.gslbstatus = gslbstatus
        # The list of HTTP 2.0 ports.
        self.http_2port = http_2port
        # The list of HTTP ports.
        self.http_port = http_port
        # The list of HTTPS ports.
        self.https_port = https_port
        # Specifies whether IPv6 security protection is started. Valid values:
        # 
        # - **0**: shutdown
        # 
        # - **1**: started
        self.ipv_6status = ipv_6status
        # The type of the CNAME parse record. Valid values:
        # 
        # - **-1**: points to the origin server
        # 
        # - **0**: points to the IP address of the WAF instance
        # 
        # - **1**: points to the virtual cluster IP address of WAF
        self.resolved_type = resolved_type
        # The list of origin server addresses.
        self.rs = rs
        # The service status of the IP address of the WAF instance or the virtual cluster IP address of WAF that is currently in use. Valid values:
        # 
        # - **0**: normal
        # 
        # - **1**: scrubs traffic
        # 
        # - **2**: blackhole filtering status
        self.vip_service_status = vip_service_status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cert_status is not None:
            result['CertStatus'] = self.cert_status

        if self.cluster_type is not None:
            result['ClusterType'] = self.cluster_type

        if self.cname is not None:
            result['Cname'] = self.cname

        if self.exclusive_vip_status is not None:
            result['ExclusiveVipStatus'] = self.exclusive_vip_status

        if self.gslbstatus is not None:
            result['GSLBStatus'] = self.gslbstatus

        if self.http_2port is not None:
            result['Http2Port'] = self.http_2port

        if self.http_port is not None:
            result['HttpPort'] = self.http_port

        if self.https_port is not None:
            result['HttpsPort'] = self.https_port

        if self.ipv_6status is not None:
            result['Ipv6Status'] = self.ipv_6status

        if self.resolved_type is not None:
            result['ResolvedType'] = self.resolved_type

        if self.rs is not None:
            result['Rs'] = self.rs

        if self.vip_service_status is not None:
            result['VipServiceStatus'] = self.vip_service_status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CertStatus') is not None:
            self.cert_status = m.get('CertStatus')

        if m.get('ClusterType') is not None:
            self.cluster_type = m.get('ClusterType')

        if m.get('Cname') is not None:
            self.cname = m.get('Cname')

        if m.get('ExclusiveVipStatus') is not None:
            self.exclusive_vip_status = m.get('ExclusiveVipStatus')

        if m.get('GSLBStatus') is not None:
            self.gslbstatus = m.get('GSLBStatus')

        if m.get('Http2Port') is not None:
            self.http_2port = m.get('Http2Port')

        if m.get('HttpPort') is not None:
            self.http_port = m.get('HttpPort')

        if m.get('HttpsPort') is not None:
            self.https_port = m.get('HttpsPort')

        if m.get('Ipv6Status') is not None:
            self.ipv_6status = m.get('Ipv6Status')

        if m.get('ResolvedType') is not None:
            self.resolved_type = m.get('ResolvedType')

        if m.get('Rs') is not None:
            self.rs = m.get('Rs')

        if m.get('VipServiceStatus') is not None:
            self.vip_service_status = m.get('VipServiceStatus')

        return self

