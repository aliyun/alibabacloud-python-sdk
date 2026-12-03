# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any

from alibabacloud_esa20240910 import models as main_models
from darabonba.model import DaraModel

class GetRecordResponseBody(DaraModel):
    def __init__(
        self,
        record_model: main_models.GetRecordResponseBodyRecordModel = None,
        request_id: str = None,
    ):
        # The information about the queried record.
        self.record_model = record_model
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.record_model:
            self.record_model.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.record_model is not None:
            result['RecordModel'] = self.record_model.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RecordModel') is not None:
            temp_model = main_models.GetRecordResponseBodyRecordModel()
            self.record_model = temp_model.from_map(m.get('RecordModel'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetRecordResponseBodyRecordModel(DaraModel):
    def __init__(
        self,
        auth_conf: main_models.GetRecordResponseBodyRecordModelAuthConf = None,
        biz_name: str = None,
        comment: str = None,
        create_time: str = None,
        custom_port: str = None,
        data: main_models.GetRecordResponseBodyRecordModelData = None,
        host_policy: str = None,
        http_ports: str = None,
        https_ports: str = None,
        proxied: bool = None,
        record_cname: str = None,
        record_id: int = None,
        record_name: str = None,
        record_source_type: str = None,
        record_type: str = None,
        site_id: int = None,
        site_name: str = None,
        ttl: int = None,
        update_time: str = None,
    ):
        # The origin server authentication information of the CNAME record.
        self.auth_conf = auth_conf
        # The business scenario for record acceleration. Valid values:
        # 
        # - **image_video**: Images and videos.
        # - **api**: API operations.
        # - **web**: Web pages.
        self.biz_name = biz_name
        # The description of the record.
        self.comment = comment
        # The time when the record was created. The time is displayed in UTC and follows the ISO 8601 standard in the yyyy-MM-ddTHH:mm:ssZ format.
        self.create_time = create_time
        # Specifies whether a custom port is enabled for the record. Valid values:
        # 
        # - on: Enabled.
        # - off: Disabled.
        self.custom_port = custom_port
        # The DNS information of the record. The content returned by this field varies based on the record type.
        self.data = data
        # The back-to-origin host policy. This parameter takes effect only when the record type is CNAME. It specifies the host policy for back-to-origin requests. Valid values:
        # 
        # - **follow_hostname**: Follows the host record.
        # - **follow_origin_domain**: Follows the origin domain name.
        self.host_policy = host_policy
        # The HTTP port. By default, port 80 is supported.
        self.http_ports = http_ports
        # The HTTPS port. By default, port 443 is supported.
        self.https_ports = https_ports
        # Specifies whether proxy acceleration is enabled for the record. Only CNAME, A, and AAAA records support proxy acceleration. Valid values:
        # 
        # - **true**: Proxy acceleration is enabled.
        # - **false**: Proxy acceleration is disabled.
        self.proxied = proxied
        # The CNAME of the record.
        self.record_cname = record_cname
        # The record ID.
        self.record_id = record_id
        # The record name.
        self.record_name = record_name
        # The origin server type of the CNAME record. Valid values:
        # 
        # - **OSS**: OSS origin server.
        # - **S3**: S3 origin server.
        # - **LB**: Load balancing origin server.
        # - **OP**: IPAM pool origin server.
        # - **Domain**: Common domain name origin server.
        # - **tunnel_route**: Tunnel routing origin server.
        # 
        # If this parameter is not specified or is left empty, the default value is Domain, which indicates a common domain name origin server.
        self.record_source_type = record_source_type
        # The DNS record type, such as **A**, **AAAA**, **CNAME**, or **TXT**.
        self.record_type = record_type
        # The site ID.
        self.site_id = site_id
        # The site name.
        self.site_name = site_name
        # The TTL of the record, in seconds. A value of 1 indicates that the TTL is automatically determined.
        self.ttl = ttl
        # The time when the record was updated. The time is displayed in UTC and follows the ISO 8601 standard in the yyyy-MM-ddTHH:mm:ssZ format.
        self.update_time = update_time

    def validate(self):
        if self.auth_conf:
            self.auth_conf.validate()
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auth_conf is not None:
            result['AuthConf'] = self.auth_conf.to_map()

        if self.biz_name is not None:
            result['BizName'] = self.biz_name

        if self.comment is not None:
            result['Comment'] = self.comment

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.custom_port is not None:
            result['CustomPort'] = self.custom_port

        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.host_policy is not None:
            result['HostPolicy'] = self.host_policy

        if self.http_ports is not None:
            result['HttpPorts'] = self.http_ports

        if self.https_ports is not None:
            result['HttpsPorts'] = self.https_ports

        if self.proxied is not None:
            result['Proxied'] = self.proxied

        if self.record_cname is not None:
            result['RecordCname'] = self.record_cname

        if self.record_id is not None:
            result['RecordId'] = self.record_id

        if self.record_name is not None:
            result['RecordName'] = self.record_name

        if self.record_source_type is not None:
            result['RecordSourceType'] = self.record_source_type

        if self.record_type is not None:
            result['RecordType'] = self.record_type

        if self.site_id is not None:
            result['SiteId'] = self.site_id

        if self.site_name is not None:
            result['SiteName'] = self.site_name

        if self.ttl is not None:
            result['Ttl'] = self.ttl

        if self.update_time is not None:
            result['UpdateTime'] = self.update_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AuthConf') is not None:
            temp_model = main_models.GetRecordResponseBodyRecordModelAuthConf()
            self.auth_conf = temp_model.from_map(m.get('AuthConf'))

        if m.get('BizName') is not None:
            self.biz_name = m.get('BizName')

        if m.get('Comment') is not None:
            self.comment = m.get('Comment')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('CustomPort') is not None:
            self.custom_port = m.get('CustomPort')

        if m.get('Data') is not None:
            temp_model = main_models.GetRecordResponseBodyRecordModelData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('HostPolicy') is not None:
            self.host_policy = m.get('HostPolicy')

        if m.get('HttpPorts') is not None:
            self.http_ports = m.get('HttpPorts')

        if m.get('HttpsPorts') is not None:
            self.https_ports = m.get('HttpsPorts')

        if m.get('Proxied') is not None:
            self.proxied = m.get('Proxied')

        if m.get('RecordCname') is not None:
            self.record_cname = m.get('RecordCname')

        if m.get('RecordId') is not None:
            self.record_id = m.get('RecordId')

        if m.get('RecordName') is not None:
            self.record_name = m.get('RecordName')

        if m.get('RecordSourceType') is not None:
            self.record_source_type = m.get('RecordSourceType')

        if m.get('RecordType') is not None:
            self.record_type = m.get('RecordType')

        if m.get('SiteId') is not None:
            self.site_id = m.get('SiteId')

        if m.get('SiteName') is not None:
            self.site_name = m.get('SiteName')

        if m.get('Ttl') is not None:
            self.ttl = m.get('Ttl')

        if m.get('UpdateTime') is not None:
            self.update_time = m.get('UpdateTime')

        return self

class GetRecordResponseBodyRecordModelData(DaraModel):
    def __init__(
        self,
        algorithm: int = None,
        certificate: str = None,
        endpoint: str = None,
        fingerprint: str = None,
        flag: int = None,
        key_tag: int = None,
        matching_type: int = None,
        port: int = None,
        priority: int = None,
        selector: int = None,
        tag: str = None,
        tags: Dict[str, Any] = None,
        tunnel_route_id: int = None,
        type: int = None,
        usage: int = None,
        value: str = None,
        vpc_tunnel_id: int = None,
        weight: int = None,
    ):
        # The encryption algorithm used by the record. Valid values: **0** to **255**.
        self.algorithm = algorithm
        # The public key certificate information of the record.
        self.certificate = certificate
        # The identifier of the cloud resource referenced by the tunnel route, such as the instance ID, bucket name, IP address, or domain name. This field is populated by the server and is returned only for records whose origin server type is tunnel_route.
        self.endpoint = endpoint
        # The public key fingerprint of the record.
        self.fingerprint = fingerprint
        # The flag of the record. For a CAA record, the flag indicates its priority and processing method. Valid values: **0** to **255**.
        self.flag = flag
        # The public key tag of the record. Valid values: **0** to **65535**.
        self.key_tag = key_tag
        # The algorithm policy used by the record to match or verify the certificate. Valid values: **0** to **255**.
        self.matching_type = matching_type
        # The port of the record. Valid values: **0** to **65535**.
        self.port = port
        # The priority of the record. Valid values: **0** to **65535**. A smaller value indicates a higher priority.
        self.priority = priority
        # The type of the certificate or public key used by the record. Valid values: **0** to **255**.
        self.selector = selector
        # The tag of the record. For a CAA record, the tag indicates its specific type and usage.
        self.tag = tag
        # The tags of the record.
        self.tags = tags
        # The ID of the referenced tunnel route. This field is returned only for records whose origin server type is tunnel_route.
        self.tunnel_route_id = tunnel_route_id
        # The certificate type for a CERT record, or the public key type for an SSHFP record.
        self.type = type
        # The usage identifier of the record. Valid values: **0** to **255**.
        self.usage = usage
        # The record value or partial content. This field has different meanings for different record types:
        # 
        # - **A/AAAA**: The destination IP address. If multiple IP addresses are specified, separate them with the comma character (,). At least one IPv4 address is required.
        # - **CNAME**: The destination domain name.
        # - **NS**: The name server of the domain name.
        # - **MX**: The domain name of a valid destination mail server.
        # - **TXT**: A valid text character string.
        # - **CAA**: The domain name of a valid certification authority that issues certificates.
        # - **SRV**: The domain name of a valid destination host.
        # - **URI**: A valid URI character string.
        self.value = value
        # The ID of the parent VPC tunnel of the referenced tunnel route. This field is populated by the server and is returned only for records whose origin server type is tunnel_route.
        self.vpc_tunnel_id = vpc_tunnel_id
        # The weight of the record. Valid values: **0** to **65535**.
        self.weight = weight

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.algorithm is not None:
            result['Algorithm'] = self.algorithm

        if self.certificate is not None:
            result['Certificate'] = self.certificate

        if self.endpoint is not None:
            result['Endpoint'] = self.endpoint

        if self.fingerprint is not None:
            result['Fingerprint'] = self.fingerprint

        if self.flag is not None:
            result['Flag'] = self.flag

        if self.key_tag is not None:
            result['KeyTag'] = self.key_tag

        if self.matching_type is not None:
            result['MatchingType'] = self.matching_type

        if self.port is not None:
            result['Port'] = self.port

        if self.priority is not None:
            result['Priority'] = self.priority

        if self.selector is not None:
            result['Selector'] = self.selector

        if self.tag is not None:
            result['Tag'] = self.tag

        if self.tags is not None:
            result['Tags'] = self.tags

        if self.tunnel_route_id is not None:
            result['TunnelRouteId'] = self.tunnel_route_id

        if self.type is not None:
            result['Type'] = self.type

        if self.usage is not None:
            result['Usage'] = self.usage

        if self.value is not None:
            result['Value'] = self.value

        if self.vpc_tunnel_id is not None:
            result['VpcTunnelId'] = self.vpc_tunnel_id

        if self.weight is not None:
            result['Weight'] = self.weight

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Algorithm') is not None:
            self.algorithm = m.get('Algorithm')

        if m.get('Certificate') is not None:
            self.certificate = m.get('Certificate')

        if m.get('Endpoint') is not None:
            self.endpoint = m.get('Endpoint')

        if m.get('Fingerprint') is not None:
            self.fingerprint = m.get('Fingerprint')

        if m.get('Flag') is not None:
            self.flag = m.get('Flag')

        if m.get('KeyTag') is not None:
            self.key_tag = m.get('KeyTag')

        if m.get('MatchingType') is not None:
            self.matching_type = m.get('MatchingType')

        if m.get('Port') is not None:
            self.port = m.get('Port')

        if m.get('Priority') is not None:
            self.priority = m.get('Priority')

        if m.get('Selector') is not None:
            self.selector = m.get('Selector')

        if m.get('Tag') is not None:
            self.tag = m.get('Tag')

        if m.get('Tags') is not None:
            self.tags = m.get('Tags')

        if m.get('TunnelRouteId') is not None:
            self.tunnel_route_id = m.get('TunnelRouteId')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('Usage') is not None:
            self.usage = m.get('Usage')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        if m.get('VpcTunnelId') is not None:
            self.vpc_tunnel_id = m.get('VpcTunnelId')

        if m.get('Weight') is not None:
            self.weight = m.get('Weight')

        return self

class GetRecordResponseBodyRecordModelAuthConf(DaraModel):
    def __init__(
        self,
        access_key: str = None,
        auth_type: str = None,
        region: str = None,
        secret_key: str = None,
        version: str = None,
    ):
        # The AccessKey of the account to which the origin server belongs. You must configure this parameter when the origin server type is OSS or S3 and the origin server authentication type is private.
        self.access_key = access_key
        # The origin server authentication type. Valid values:
        # - **public**: Public read. Select this value when the origin server type is OSS or S3 and the origin server allows public read access.
        # - **private**: Private read. Select this value when the origin server type is S3 and the origin server allows private read access.
        # - **private_same_account**: Private read within the same account. Select this value when the origin server type is OSS, the origin server belongs to the same Alibaba Cloud account, and the origin server allows private read access.
        # - **private_cross_account**: Private read across accounts. Select this value when the origin server type is OSS, the origin server belongs to a different Alibaba Cloud account, and the origin server allows private read access.
        self.auth_type = auth_type
        # The region to which the origin server belongs. You can obtain the region information from the official website of S3.
        self.region = region
        # The secret key of the account to which the origin server belongs. You must configure this parameter when the origin server type is OSS or S3 and the origin server authentication type is private.
        self.secret_key = secret_key
        # The version of the signature algorithm. Valid values:
        # - **v2**
        # - **v4**
        # 
        # If this parameter is not specified, the default value is v4.
        self.version = version

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_key is not None:
            result['AccessKey'] = self.access_key

        if self.auth_type is not None:
            result['AuthType'] = self.auth_type

        if self.region is not None:
            result['Region'] = self.region

        if self.secret_key is not None:
            result['SecretKey'] = self.secret_key

        if self.version is not None:
            result['Version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessKey') is not None:
            self.access_key = m.get('AccessKey')

        if m.get('AuthType') is not None:
            self.auth_type = m.get('AuthType')

        if m.get('Region') is not None:
            self.region = m.get('Region')

        if m.get('SecretKey') is not None:
            self.secret_key = m.get('SecretKey')

        if m.get('Version') is not None:
            self.version = m.get('Version')

        return self

