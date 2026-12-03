# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_esa20240910 import models as main_models
from darabonba.model import DaraModel

class ListRecordsResponseBody(DaraModel):
    def __init__(
        self,
        page_number: int = None,
        page_size: int = None,
        records: List[main_models.ListRecordsResponseBodyRecords] = None,
        request_id: str = None,
        total_count: int = None,
    ):
        # The current page number, which is the same as the PageNumber request parameter.
        self.page_number = page_number
        # The number of entries returned per page.
        self.page_size = page_size
        # The DNS information of the records. For more information, see <props="china">[Documentation](https://help.aliyun.com/document_detail/2708761.html)<props="intl">[Documentation](https://www.alibabacloud.com/help/doc-detail/2708761.html).
        self.records = records
        # The request ID.
        self.request_id = request_id
        # The total number of records.
        self.total_count = total_count

    def validate(self):
        if self.records:
            for v1 in self.records:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        result['Records'] = []
        if self.records is not None:
            for k1 in self.records:
                result['Records'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        self.records = []
        if m.get('Records') is not None:
            for k1 in m.get('Records'):
                temp_model = main_models.ListRecordsResponseBodyRecords()
                self.records.append(temp_model.from_map(k1))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListRecordsResponseBodyRecords(DaraModel):
    def __init__(
        self,
        auth_conf: main_models.ListRecordsResponseBodyRecordsAuthConf = None,
        biz_name: str = None,
        comment: str = None,
        create_time: str = None,
        custom_port: str = None,
        data: main_models.ListRecordsResponseBodyRecordsData = None,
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
        # - **image_video**: video and image
        # - **api**: API
        # - **web**: web page
        self.biz_name = biz_name
        # The comment of the record.
        self.comment = comment
        # The time when the record was created. The time is displayed in UTC and follows the ISO 8601 standard in the yyyy-MM-ddTHH:mm:ssZ format.
        self.create_time = create_time
        # Specifies whether custom ports are enabled for the record. Valid values:
        # 
        # - **on**: Custom ports are enabled.
        # - **off**: Custom ports are disabled.
        self.custom_port = custom_port
        # The specific DNS information of the record. Different types of records contain different information.
        self.data = data
        # The back-to-origin host policy. This parameter takes effect when the record type is CNAME. It specifies the Settings for the host header in back-to-origin requests. Valid pattern values:
        # 
        # - **follow_hostname**: Follow the request host.
        # - **follow_origin_domain**: Follow the Origin Domain Name.
        self.host_policy = host_policy
        # The HTTP port. Port 80 is supported by default.
        self.http_ports = http_ports
        # The HTTPS port. Port 443 is supported by default.
        self.https_ports = https_ports
        # Specifies whether proxy acceleration is enabled for the record. Valid values:
        # 
        # - **true**: Proxy acceleration is enabled.
        # - **false**: Proxy acceleration is disabled.
        self.proxied = proxied
        # The CNAME of the record. When the site is accessed by using CNAME access, you must configure the CNAME value for the record.
        self.record_cname = record_cname
        # The record ID.
        self.record_id = record_id
        # The record name.
        self.record_name = record_name
        # The origin server type of the CNAME record. This parameter is required when you add a CNAME record. Valid values:
        # 
        # - **OSS**: OSS origin server
        # - **S3**: S3 origin server
        # - **LB**: load balancing origin server
        # - **OP**: origin IPAM pool
        # - **Domain**: common domain name origin server
        # - **tunnel_route**: tunnel routing origin server
        # 
        # If this parameter is not specified or is left empty, the default value is Domain, which indicates a common domain name origin server.
        self.record_source_type = record_source_type
        # The DNS type of the record, such as **A**, **AAAA**, **CNAME**, or **TXT**.
        self.record_type = record_type
        # The ID of the site to which the record belongs.
        self.site_id = site_id
        # The name of the site to which the record belongs.
        self.site_name = site_name
        # The time-to-live (TTL) of the record, in seconds. A value of 1 indicates that the TTL is automatic.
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
            temp_model = main_models.ListRecordsResponseBodyRecordsAuthConf()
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
            temp_model = main_models.ListRecordsResponseBodyRecordsData()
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

class ListRecordsResponseBodyRecordsData(DaraModel):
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
        # The encryption algorithm used by the record. Valid values: **0** to **255**. This parameter is specific to CERT and SSHFP records.
        self.algorithm = algorithm
        # The public key certificate information of the record. This parameter is specific to CERT, SMIMEA, and TLSA records.
        self.certificate = certificate
        # The cloud resource identifier of the referenced tunnel route, such as the instance ID, bucket name, IP address, or domain name. This field is populated by the server and is returned only for records whose origin server type is tunnel_route.
        self.endpoint = endpoint
        # The public key fingerprint value of the record. This parameter is specific to SSHFP records.
        self.fingerprint = fingerprint
        # The flag of the record. For CAA records, the flag indicates the priority and processing method. Valid values: **0** to **255**. This parameter is specific to CAA records.
        self.flag = flag
        # The public key tag of the record. Valid values: **0** to **65535**. This parameter is specific to CERT records.
        self.key_tag = key_tag
        # The algorithm policy used by the record to match or verify the certificate. Valid values: **0** to **255**. This parameter is specific to SMIMEA and TLSA records.
        self.matching_type = matching_type
        # The port of the record. Valid values: **0** to **65535**. This parameter is specific to SRV records.
        self.port = port
        # The priority of the record. Valid values: **0** to **65535**. A smaller value indicates a higher priority. This parameter is specific to MX, SRV, and URI records.
        self.priority = priority
        # The type of the certificate or public key used by the record. Valid values: **0** to **255**. This parameter is specific to SMIMEA and TLSA records.
        self.selector = selector
        # The tag of the record. For CAA records, the tag indicates the specific type and usage. This parameter is specific to CAA records.
        self.tag = tag
        # The tags of the record.
        self.tags = tags
        # The ID of the referenced tunnel route. This field is returned only for records whose origin server type is tunnel_route.
        self.tunnel_route_id = tunnel_route_id
        # The certificate type of the record in CERT records, or the public key type in SSHFP records.
        self.type = type
        # The usage identifier of the record. Valid values: **0** to **255**. This parameter is specific to SMIMEA and TLSA records.
        self.usage = usage
        # The record value or partial content. This parameter is included in A, AAAA, CNAME, NS, MX, TXT, CAA, SRV, and URI records. It has different meanings in different types of records:
        # 
        # - **A/AAAA**: The destination IP address. If multiple IP addresses are specified, separate them with commas (,). At least one IPv4 address is required.
        # - **CNAME**: The destination domain name.
        # - **NS**: The name server of the domain name.
        # - **MX**: The valid destination mail server domain name.
        # - **TXT**: The valid text string.
        # - **CAA**: The valid certification authority domain name.
        # - **SRV**: The valid destination host domain name.
        # - **URI**: The valid URI string.
        self.value = value
        # The parent VPC tunnel ID of the referenced tunnel route. This field is populated by the server and is returned only for records whose origin server type is tunnel_route.
        self.vpc_tunnel_id = vpc_tunnel_id
        # The weight of the record. Valid values: **0** to **65535**. This parameter is specific to SRV and URI records.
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

class ListRecordsResponseBodyRecordsAuthConf(DaraModel):
    def __init__(
        self,
        access_key: str = None,
        auth_type: str = None,
        region: str = None,
        secret_key: str = None,
        version: str = None,
    ):
        # The AccessKey of the account to which the origin server belongs. This parameter is returned when the origin server type is OSS and the origin server authentication type is private read across accounts, or when the origin server type is S3 and the origin server authentication type is private read.
        self.access_key = access_key
        # The origin server authentication type. Different origin server types support different authentication types. The origin server type refers to the SourceType parameter in this operation. When the origin server type is OSS or S3, you must specify the origin server authentication type. Valid values:
        # - **public**: Public read. This value is used when the origin server type is OSS or S3 and the origin server allows public read access.
        # - **private**: Private read. This value is used when the origin server type is S3 and the origin server allows private read access.
        # - **private_same_account**: Private read within the same account. This value is used when the origin server type is OSS, the origin server and the current resource belong to the same Alibaba Cloud account, and the origin server allows private read access.
        # - **private_cross_account**: Private read across accounts. This value is used when the origin server type is OSS, the origin server and the current resource belong to different Alibaba Cloud accounts, and the origin server allows private read access.
        self.auth_type = auth_type
        # The region to which the origin server belongs. This parameter is returned when the origin server type is S3. You can obtain the region of the origin server from the official website of S3.
        self.region = region
        # The AccessKey secret of the account to which the origin server belongs. This parameter is returned when the origin server type is OSS and the origin server authentication type is private read across accounts, or when the origin server type is S3 and the origin server authentication type is private read.
        self.secret_key = secret_key
        # The signature algorithm version. This parameter is returned when the origin server type is S3 and the origin server authentication type is private read. Valid values:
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

