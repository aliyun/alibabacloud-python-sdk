# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cloudfw20171207 import models as main_models
from darabonba.model import DaraModel

class DescribeAclCheckResponseBody(DaraModel):
    def __init__(
        self,
        check_record: main_models.DescribeAclCheckResponseBodyCheckRecord = None,
        request_id: str = None,
    ):
        # The check record.
        self.check_record = check_record
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.check_record:
            self.check_record.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.check_record is not None:
            result['CheckRecord'] = self.check_record.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CheckRecord') is not None:
            temp_model = main_models.DescribeAclCheckResponseBodyCheckRecord()
            self.check_record = temp_model.from_map(m.get('CheckRecord'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class DescribeAclCheckResponseBodyCheckRecord(DaraModel):
    def __init__(
        self,
        acl_total_count: int = None,
        acls: List[main_models.DescribeAclCheckResponseBodyCheckRecordAcls] = None,
        check_name: str = None,
        description: str = None,
        last_check_time: str = None,
        level: str = None,
        record_assessment_detail: str = None,
        task_id: str = None,
    ):
        # The total number of access control policies at the time of the check.
        self.acl_total_count = acl_total_count
        # The list of access control policy check results.
        self.acls = acls
        # The name of the access control policy check.
        self.check_name = check_name
        # The description of the access control policy check item.
        self.description = description
        # The timestamp of the last check. Unit: seconds.
        self.last_check_time = last_check_time
        # The risk level.
        self.level = level
        # The assessment details of the access control policy check.
        self.record_assessment_detail = record_assessment_detail
        # The task ID.
        self.task_id = task_id

    def validate(self):
        if self.acls:
            for v1 in self.acls:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.acl_total_count is not None:
            result['AclTotalCount'] = self.acl_total_count

        result['Acls'] = []
        if self.acls is not None:
            for k1 in self.acls:
                result['Acls'].append(k1.to_map() if k1 else None)

        if self.check_name is not None:
            result['CheckName'] = self.check_name

        if self.description is not None:
            result['Description'] = self.description

        if self.last_check_time is not None:
            result['LastCheckTime'] = self.last_check_time

        if self.level is not None:
            result['Level'] = self.level

        if self.record_assessment_detail is not None:
            result['RecordAssessmentDetail'] = self.record_assessment_detail

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AclTotalCount') is not None:
            self.acl_total_count = m.get('AclTotalCount')

        self.acls = []
        if m.get('Acls') is not None:
            for k1 in m.get('Acls'):
                temp_model = main_models.DescribeAclCheckResponseBodyCheckRecordAcls()
                self.acls.append(temp_model.from_map(k1))

        if m.get('CheckName') is not None:
            self.check_name = m.get('CheckName')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('LastCheckTime') is not None:
            self.last_check_time = m.get('LastCheckTime')

        if m.get('Level') is not None:
            self.level = m.get('Level')

        if m.get('RecordAssessmentDetail') is not None:
            self.record_assessment_detail = m.get('RecordAssessmentDetail')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        return self

class DescribeAclCheckResponseBodyCheckRecordAcls(DaraModel):
    def __init__(
        self,
        acl: main_models.DescribeAclCheckResponseBodyCheckRecordAclsAcl = None,
        acl_assessment_detail: str = None,
        acl_status: str = None,
        action_type: str = None,
        error_message: str = None,
        process_end_time: int = None,
        process_status: str = None,
        recommend_options: List[main_models.DescribeAclCheckResponseBodyCheckRecordAclsRecommendOptions] = None,
    ):
        # The access control policy check result.
        self.acl = acl
        # The assessment details of the access control policy.
        self.acl_assessment_detail = acl_assessment_detail
        # The check status of the access control policy.
        self.acl_status = acl_status
        # The action taken for rules that are being processed or have been processed. Valid values:
        # - CreateRule: Creates a policy.
        # - DeleteRule: Deletes a policy.
        # - DisableRule: Disables a policy.
        # - ModifyRule: Modifies a policy.
        # - ModifyAddressGroup: Modifies an IP address or domain name address book.
        # - ModifyPortGroup: Modifies a port address book.
        self.action_type = action_type
        # The error message.
        self.error_message = error_message
        # The time when the processing was completed.
        self.process_end_time = process_end_time
        # The processing status. Valid values:
        # 
        # 1. Pending: unprocessed.
        # 2. Success: processed.
        # 3. Processing: being processed.
        # 4. Ignored: ignored.
        # 5. Failed: failed to process.
        # 6. PendingOrFailed: unprocessed or failed to process.
        self.process_status = process_status
        # The recommended options.
        self.recommend_options = recommend_options

    def validate(self):
        if self.acl:
            self.acl.validate()
        if self.recommend_options:
            for v1 in self.recommend_options:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.acl is not None:
            result['Acl'] = self.acl.to_map()

        if self.acl_assessment_detail is not None:
            result['AclAssessmentDetail'] = self.acl_assessment_detail

        if self.acl_status is not None:
            result['AclStatus'] = self.acl_status

        if self.action_type is not None:
            result['ActionType'] = self.action_type

        if self.error_message is not None:
            result['ErrorMessage'] = self.error_message

        if self.process_end_time is not None:
            result['ProcessEndTime'] = self.process_end_time

        if self.process_status is not None:
            result['ProcessStatus'] = self.process_status

        result['RecommendOptions'] = []
        if self.recommend_options is not None:
            for k1 in self.recommend_options:
                result['RecommendOptions'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Acl') is not None:
            temp_model = main_models.DescribeAclCheckResponseBodyCheckRecordAclsAcl()
            self.acl = temp_model.from_map(m.get('Acl'))

        if m.get('AclAssessmentDetail') is not None:
            self.acl_assessment_detail = m.get('AclAssessmentDetail')

        if m.get('AclStatus') is not None:
            self.acl_status = m.get('AclStatus')

        if m.get('ActionType') is not None:
            self.action_type = m.get('ActionType')

        if m.get('ErrorMessage') is not None:
            self.error_message = m.get('ErrorMessage')

        if m.get('ProcessEndTime') is not None:
            self.process_end_time = m.get('ProcessEndTime')

        if m.get('ProcessStatus') is not None:
            self.process_status = m.get('ProcessStatus')

        self.recommend_options = []
        if m.get('RecommendOptions') is not None:
            for k1 in m.get('RecommendOptions'):
                temp_model = main_models.DescribeAclCheckResponseBodyCheckRecordAclsRecommendOptions()
                self.recommend_options.append(temp_model.from_map(k1))

        return self

class DescribeAclCheckResponseBodyCheckRecordAclsRecommendOptions(DaraModel):
    def __init__(
        self,
        action_type: str = None,
        recommend_content: main_models.DescribeAclCheckResponseBodyCheckRecordAclsRecommendOptionsRecommendContent = None,
    ):
        # The recommended action. Valid values:
        # - CreateRule: Creates a policy.
        # - DeleteRule: Deletes a policy.
        # - DisableRule: Disables a policy.
        # - ModifyRule: Modifies a policy.
        # - ModifyAddressGroup: Modifies an IP address or domain name address book.
        # - ModifyPortGroup: Modifies a port address book.
        self.action_type = action_type
        # The recommended content.
        self.recommend_content = recommend_content

    def validate(self):
        if self.recommend_content:
            self.recommend_content.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.action_type is not None:
            result['ActionType'] = self.action_type

        if self.recommend_content is not None:
            result['RecommendContent'] = self.recommend_content.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ActionType') is not None:
            self.action_type = m.get('ActionType')

        if m.get('RecommendContent') is not None:
            temp_model = main_models.DescribeAclCheckResponseBodyCheckRecordAclsRecommendOptionsRecommendContent()
            self.recommend_content = temp_model.from_map(m.get('RecommendContent'))

        return self

class DescribeAclCheckResponseBodyCheckRecordAclsRecommendOptionsRecommendContent(DaraModel):
    def __init__(
        self,
        acl_action: str = None,
        addresses: List[main_models.DescribeAclCheckResponseBodyCheckRecordAclsRecommendOptionsRecommendContentAddresses] = None,
        application_name_list: List[str] = None,
        description: str = None,
        dest_port: str = None,
        dest_port_group: str = None,
        dest_port_type: str = None,
        destination: str = None,
        destination_type: str = None,
        order: int = None,
        proto: str = None,
        release: str = None,
        source: str = None,
        source_type: str = None,
    ):
        # The action that Cloud Firewall performs on traffic in the access control policy. Valid values:
        # - accept: Allows the traffic.
        # - drop: Denies the traffic.
        # - log: Monitors the traffic.
        self.acl_action = acl_action
        # The address books.
        self.addresses = addresses
        # The list of application types supported by the access control policy.
        self.application_name_list = application_name_list
        # The description of the rule.
        self.description = description
        # The destination port of traffic in the access control policy. Valid values:
        # - If the protocol type is ICMP, DestPort is left empty.
        # > Access control on destination ports is not supported when the protocol type is ICMP.
        # - If the protocol type is TCP, UDP, or ANY, and the destination port type (DestPortType) is group, DestPort is left empty.
        # > If you set the destination port type to group (destination port address book), you do not need to specify a destination port number. All ports managed by the access control policy are included in the destination port address book.
        # - If the protocol type is TCP, UDP, or ANY, and the destination port type (DestPortType) is port, DestPort is the destination port number.
        self.dest_port = dest_port
        # The name of the destination port address book for traffic in the access control policy.
        # > If DestPortType is set to group, you must specify the name of the destination port address book.
        self.dest_port_group = dest_port_group
        # The destination port type of traffic in the access control policy. Valid values:
        # - port: Port.
        # - group: Port address book.
        self.dest_port_type = dest_port_type
        # The destination address in the access control policy.
        # If DestinationType is set to net, Destination is the destination CIDR block. Example: 1.2.XX.XX/24.
        # If DestinationType is set to group, Destination is the name of the destination address book. Example: db_group.
        # If DestinationType is set to domain, Destination is the destination domain name. Example: *.aliyuncs.com.
        # If DestinationType is set to location, Destination is the destination region. Example: ["BJ11", "ZB"].
        self.destination = destination
        # The destination address type in the access control policy. Valid values:
        # - net: Destination CIDR block.
        # - group: Destination address book.
        # - domain: Destination domain name.
        # - location: Destination region.
        self.destination_type = destination_type
        # The priority of the access control policy. The priority value starts from 1 and increments sequentially. A smaller value indicates a higher priority.
        self.order = order
        # The protocol type of traffic in the access control policy. Valid values:
        # - ANY (any protocol)
        # - TCP
        # - UDP
        # - ICMP
        self.proto = proto
        # Specifies whether the access control policy is enabled. By default, a policy is enabled after it is created. Valid values:
        # - true: The access control policy is enabled.
        # - false: The access control policy is not enabled.
        self.release = release
        # The source address in the access control policy. 
        # If SourceType is set to net, Source is the source CIDR block. Example: 1.1.XX.XX/24.
        # If SourceType is set to group, Source is the name of the source address book. Example: db_group.
        # If SourceType is set to location, Source is the source region. Example: ["BJ11", "ZB"].
        self.source = source
        # The source address type in the access control policy. Valid values:
        # - net: Source CIDR block.
        # - group: Source address book.
        # - location: Source region.
        self.source_type = source_type

    def validate(self):
        if self.addresses:
            for v1 in self.addresses:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.acl_action is not None:
            result['AclAction'] = self.acl_action

        result['Addresses'] = []
        if self.addresses is not None:
            for k1 in self.addresses:
                result['Addresses'].append(k1.to_map() if k1 else None)

        if self.application_name_list is not None:
            result['ApplicationNameList'] = self.application_name_list

        if self.description is not None:
            result['Description'] = self.description

        if self.dest_port is not None:
            result['DestPort'] = self.dest_port

        if self.dest_port_group is not None:
            result['DestPortGroup'] = self.dest_port_group

        if self.dest_port_type is not None:
            result['DestPortType'] = self.dest_port_type

        if self.destination is not None:
            result['Destination'] = self.destination

        if self.destination_type is not None:
            result['DestinationType'] = self.destination_type

        if self.order is not None:
            result['Order'] = self.order

        if self.proto is not None:
            result['Proto'] = self.proto

        if self.release is not None:
            result['Release'] = self.release

        if self.source is not None:
            result['Source'] = self.source

        if self.source_type is not None:
            result['SourceType'] = self.source_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AclAction') is not None:
            self.acl_action = m.get('AclAction')

        self.addresses = []
        if m.get('Addresses') is not None:
            for k1 in m.get('Addresses'):
                temp_model = main_models.DescribeAclCheckResponseBodyCheckRecordAclsRecommendOptionsRecommendContentAddresses()
                self.addresses.append(temp_model.from_map(k1))

        if m.get('ApplicationNameList') is not None:
            self.application_name_list = m.get('ApplicationNameList')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('DestPort') is not None:
            self.dest_port = m.get('DestPort')

        if m.get('DestPortGroup') is not None:
            self.dest_port_group = m.get('DestPortGroup')

        if m.get('DestPortType') is not None:
            self.dest_port_type = m.get('DestPortType')

        if m.get('Destination') is not None:
            self.destination = m.get('Destination')

        if m.get('DestinationType') is not None:
            self.destination_type = m.get('DestinationType')

        if m.get('Order') is not None:
            self.order = m.get('Order')

        if m.get('Proto') is not None:
            self.proto = m.get('Proto')

        if m.get('Release') is not None:
            self.release = m.get('Release')

        if m.get('Source') is not None:
            self.source = m.get('Source')

        if m.get('SourceType') is not None:
            self.source_type = m.get('SourceType')

        return self

class DescribeAclCheckResponseBodyCheckRecordAclsRecommendOptionsRecommendContentAddresses(DaraModel):
    def __init__(
        self,
        address: str = None,
        note: str = None,
    ):
        # The address in the address book.
        self.address = address
        # The description of the address.
        self.note = note

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.address is not None:
            result['Address'] = self.address

        if self.note is not None:
            result['Note'] = self.note

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Address') is not None:
            self.address = m.get('Address')

        if m.get('Note') is not None:
            self.note = m.get('Note')

        return self

class DescribeAclCheckResponseBodyCheckRecordAclsAcl(DaraModel):
    def __init__(
        self,
        acl_action: str = None,
        acl_uuid: str = None,
        address_list: List[str] = None,
        address_list_count: int = None,
        addresses: List[main_models.DescribeAclCheckResponseBodyCheckRecordAclsAclAddresses] = None,
        application_id: str = None,
        application_name: str = None,
        application_name_list: List[str] = None,
        auto_add_tag_ecs: int = None,
        create_time: int = None,
        description: str = None,
        dest_port: str = None,
        dest_port_group: str = None,
        dest_port_group_ports: List[str] = None,
        dest_port_type: str = None,
        destination: str = None,
        destination_group_cidrs: List[str] = None,
        destination_group_type: str = None,
        destination_type: str = None,
        direction: str = None,
        dns_result: str = None,
        dns_result_time: int = None,
        domain_resolve_type: int = None,
        end_time: int = None,
        group_name: str = None,
        group_type: str = None,
        group_uuid: str = None,
        hit_last_time: int = None,
        hit_times: int = None,
        ip_version: int = None,
        modify_time: int = None,
        nat_gateway_id: str = None,
        order: int = None,
        proto: str = None,
        reference_count: int = None,
        release: str = None,
        repeat_days: List[int] = None,
        repeat_end_time: str = None,
        repeat_start_time: str = None,
        repeat_type: str = None,
        source: str = None,
        source_group_cidrs: List[str] = None,
        source_group_type: str = None,
        source_type: str = None,
        spread_cnt: int = None,
        start_time: int = None,
        tag_list: List[main_models.DescribeAclCheckResponseBodyCheckRecordAclsAclTagList] = None,
        tag_relation: str = None,
        vpc_firewall_id: str = None,
    ):
        # The action that Cloud Firewall performs on the traffic in the access control policy. Valid values:
        # 
        # - **accept**: allows the traffic.
        # - **drop**: blocks the traffic.
        # - **log**: monitors the traffic.
        self.acl_action = acl_action
        # The UUID of the access control policy.
        self.acl_uuid = acl_uuid
        # The address information in the address book.
        self.address_list = address_list
        # The number of addresses in the address book.
        self.address_list_count = address_list_count
        # The list of addresses and notes.
        self.addresses = addresses
        # The ID of the application in the access control policy.
        self.application_id = application_id
        # The application types supported by the access control policies of VPC border firewalls. Use ApplicationNameList. Valid values:
        # 
        # - **HTTP**
        # - **HTTPS**
        # - **MySQL**
        # - **SMTP**
        # - **SMTPS**
        # - **RDP**
        # - **VNC**
        # - **SSH**
        # - **Redis**
        # - **MQTT**
        # - **MongoDB**
        # - **Memcache**
        # - **SSL**
        # - **ANY**: all application types of the access control policy.
        self.application_name = application_name
        # The list of application types supported by the access control policy. Valid values:
        # - **FTP**
        # - **HTTP**
        # - **HTTPS**
        # - **Memcache**
        # - **MongoDB**
        # - **MQTT**
        # - **MySQL**
        # - **RDP**
        # - **Redis**
        # - **SMTP**
        # - **SMTPS**
        # - **SSH**
        # - **SSL**
        # - **VNC**
        # - **ANY**: all application types.
        self.application_name_list = application_name_list
        # Specifies whether to automatically add the public IP addresses of newly matched ECS instances to the address book. Newly matched ECS instances refer to newly purchased ECS instances with tags configured or ECS instances with modified tags.
        self.auto_add_tag_ecs = auto_add_tag_ecs
        # The time when the policy was created. The value is a UNIX timestamp measured in seconds.
        self.create_time = create_time
        # The description of the access control policy.
        self.description = description
        # The destination port of the traffic in the access control policy.
        self.dest_port = dest_port
        # The type of the destination port in the access control policy. Valid values:
        # - **port**: port.
        # - **group**: port address book.
        self.dest_port_group = dest_port_group
        # The ports in the destination port address book.
        self.dest_port_group_ports = dest_port_group_ports
        # The type of the destination port in the access control policy. Valid values:
        # - **port**: port.
        # - **group**: port address book.
        self.dest_port_type = dest_port_type
        # The destination address in the access control policy. Fuzzy match is supported. The value of this parameter varies based on the destination type.
        # 
        # - If DestinationType is net, the destination address is an IP address block in CIDR format. Example: 10.0.3.0/24.
        # 
        # - If DestinationType is domain, the destination address is a domain name. Example: aliyun.
        # 
        # - If DestinationType is group, the destination address is the name of an address book. Example: db_group.
        # 
        # - If DestinationType is location, the destination address is the area name (for specific area positional encoding, see AddControlPolicy). Example: ["BJ11", "ZB"].
        # 
        # > If you do not specify this parameter, destination addresses of all types are queried.
        self.destination = destination
        # The CIDR blocks in the destination address book of the access control policy.
        self.destination_group_cidrs = destination_group_cidrs
        # The type of the destination address book in the access control policy. Valid values:
        # 
        # - **ip**: IP address book, which contains one or more CIDR blocks.
        # 
        # - **tag**: ECS tag-based address book, which contains the IP addresses of one or more ECS instances that have specific tags.
        # 
        # - **domain**: domain name address book, which contains one or more domain names.
        # 
        # - **threat**: threat intelligence address book, which contains one or more malicious IP addresses or domain names.
        # 
        # - **backsrc**: back-to-origin address book, which contains the back-to-origin IP addresses of one or more Anti-DDoS or WAF instances.
        self.destination_group_type = destination_group_type
        # The type of the destination address in the access control policy. Valid values:
        # 
        # - **net**: destination CIDR block.
        # - **group**: destination address book.
        # - **domain**: destination domain name.
        # - **location**: destination location.
        self.destination_type = destination_type
        # The traffic direction on the Internet. Valid values:
        # 
        # - **in**: inbound traffic access control.
        # - **out**: outbound traffic access control.
        self.direction = direction
        # The DNS resolution result.
        self.dns_result = dns_result
        # The timestamp of the DNS resolution. The value is a UNIX timestamp measured in seconds.
        self.dns_result_time = dns_result_time
        # The domain name resolution mode of the access control policy. Valid values:
        # 
        # * **FQDN**: FQDN-based resolution.
        # * **DNS**: DNS-based dynamic resolution.
        # * **FQDN_AND_DNS**: FQDN- and DNS-based dynamic resolution.
        self.domain_resolve_type = domain_resolve_type
        # The end time of the policy validity period for the access control policy. The value is a UNIX timestamp measured in seconds. The time must be on the hour or half-hour and must be at least 30 minutes later than the start time.
        # > If RepeatType is set to Permanent, EndTime is empty. If RepeatType is set to None, Daily, Weekly, or Monthly, EndTime is required.
        self.end_time = end_time
        # The name of the address book.
        self.group_name = group_name
        # The type of the address book. Valid values:
        # 
        # - **ip**: IP address book.
        # 
        # - **domain**: domain name address book.
        # 
        # - **port**: port address book.
        # 
        # - **tag**: ECS tag-based address book.
        # 
        # - **allCloud**: cloud service address book.
        # 
        # - **threat**: threat intelligence address book.
        self.group_type = group_type
        # The UUID of the address book.
        # 
        # To delete an address book for access control, you must provide the UUID of the address book. You can call the [DescribeAddressBook](https://help.aliyun.com/document_detail/138869.html) operation to obtain the UUID.
        self.group_uuid = group_uuid
        # The UNIX timestamp of the latest hit. The value is a UNIX timestamp measured in seconds.
        self.hit_last_time = hit_last_time
        # The number of hits of the access control policy.
        self.hit_times = hit_times
        # The IP address version. Valid values:
        # 
        # - **4**: IPv4.
        # - **6**: IPv6.
        self.ip_version = ip_version
        # The time when the policy was last modified. The value is a UNIX timestamp measured in seconds.
        self.modify_time = modify_time
        # The ID of the NAT gateway.
        self.nat_gateway_id = nat_gateway_id
        # The priority of the access control policy.
        # 
        # The priority starts from 1 and increases in ascending order. A smaller value indicates a higher priority.
        self.order = order
        # The protocol type of the traffic in the access control policy. Valid values:
        # 
        # - **TCP**
        # - **UDP**
        # - **ICMP**
        # - **ANY**: all protocol types.
        # > If you do not specify this parameter, all protocol types are queried.
        self.proto = proto
        # The number of times the address book is referenced.
        self.reference_count = reference_count
        # The status of the access control policy. Valid values:
        # 
        # - **true**: The access control policy is enabled.
        # 
        # - **false**: The access control policy is disabled.
        self.release = release
        # The recurrence days of the policy validity period for the access control policy.
        # > If RepeatType is set to Weekly, valid values are 0 to 6. A week starts on Sunday.
        # > If RepeatType is set to Monthly, valid values are 1 to 31.
        self.repeat_days = repeat_days
        # The recurrence end time of the policy validity period for the access control policy. Example: 23:30. The time must be on the hour or half-hour and must be at least 30 minutes later than the recurrence start time.
        # > If RepeatType is set to Permanent or None, RepeatEndTime is empty. If RepeatType is set to Daily, Weekly, or Monthly, RepeatEndTime is required.
        # > The time is in the HH:mm format (24-hour clock). Examples: 08:00 and 23:30.
        self.repeat_end_time = repeat_end_time
        # The recurrence start time of the policy validity period for the access control policy. Example: 08:00. The time must be on the hour or half-hour and must be at least 30 minutes earlier than the recurrence end time.
        # > If RepeatType is set to Permanent or None, RepeatStartTime is empty. If RepeatType is set to Daily, Weekly, or Monthly, RepeatStartTime is required.
        # > The time is in the HH:mm format (24-hour clock). Examples: 08:00 and 23:30.
        self.repeat_start_time = repeat_start_time
        # The recurrence type of the policy validity period for the access control policy. Valid values:
        # - **Permanent** (default): always.
        # - **None**: specified single time.
        # - **Daily**: every day.
        # - **Weekly**: every week.
        # - **Monthly**: every month.
        self.repeat_type = repeat_type
        # The source address in the access control policy. Valid values:
        # 
        # - If SourceType is net, the source address is an IP address block in CIDR format. Example: 192.0.XX.XX/24.
        # - If SourceType is group, the source address is the name of a source address book. Example: db_group.
        # - If SourceType is location, the source address is an area (for specific area positional encoding, see [AddControlPolicy](https://help.aliyun.com/document_detail/138867.html)). Example: ["BJ11", "ZB"\].
        self.source = source
        # The CIDR blocks in the source address book of the access control policy.
        self.source_group_cidrs = source_group_cidrs
        # The type of the source address book in the access control policy. Valid values:
        # 
        # - **ip**: IP address book, which contains one or more CIDR blocks.
        # 
        # - **tag**: ECS tag-based address book, which contains the IP addresses of one or more ECS instances that have specific tags.
        # 
        # - **domain**: domain name address book, which contains one or more domain names.
        # 
        # - **threat**: threat intelligence address book, which contains one or more malicious IP addresses or domain names.
        # 
        # - **backsrc**: back-to-origin address book, which contains the back-to-origin IP addresses of one or more Anti-DDoS or WAF instances.
        self.source_group_type = source_group_type
        # The type of the source address in the access control policy. Valid values:
        # 
        # - **net**: source CIDR block.
        # - **group**: source address book.
        # - **location**: source location.
        self.source_type = source_type
        # The quota consumed by the access control policy, which is the sum of the quota consumed by each policy. Quota consumed by a single policy = Number of source addresses (number of CIDR blocks or locations) × Number of destination addresses (number of CIDR blocks, locations, or domain names) × Number of port ranges × Number of applications.
        self.spread_cnt = spread_cnt
        # The start time of the query. The value is a UNIX timestamp measured in seconds.
        self.start_time = start_time
        # The list of ECS tags.
        self.tag_list = tag_list
        # The relationship between multiple ECS labels. Valid values:
        # 
        # - **and**: The logical AND relation is used. Only the public IP addresses of Elastic Compute Service (ECS) instances that match multiple labels at the same time are added to the address book.
        # 
        # - **or**: The logical OR relation is used. The public IP addresses of Elastic Compute Service (ECS) instances that match any of the labels are added to the address book.
        self.tag_relation = tag_relation
        # The instance ID of the VPC border firewall.
        self.vpc_firewall_id = vpc_firewall_id

    def validate(self):
        if self.addresses:
            for v1 in self.addresses:
                 if v1:
                    v1.validate()
        if self.tag_list:
            for v1 in self.tag_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.acl_action is not None:
            result['AclAction'] = self.acl_action

        if self.acl_uuid is not None:
            result['AclUuid'] = self.acl_uuid

        if self.address_list is not None:
            result['AddressList'] = self.address_list

        if self.address_list_count is not None:
            result['AddressListCount'] = self.address_list_count

        result['Addresses'] = []
        if self.addresses is not None:
            for k1 in self.addresses:
                result['Addresses'].append(k1.to_map() if k1 else None)

        if self.application_id is not None:
            result['ApplicationId'] = self.application_id

        if self.application_name is not None:
            result['ApplicationName'] = self.application_name

        if self.application_name_list is not None:
            result['ApplicationNameList'] = self.application_name_list

        if self.auto_add_tag_ecs is not None:
            result['AutoAddTagEcs'] = self.auto_add_tag_ecs

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.description is not None:
            result['Description'] = self.description

        if self.dest_port is not None:
            result['DestPort'] = self.dest_port

        if self.dest_port_group is not None:
            result['DestPortGroup'] = self.dest_port_group

        if self.dest_port_group_ports is not None:
            result['DestPortGroupPorts'] = self.dest_port_group_ports

        if self.dest_port_type is not None:
            result['DestPortType'] = self.dest_port_type

        if self.destination is not None:
            result['Destination'] = self.destination

        if self.destination_group_cidrs is not None:
            result['DestinationGroupCidrs'] = self.destination_group_cidrs

        if self.destination_group_type is not None:
            result['DestinationGroupType'] = self.destination_group_type

        if self.destination_type is not None:
            result['DestinationType'] = self.destination_type

        if self.direction is not None:
            result['Direction'] = self.direction

        if self.dns_result is not None:
            result['DnsResult'] = self.dns_result

        if self.dns_result_time is not None:
            result['DnsResultTime'] = self.dns_result_time

        if self.domain_resolve_type is not None:
            result['DomainResolveType'] = self.domain_resolve_type

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.group_name is not None:
            result['GroupName'] = self.group_name

        if self.group_type is not None:
            result['GroupType'] = self.group_type

        if self.group_uuid is not None:
            result['GroupUuid'] = self.group_uuid

        if self.hit_last_time is not None:
            result['HitLastTime'] = self.hit_last_time

        if self.hit_times is not None:
            result['HitTimes'] = self.hit_times

        if self.ip_version is not None:
            result['IpVersion'] = self.ip_version

        if self.modify_time is not None:
            result['ModifyTime'] = self.modify_time

        if self.nat_gateway_id is not None:
            result['NatGatewayId'] = self.nat_gateway_id

        if self.order is not None:
            result['Order'] = self.order

        if self.proto is not None:
            result['Proto'] = self.proto

        if self.reference_count is not None:
            result['ReferenceCount'] = self.reference_count

        if self.release is not None:
            result['Release'] = self.release

        if self.repeat_days is not None:
            result['RepeatDays'] = self.repeat_days

        if self.repeat_end_time is not None:
            result['RepeatEndTime'] = self.repeat_end_time

        if self.repeat_start_time is not None:
            result['RepeatStartTime'] = self.repeat_start_time

        if self.repeat_type is not None:
            result['RepeatType'] = self.repeat_type

        if self.source is not None:
            result['Source'] = self.source

        if self.source_group_cidrs is not None:
            result['SourceGroupCidrs'] = self.source_group_cidrs

        if self.source_group_type is not None:
            result['SourceGroupType'] = self.source_group_type

        if self.source_type is not None:
            result['SourceType'] = self.source_type

        if self.spread_cnt is not None:
            result['SpreadCnt'] = self.spread_cnt

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        result['TagList'] = []
        if self.tag_list is not None:
            for k1 in self.tag_list:
                result['TagList'].append(k1.to_map() if k1 else None)

        if self.tag_relation is not None:
            result['TagRelation'] = self.tag_relation

        if self.vpc_firewall_id is not None:
            result['VpcFirewallId'] = self.vpc_firewall_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AclAction') is not None:
            self.acl_action = m.get('AclAction')

        if m.get('AclUuid') is not None:
            self.acl_uuid = m.get('AclUuid')

        if m.get('AddressList') is not None:
            self.address_list = m.get('AddressList')

        if m.get('AddressListCount') is not None:
            self.address_list_count = m.get('AddressListCount')

        self.addresses = []
        if m.get('Addresses') is not None:
            for k1 in m.get('Addresses'):
                temp_model = main_models.DescribeAclCheckResponseBodyCheckRecordAclsAclAddresses()
                self.addresses.append(temp_model.from_map(k1))

        if m.get('ApplicationId') is not None:
            self.application_id = m.get('ApplicationId')

        if m.get('ApplicationName') is not None:
            self.application_name = m.get('ApplicationName')

        if m.get('ApplicationNameList') is not None:
            self.application_name_list = m.get('ApplicationNameList')

        if m.get('AutoAddTagEcs') is not None:
            self.auto_add_tag_ecs = m.get('AutoAddTagEcs')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('DestPort') is not None:
            self.dest_port = m.get('DestPort')

        if m.get('DestPortGroup') is not None:
            self.dest_port_group = m.get('DestPortGroup')

        if m.get('DestPortGroupPorts') is not None:
            self.dest_port_group_ports = m.get('DestPortGroupPorts')

        if m.get('DestPortType') is not None:
            self.dest_port_type = m.get('DestPortType')

        if m.get('Destination') is not None:
            self.destination = m.get('Destination')

        if m.get('DestinationGroupCidrs') is not None:
            self.destination_group_cidrs = m.get('DestinationGroupCidrs')

        if m.get('DestinationGroupType') is not None:
            self.destination_group_type = m.get('DestinationGroupType')

        if m.get('DestinationType') is not None:
            self.destination_type = m.get('DestinationType')

        if m.get('Direction') is not None:
            self.direction = m.get('Direction')

        if m.get('DnsResult') is not None:
            self.dns_result = m.get('DnsResult')

        if m.get('DnsResultTime') is not None:
            self.dns_result_time = m.get('DnsResultTime')

        if m.get('DomainResolveType') is not None:
            self.domain_resolve_type = m.get('DomainResolveType')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('GroupName') is not None:
            self.group_name = m.get('GroupName')

        if m.get('GroupType') is not None:
            self.group_type = m.get('GroupType')

        if m.get('GroupUuid') is not None:
            self.group_uuid = m.get('GroupUuid')

        if m.get('HitLastTime') is not None:
            self.hit_last_time = m.get('HitLastTime')

        if m.get('HitTimes') is not None:
            self.hit_times = m.get('HitTimes')

        if m.get('IpVersion') is not None:
            self.ip_version = m.get('IpVersion')

        if m.get('ModifyTime') is not None:
            self.modify_time = m.get('ModifyTime')

        if m.get('NatGatewayId') is not None:
            self.nat_gateway_id = m.get('NatGatewayId')

        if m.get('Order') is not None:
            self.order = m.get('Order')

        if m.get('Proto') is not None:
            self.proto = m.get('Proto')

        if m.get('ReferenceCount') is not None:
            self.reference_count = m.get('ReferenceCount')

        if m.get('Release') is not None:
            self.release = m.get('Release')

        if m.get('RepeatDays') is not None:
            self.repeat_days = m.get('RepeatDays')

        if m.get('RepeatEndTime') is not None:
            self.repeat_end_time = m.get('RepeatEndTime')

        if m.get('RepeatStartTime') is not None:
            self.repeat_start_time = m.get('RepeatStartTime')

        if m.get('RepeatType') is not None:
            self.repeat_type = m.get('RepeatType')

        if m.get('Source') is not None:
            self.source = m.get('Source')

        if m.get('SourceGroupCidrs') is not None:
            self.source_group_cidrs = m.get('SourceGroupCidrs')

        if m.get('SourceGroupType') is not None:
            self.source_group_type = m.get('SourceGroupType')

        if m.get('SourceType') is not None:
            self.source_type = m.get('SourceType')

        if m.get('SpreadCnt') is not None:
            self.spread_cnt = m.get('SpreadCnt')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        self.tag_list = []
        if m.get('TagList') is not None:
            for k1 in m.get('TagList'):
                temp_model = main_models.DescribeAclCheckResponseBodyCheckRecordAclsAclTagList()
                self.tag_list.append(temp_model.from_map(k1))

        if m.get('TagRelation') is not None:
            self.tag_relation = m.get('TagRelation')

        if m.get('VpcFirewallId') is not None:
            self.vpc_firewall_id = m.get('VpcFirewallId')

        return self

class DescribeAclCheckResponseBodyCheckRecordAclsAclTagList(DaraModel):
    def __init__(
        self,
        tag_key: str = None,
        tag_value: str = None,
    ):
        # The key of the ECS tag.
        self.tag_key = tag_key
        # The value of the ECS tag.
        self.tag_value = tag_value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.tag_key is not None:
            result['TagKey'] = self.tag_key

        if self.tag_value is not None:
            result['TagValue'] = self.tag_value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('TagKey') is not None:
            self.tag_key = m.get('TagKey')

        if m.get('TagValue') is not None:
            self.tag_value = m.get('TagValue')

        return self

class DescribeAclCheckResponseBodyCheckRecordAclsAclAddresses(DaraModel):
    def __init__(
        self,
        address: str = None,
        note: str = None,
    ):
        # The address information in the address book.
        self.address = address
        # The note.
        self.note = note

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.address is not None:
            result['Address'] = self.address

        if self.note is not None:
            result['Note'] = self.note

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Address') is not None:
            self.address = m.get('Address')

        if m.get('Note') is not None:
            self.note = m.get('Note')

        return self

