# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class ModifyWebRuleRequest(DaraModel):
    def __init__(
        self,
        domain: str = None,
        https_ext: str = None,
        instance_ids: List[str] = None,
        proxy_types: str = None,
        real_servers: List[str] = None,
        resource_group_id: str = None,
        rs_type: int = None,
    ):
        # The domain name of the website service.
        # 
        # > The domain name must have forwarding rules configured. You can call [DescribeDomains](https://help.aliyun.com/document_detail/91724.html) to query all domain names that have forwarding rules configured.
        # 
        # This parameter is required.
        self.domain = domain
        # The advanced HTTPS settings. These settings take effect only when the website protocol type supports HTTPS (**ProxyType** includes **https**). The value is a JSON struct converted to a string. The JSON struct contains the following fields:
        # 
        # - **Http2https**: Integer | Optional | Specifies whether to enable the force redirect feature for HTTPS. Valid values: **0** (disable) and **1** (enable). Default value: **0**.
        # 
        #     This setting applies when your website supports both HTTP and HTTPS. After you enable this setting, all HTTP requests are forcibly redirected to HTTPS, and the default redirect port is 443.
        # 
        # - **Https2http**: Integer | Optional | Specifies whether to enable back-to-origin over HTTP. Valid values: **0** (disable) and **1** (enable). Default value: **0**.
        # 
        #     This setting applies when your website does not support back-to-origin over HTTPS. After you enable this setting, all HTTPS requests are forwarded to the origin server over HTTP (WebSocket requests are forwarded over WebSocket), and the default back-to-origin port is 80.
        # 
        # - **Http2**: Integer | Optional | Specifies whether to enable HTTP/2. Valid values: **0** (disable) and **1** (enable). Default value: **0**.
        # 
        #     After you enable this setting, the protocol version is HTTP/2.
        self.https_ext = https_ext
        # The IDs of the Anti-DDoS Pro or Anti-DDoS Premium instances to associate. You can associate up to 100 instances.
        self.instance_ids = instance_ids
        # The protocol information of the forwarding rules for the website service. The value is a JSON array converted to a string. Each element in the JSON array is a JSON struct that contains the following fields:
        # 
        # - **ProxyType**: String | Required | The protocol type of the website. Valid values: **http**, **https**, **websocket**, and **websockets**.
        # - **ProxyPorts**: Array | Required | The port numbers corresponding to the protocol.
        # 
        # This parameter is required.
        self.proxy_types = proxy_types
        # The list of origin server addresses.
        # 
        # This parameter is required.
        self.real_servers = real_servers
        # The ID of the resource group to which the Anti-DDoS Pro or Anti-DDoS Premium instance belongs in Resource Management. Default value: empty, which indicates the default resource group.
        # 
        # For more information about resource groups, see [Create a resource group](https://help.aliyun.com/document_detail/94485.html).
        self.resource_group_id = resource_group_id
        # The address type of the origin server. Valid values:
        # 
        # - **0**: IP address of the origin server.
        # - **1**: Domain name of the origin server. This value is typically used when another proxy service, such as WAF, is deployed between the origin server and the Anti-DDoS Pro or Anti-DDoS Premium instance. It specifies the redirect address of the proxy service, such as the CNAME address of WAF.
        # 
        # This parameter is required.
        self.rs_type = rs_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.domain is not None:
            result['Domain'] = self.domain

        if self.https_ext is not None:
            result['HttpsExt'] = self.https_ext

        if self.instance_ids is not None:
            result['InstanceIds'] = self.instance_ids

        if self.proxy_types is not None:
            result['ProxyTypes'] = self.proxy_types

        if self.real_servers is not None:
            result['RealServers'] = self.real_servers

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.rs_type is not None:
            result['RsType'] = self.rs_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Domain') is not None:
            self.domain = m.get('Domain')

        if m.get('HttpsExt') is not None:
            self.https_ext = m.get('HttpsExt')

        if m.get('InstanceIds') is not None:
            self.instance_ids = m.get('InstanceIds')

        if m.get('ProxyTypes') is not None:
            self.proxy_types = m.get('ProxyTypes')

        if m.get('RealServers') is not None:
            self.real_servers = m.get('RealServers')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('RsType') is not None:
            self.rs_type = m.get('RsType')

        return self

