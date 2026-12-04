# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sas20181203 import models as main_models
from darabonba.model import DaraModel

class GetCheckCountStatisticResponseBody(DaraModel):
    def __init__(
        self,
        check_count_statistic_dto: main_models.GetCheckCountStatisticResponseBodyCheckCountStatisticDTO = None,
        request_id: str = None,
    ):
        # The list of statistical results for risk items.
        self.check_count_statistic_dto = check_count_statistic_dto
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.check_count_statistic_dto:
            self.check_count_statistic_dto.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.check_count_statistic_dto is not None:
            result['CheckCountStatisticDTO'] = self.check_count_statistic_dto.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CheckCountStatisticDTO') is not None:
            temp_model = main_models.GetCheckCountStatisticResponseBodyCheckCountStatisticDTO()
            self.check_count_statistic_dto = temp_model.from_map(m.get('CheckCountStatisticDTO'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetCheckCountStatisticResponseBodyCheckCountStatisticDTO(DaraModel):
    def __init__(
        self,
        check_count_statistic_items: List[main_models.GetCheckCountStatisticResponseBodyCheckCountStatisticDTOCheckCountStatisticItems] = None,
        statistic_type: str = None,
    ):
        # The statistical results for risk items.
        self.check_count_statistic_items = check_count_statistic_items
        # The data statistics type. Valid values:
        # - **user**: The top 5 over-authorized users.
        # - **role**: The top 5 over-authorized roles.
        # - **instance**: The top 5 risky cloud services.
        # - **host**: The top 5 servers with baseline risks.
        self.statistic_type = statistic_type

    def validate(self):
        if self.check_count_statistic_items:
            for v1 in self.check_count_statistic_items:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['CheckCountStatisticItems'] = []
        if self.check_count_statistic_items is not None:
            for k1 in self.check_count_statistic_items:
                result['CheckCountStatisticItems'].append(k1.to_map() if k1 else None)

        if self.statistic_type is not None:
            result['StatisticType'] = self.statistic_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.check_count_statistic_items = []
        if m.get('CheckCountStatisticItems') is not None:
            for k1 in m.get('CheckCountStatisticItems'):
                temp_model = main_models.GetCheckCountStatisticResponseBodyCheckCountStatisticDTOCheckCountStatisticItems()
                self.check_count_statistic_items.append(temp_model.from_map(k1))

        if m.get('StatisticType') is not None:
            self.statistic_type = m.get('StatisticType')

        return self

class GetCheckCountStatisticResponseBodyCheckCountStatisticDTOCheckCountStatisticItems(DaraModel):
    def __init__(
        self,
        check_show_name: str = None,
        cores: int = None,
        instance_id: str = None,
        instance_name: str = None,
        instance_sub_type: int = None,
        instance_sub_type_name: str = None,
        instance_type: int = None,
        instance_type_name: str = None,
        internet_ip: str = None,
        intranet_ip: str = None,
        os: str = None,
        region_id: str = None,
        risk_count: int = None,
        uuid: str = None,
        vendor: int = None,
        vendor_show_name: str = None,
        vpc_instance_id: str = None,
    ):
        # The display name of the check item.
        self.check_show_name = check_show_name
        # The number of CPU cores of the server instance.
        self.cores = cores
        # The instance ID of the cloud service.
        self.instance_id = instance_id
        # The instance name of the asset.
        self.instance_name = instance_name
        # The subtype of the cloud service.
        self.instance_sub_type = instance_sub_type
        # The asset subtype of the cloud service. Valid values:
        # 
        # - If **InstanceType** is set to **ECS**, valid values:
        #     - **INSTANCE**
        #     - **DISK**
        #     - **SECURITY_GROUP**
        # - If **InstanceType** is set to **ACR**, valid values:
        #     - **REPOSITORY_ENTERPRISE**
        #     - **REPOSITORY_PERSON**
        # - If **InstanceType** is set to **RAM**, valid values:
        #     - **ALIAS**
        #     - **USER**
        #     - **POLICY**
        #     - **GROUP**
        # - If **InstanceType** is set to **WAF**, valid values:
        #     - **DOMAIN**
        # - If **InstanceType** is set to other values, valid values:
        #     - **INSTANCE**
        self.instance_sub_type_name = instance_sub_type_name
        # The asset type. Valid values:  
        # - **0**: Cloud server
        # - **1**: load balancing
        # - **2**: NAT gateway
        # - **3**: ApsaraDB RDS database
        # - **4**: ApsaraDB for MongoDB database
        # - **5**: ApsaraDB for Redis database
        # - **6**: Container image
        # - **7**: Container
        self.instance_type = instance_type
        # The asset type of the cloud service. Valid values:
        # 
        # - **ECS**: Elastic Compute Service (ECS)
        # - **SLB**: Server Load Balancer (SLB)
        # - **RDS**: ApsaraDB RDS
        # - **MONGODB**: ApsaraDB for MongoDB
        # - **KVSTORE**: ApsaraDB for Redis
        # - **ACR**: Container Registry
        # - **CSK**: Container Service for Kubernetes
        # - **VPC**: Virtual Private Cloud
        # - **ACTIONTRAIL**: ActionTrail
        # - **CDN**: Content Delivery Network
        # - **CAS**: Certificate Management Service (formerly SSL Certificates Service)
        # - **RDC**: Apsara DevOps
        # - **RAM**: Resource Access Management
        # - **DDOS**: Anti-DDoS
        # - **WAF**: Web Application Firewall
        # - **OSS**: Object Storage Service
        # - **POLARDB**: PolarDB
        # - **POSTGRESQL**: PostgreSQL
        # - **MSE**: Microservices Engine
        # - **NAS**: Apsara File Storage NAS
        # - **SDDP**: Sensitive Data Discovery and Protection
        # - **EIP**: Elastic IP Address
        self.instance_type_name = instance_type_name
        # The public IP address of the server instance.
        self.internet_ip = internet_ip
        # The private IP address of the server instance.
        self.intranet_ip = intranet_ip
        # The kernel version of the instance.
        self.os = os
        # The region ID.
        self.region_id = region_id
        # The number of risks.
        self.risk_count = risk_count
        # The UUID of the server instance.
        self.uuid = uuid
        # The cloud service provider. Valid values:
        # - **0**: Alibaba Cloud
        # - **3**: Tencent Cloud
        # - **4**: Huawei Cloud
        # - **5**: Microsoft Azure
        # - **7**: Amazon Web Services (AWS)
        # - **14**: Volcengine
        # - **16**: Google Cloud
        # - **17**: CTyun
        # - **18**: Baidu Cloud
        # - **19**: UCloud
        # - **20**: Kingsoft Cloud
        # - **21**: Oracle Cloud
        self.vendor = vendor
        # The name of the cloud service provider.
        self.vendor_show_name = vendor_show_name
        # The ID of the VPC to which the server instance belongs.
        self.vpc_instance_id = vpc_instance_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.check_show_name is not None:
            result['CheckShowName'] = self.check_show_name

        if self.cores is not None:
            result['Cores'] = self.cores

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.instance_name is not None:
            result['InstanceName'] = self.instance_name

        if self.instance_sub_type is not None:
            result['InstanceSubType'] = self.instance_sub_type

        if self.instance_sub_type_name is not None:
            result['InstanceSubTypeName'] = self.instance_sub_type_name

        if self.instance_type is not None:
            result['InstanceType'] = self.instance_type

        if self.instance_type_name is not None:
            result['InstanceTypeName'] = self.instance_type_name

        if self.internet_ip is not None:
            result['InternetIp'] = self.internet_ip

        if self.intranet_ip is not None:
            result['IntranetIp'] = self.intranet_ip

        if self.os is not None:
            result['Os'] = self.os

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.risk_count is not None:
            result['RiskCount'] = self.risk_count

        if self.uuid is not None:
            result['Uuid'] = self.uuid

        if self.vendor is not None:
            result['Vendor'] = self.vendor

        if self.vendor_show_name is not None:
            result['VendorShowName'] = self.vendor_show_name

        if self.vpc_instance_id is not None:
            result['VpcInstanceId'] = self.vpc_instance_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CheckShowName') is not None:
            self.check_show_name = m.get('CheckShowName')

        if m.get('Cores') is not None:
            self.cores = m.get('Cores')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('InstanceName') is not None:
            self.instance_name = m.get('InstanceName')

        if m.get('InstanceSubType') is not None:
            self.instance_sub_type = m.get('InstanceSubType')

        if m.get('InstanceSubTypeName') is not None:
            self.instance_sub_type_name = m.get('InstanceSubTypeName')

        if m.get('InstanceType') is not None:
            self.instance_type = m.get('InstanceType')

        if m.get('InstanceTypeName') is not None:
            self.instance_type_name = m.get('InstanceTypeName')

        if m.get('InternetIp') is not None:
            self.internet_ip = m.get('InternetIp')

        if m.get('IntranetIp') is not None:
            self.intranet_ip = m.get('IntranetIp')

        if m.get('Os') is not None:
            self.os = m.get('Os')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('RiskCount') is not None:
            self.risk_count = m.get('RiskCount')

        if m.get('Uuid') is not None:
            self.uuid = m.get('Uuid')

        if m.get('Vendor') is not None:
            self.vendor = m.get('Vendor')

        if m.get('VendorShowName') is not None:
            self.vendor_show_name = m.get('VendorShowName')

        if m.get('VpcInstanceId') is not None:
            self.vpc_instance_id = m.get('VpcInstanceId')

        return self

