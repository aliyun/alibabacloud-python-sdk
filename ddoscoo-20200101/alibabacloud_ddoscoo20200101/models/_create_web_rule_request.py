# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class CreateWebRuleRequest(DaraModel):
    def __init__(
        self,
        defense_id: str = None,
        domain: str = None,
        https_ext: str = None,
        instance_ids: List[str] = None,
        resource_group_id: str = None,
        rs_type: int = None,
        rules: str = None,
    ):
        # The protection ID to be associated. This parameter applies to scenarios where other cloud services, such as Object Storage Service (OSS), are integrated with Anti-DDoS Pro and Anti-DDoS Premium.
        # 
        # > This parameter is in internal testing. Do not use it for now.
        # 
        # Example: If your OSS service is integrated with Anti-DDoS Pro and Anti-DDoS Premium, Anti-DDoS Pro and Anti-DDoS Premium allocates an IP resource pool to the OSS production account. Each IP resource corresponds to a unique protection ID. A protection ID is a CNAME address that is parsed to the corresponding IP Address of Anti-DDoS Proxy instance by default. Protection IDs, which are CNAME addresses, can be parsed to reuse the same IP address for flexible scheduling.
        # 
        # > You cannot specify both **InstanceIds** and **DefenseId** at the same time.
        self.defense_id = defense_id
        # The domain name of the website that you want to add to Anti-DDoS Pro and Anti-DDoS Premium for protection.
        # 
        # This parameter is required.
        self.domain = domain
        # The advanced HTTPS settings. These settings take effect only when the website protocol type supports HTTPS, which means **ProxyType** includes **https**. The value is a string that represents a JSON struct. The JSON struct contains the following fields:
        # 
        # - **Http2https**: Integer | Optional | Specifies whether to enable the forcible redirect feature for HTTPS. Valid values: **0** (disabled) and **1** (enabled). Default value: **0**.
        # 
        #     This setting applies when your website supports both HTTP and HTTPS. After you enable this setting, all HTTP requests are forcibly redirected to HTTPS requests, and the default redirect port is 443.
        # 
        # - **Https2http**: Integer | Optional | Specifies whether to enable the HTTP back-to-origin feature. Valid values: **0** (disabled) and **1** (enabled). Default value: **0**.
        # 
        #     This setting applies when your website does not support HTTPS back-to-origin. After you enable this setting, all HTTPS requests are forwarded to the origin server over HTTP (WebSocket requests are forwarded over WebSocket), and the default back-to-origin port is 80.
        # 
        # - **Http2**: Integer | Optional | Specifies whether to enable HTTP/2. Valid values: **0** (disabled) and **1** (enabled). Default value: **0**.
        # 
        #     After you enable this setting, the protocol version is HTTP/2.
        self.https_ext = https_ext
        # The IDs of the Anti-DDoS Pro or Anti-DDoS Premium instances to be associated.
        self.instance_ids = instance_ids
        # The ID of the resource group to which the Anti-DDoS Pro or Anti-DDoS Premium instance belongs in Resource Management. Default value: null, which indicates the default resource group.
        # 
        # For more information about resource groups, see [Create a resource group](https://help.aliyun.com/document_detail/94485.html).
        self.resource_group_id = resource_group_id
        # The address type of the origin server. Valid values:
        # - **0**: the IP address of the origin server.
        # - **1**: the domain name of the origin server. This value is typically used when other proxy services, such as WAF, are deployed between the origin server and Anti-DDoS Pro or Anti-DDoS Premium. It specifically refers to the redirect address of the proxy service, such as the CNAME address of WAF.
        # 
        # This parameter is required.
        self.rs_type = rs_type
        # The detailed configuration of the forwarding rule for website services. The value is a string that represents a JSON array. Each element in the JSON array is a JSON struct that contains the following fields:
        # 
        # - **ProxyRules**: JSON array | Required | The information about the origin server, including the port number and server address. Each element in the array is a JSON struct that contains the following fields:
        #     - **ProxyPort**: Integer | Required | The port number corresponding to the protocol.
        #     - **RealServers**: String array | Required | The server addresses.
        # 
        # - **ProxyType**: String | Required | The protocol type of the website. Valid values: **http**, **https**, **websocket**, and **websockets**.
        # 
        # This parameter is required.
        self.rules = rules

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.defense_id is not None:
            result['DefenseId'] = self.defense_id

        if self.domain is not None:
            result['Domain'] = self.domain

        if self.https_ext is not None:
            result['HttpsExt'] = self.https_ext

        if self.instance_ids is not None:
            result['InstanceIds'] = self.instance_ids

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.rs_type is not None:
            result['RsType'] = self.rs_type

        if self.rules is not None:
            result['Rules'] = self.rules

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DefenseId') is not None:
            self.defense_id = m.get('DefenseId')

        if m.get('Domain') is not None:
            self.domain = m.get('Domain')

        if m.get('HttpsExt') is not None:
            self.https_ext = m.get('HttpsExt')

        if m.get('InstanceIds') is not None:
            self.instance_ids = m.get('InstanceIds')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('RsType') is not None:
            self.rs_type = m.get('RsType')

        if m.get('Rules') is not None:
            self.rules = m.get('Rules')

        return self

