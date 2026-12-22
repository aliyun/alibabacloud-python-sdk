# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_alidns20150109 import models as main_models
from darabonba.model import DaraModel

class AddDnsGtmAddressPoolRequest(DaraModel):
    def __init__(
        self,
        addr: List[main_models.AddDnsGtmAddressPoolRequestAddr] = None,
        evaluation_count: int = None,
        instance_id: str = None,
        interval: int = None,
        isp_city_node: List[main_models.AddDnsGtmAddressPoolRequestIspCityNode] = None,
        lang: str = None,
        lba_strategy: str = None,
        monitor_extend_info: str = None,
        monitor_status: str = None,
        name: str = None,
        protocol_type: str = None,
        timeout: int = None,
        type: str = None,
    ):
        # The list of addresses in the address pool.
        # 
        # This parameter is required.
        self.addr = addr
        # The number of consecutive health check failures.
        self.evaluation_count = evaluation_count
        # The instance ID. <props="china">You can obtain the instance ID by calling the [DescribeDnsGtmInstances](https://www.alibabacloud.com/help/en/dns/api-alidns-2015-01-09-describednsgtminstances) operation.
        # <props="intl">You can obtain the instance ID by calling the [DescribeDnsGtmInstances](https://www.alibabacloud.com/help/zh/dns/api-alidns-2015-01-09-describednsgtminstances?spm=a2c63.p38356.help-menu-search-29697.d_0) operation.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The health check interval. Unit: seconds.
        self.interval = interval
        # The list of monitoring nodes in cities. When MonitorStatus is set to OPEN, at least one valid node must be configured in the node list.
        self.isp_city_node = isp_city_node
        # The language of specific response parameters. Default value: en. Valid values: en, zh, and ja.
        self.lang = lang
        # The load balancing policy. Valid values:
        # 
        # - ALL_RR: returns all addresses.
        # - RATIO: returns addresses based on weights.
        # 
        # This parameter is required.
        self.lba_strategy = lba_strategy
        # The extension information, which includes the parameters required for health checks of different protocols:
        # - HTTP or HTTPS:
        # 
        # 	- port: Health Check Port.
        # 	- host: Host Settings.
        # 	- path: the URL path.
        # 	- code: the return code. A value greater than this return code is considered abnormal. Valid values: 400 and 500.
        # 	- failureRate: the failed rate.
        # 	- sni: specifies whether to enable Server Name Indication (SNI). This parameter is only used for the HTTPS protocol. Valid values:
        # 	    - true: enables SNI.
        # 	    - Other values: disables SNI.
        # 	- nodeType: the type of the monitoring node used for health checks when the IPAM pool type is DOMAIN. Valid values:
        # 	    - IPV4
        # 	    - IPV6
        # 
        # - PING:
        # 
        # 	- failureRate: the failed rate.
        # 	- packetNum: the number of ping packets.
        # 	- packetLossRate: the packet loss rate threshold.
        # 	- nodeType: the type of the monitoring node used for health checks when the IPAM pool type is DOMAIN. Valid values:
        # 	    - IPV4
        # 	    - IPV6
        # 
        # - TCP:
        # 
        # 	- port: Health Check Port.
        # 	- failureRate: the failed rate.
        # 	- nodeType: the type of the monitoring node used for health checks when the IPAM pool type is DOMAIN. Valid values:
        # 	    - IPV4
        # 	    - IPV6
        self.monitor_extend_info = monitor_extend_info
        # The enabling status of health checks. Default value: CLOSE. If this parameter is set to OPEN, the health check configuration is verified. Otherwise, the configuration is discarded. Valid values:
        # 
        # - OPEN: enabled.
        # - CLOSE: shutdown.
        self.monitor_status = monitor_status
        # The name of the address pool.
        # 
        # This parameter is required.
        self.name = name
        # The protocol used for health checks. Valid values:
        # 
        # - HTTP
        # - HTTPS
        # - PING
        # - TCP
        self.protocol_type = protocol_type
        # The timeout period. Unit: milliseconds.
        self.timeout = timeout
        # The type of the address pool. Valid values:
        # 
        # - IPV4: IPv4 address
        # - IPV6: IPv6 address
        # - DOMAIN: domain name
        # 
        # This parameter is required.
        self.type = type

    def validate(self):
        if self.addr:
            for v1 in self.addr:
                 if v1:
                    v1.validate()
        if self.isp_city_node:
            for v1 in self.isp_city_node:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Addr'] = []
        if self.addr is not None:
            for k1 in self.addr:
                result['Addr'].append(k1.to_map() if k1 else None)

        if self.evaluation_count is not None:
            result['EvaluationCount'] = self.evaluation_count

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.interval is not None:
            result['Interval'] = self.interval

        result['IspCityNode'] = []
        if self.isp_city_node is not None:
            for k1 in self.isp_city_node:
                result['IspCityNode'].append(k1.to_map() if k1 else None)

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.lba_strategy is not None:
            result['LbaStrategy'] = self.lba_strategy

        if self.monitor_extend_info is not None:
            result['MonitorExtendInfo'] = self.monitor_extend_info

        if self.monitor_status is not None:
            result['MonitorStatus'] = self.monitor_status

        if self.name is not None:
            result['Name'] = self.name

        if self.protocol_type is not None:
            result['ProtocolType'] = self.protocol_type

        if self.timeout is not None:
            result['Timeout'] = self.timeout

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.addr = []
        if m.get('Addr') is not None:
            for k1 in m.get('Addr'):
                temp_model = main_models.AddDnsGtmAddressPoolRequestAddr()
                self.addr.append(temp_model.from_map(k1))

        if m.get('EvaluationCount') is not None:
            self.evaluation_count = m.get('EvaluationCount')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('Interval') is not None:
            self.interval = m.get('Interval')

        self.isp_city_node = []
        if m.get('IspCityNode') is not None:
            for k1 in m.get('IspCityNode'):
                temp_model = main_models.AddDnsGtmAddressPoolRequestIspCityNode()
                self.isp_city_node.append(temp_model.from_map(k1))

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('LbaStrategy') is not None:
            self.lba_strategy = m.get('LbaStrategy')

        if m.get('MonitorExtendInfo') is not None:
            self.monitor_extend_info = m.get('MonitorExtendInfo')

        if m.get('MonitorStatus') is not None:
            self.monitor_status = m.get('MonitorStatus')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('ProtocolType') is not None:
            self.protocol_type = m.get('ProtocolType')

        if m.get('Timeout') is not None:
            self.timeout = m.get('Timeout')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class AddDnsGtmAddressPoolRequestIspCityNode(DaraModel):
    def __init__(
        self,
        city_code: str = None,
        isp_code: str = None,
    ):
        # The code of the city. When MonitorStatus is set to OPEN, CityCode cannot be empty.
        # 
        # For specific valid values, refer to the response data of the DescribeDnsGtmMonitorAvailableConfig operation.
        self.city_code = city_code
        # The code of the ISP. When MonitorStatus is set to OPEN, IspCode cannot be empty.
        # For specific valid values, refer to the response data of the DescribeDnsGtmMonitorAvailableConfig operation.
        self.isp_code = isp_code

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.city_code is not None:
            result['CityCode'] = self.city_code

        if self.isp_code is not None:
            result['IspCode'] = self.isp_code

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CityCode') is not None:
            self.city_code = m.get('CityCode')

        if m.get('IspCode') is not None:
            self.isp_code = m.get('IspCode')

        return self

class AddDnsGtmAddressPoolRequestAddr(DaraModel):
    def __init__(
        self,
        addr: str = None,
        attribute_info: str = None,
        lba_weight: int = None,
        mode: str = None,
        remark: str = None,
    ):
        # The address.
        # 
        # This parameter is required.
        self.addr = addr
        # The attribution information of the address, in JSON string format.
        # 
        # - lineCode: the code of the line to which the address belongs.
        # - lineCodeRectifyType: the rectification type of the line to which the address belongs. Default value: AUTO. Valid values:
        #     - NO_NEED: no rectification.
        #     - RECTIFIED: rectified.
        #     - AUTO: automatic rectification.
        # 
        # This parameter is required.
        self.attribute_info = attribute_info
        # The weight of the address.
        self.lba_weight = lba_weight
        # The mode of the address. Valid values:
        # 
        # - SMART: intelligent return.
        # - ONLINE: always online.
        # - OFFLINE: always offline.
        # 
        # This parameter is required.
        self.mode = mode
        # The description of the address.
        self.remark = remark

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.addr is not None:
            result['Addr'] = self.addr

        if self.attribute_info is not None:
            result['AttributeInfo'] = self.attribute_info

        if self.lba_weight is not None:
            result['LbaWeight'] = self.lba_weight

        if self.mode is not None:
            result['Mode'] = self.mode

        if self.remark is not None:
            result['Remark'] = self.remark

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Addr') is not None:
            self.addr = m.get('Addr')

        if m.get('AttributeInfo') is not None:
            self.attribute_info = m.get('AttributeInfo')

        if m.get('LbaWeight') is not None:
            self.lba_weight = m.get('LbaWeight')

        if m.get('Mode') is not None:
            self.mode = m.get('Mode')

        if m.get('Remark') is not None:
            self.remark = m.get('Remark')

        return self

