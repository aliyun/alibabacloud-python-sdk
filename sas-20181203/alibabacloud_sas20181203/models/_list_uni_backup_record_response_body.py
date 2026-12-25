# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sas20181203 import models as main_models
from darabonba.model import DaraModel

class ListUniBackupRecordResponseBody(DaraModel):
    def __init__(
        self,
        page_info: main_models.ListUniBackupRecordResponseBodyPageInfo = None,
        request_id: str = None,
        uni_backup_record_list: List[main_models.ListUniBackupRecordResponseBodyUniBackupRecordList] = None,
    ):
        # The page information during paging in a paged query.
        self.page_info = page_info
        # The ID of the request.
        self.request_id = request_id
        # The list of database backup records.
        # > If the list is empty, it indicates that the current account has no anti-ransomware database backup records. Backup records are queried by Security Center from the Hybrid Backup Recovery (HBR) service. If the anti-ransomware feature is not activated or no database backups are created for the server, this field returns an empty array.
        self.uni_backup_record_list = uni_backup_record_list

    def validate(self):
        if self.page_info:
            self.page_info.validate()
        if self.uni_backup_record_list:
            for v1 in self.uni_backup_record_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.page_info is not None:
            result['PageInfo'] = self.page_info.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        result['UniBackupRecordList'] = []
        if self.uni_backup_record_list is not None:
            for k1 in self.uni_backup_record_list:
                result['UniBackupRecordList'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PageInfo') is not None:
            temp_model = main_models.ListUniBackupRecordResponseBodyPageInfo()
            self.page_info = temp_model.from_map(m.get('PageInfo'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        self.uni_backup_record_list = []
        if m.get('UniBackupRecordList') is not None:
            for k1 in m.get('UniBackupRecordList'):
                temp_model = main_models.ListUniBackupRecordResponseBodyUniBackupRecordList()
                self.uni_backup_record_list.append(temp_model.from_map(k1))

        return self

class ListUniBackupRecordResponseBodyUniBackupRecordList(DaraModel):
    def __init__(
        self,
        backup_end_time: int = None,
        backup_start_time: int = None,
        database_name: str = None,
        database_type: str = None,
        error_message_list: List[str] = None,
        instance_id: str = None,
        instance_name: str = None,
        instance_uuid: str = None,
        internet_ip: str = None,
        intranet_ip: str = None,
        ip: str = None,
        region_id: str = None,
        state: str = None,
        subtype: str = None,
        uuid: str = None,
    ):
        # The end time of the backup. The value is a timestamp in milliseconds.
        self.backup_end_time = backup_end_time
        # The start time of the backup. The value is a timestamp in milliseconds.
        self.backup_start_time = backup_start_time
        # The name of the database.
        self.database_name = database_name
        # The database type. Valid values:
        # 
        # - **MYSQL**
        # - **ORACLE**
        # - **MSSQL**
        self.database_type = database_type
        # The list of backup error messages.
        self.error_message_list = error_message_list
        # The instance ID of the server.
        self.instance_id = instance_id
        # The name of the server.
        self.instance_name = instance_name
        # The unique ID of the database instance on the server.
        self.instance_uuid = instance_uuid
        # The public IP address of the server.
        self.internet_ip = internet_ip
        # The private IP address of the server.
        self.intranet_ip = intranet_ip
        # The IP address of the server.
        # 
        # > If a public IP address exists, this value is the public IP address. If no public IP address exists but a private IP address exists, this value is the private IP address.
        self.ip = ip
        # The region ID of the instance.
        self.region_id = region_id
        # The backup status. Valid values:
        # - **completed**: Successful.
        # - **error**: Failed.
        # - **canceled**: Canceled.
        self.state = state
        # The backup type. Valid values:
        # 
        # - *full*: Full backup.
        # - *incremental*: Incremental backup.
        self.subtype = subtype
        # The UUID of the server.
        self.uuid = uuid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.backup_end_time is not None:
            result['BackupEndTime'] = self.backup_end_time

        if self.backup_start_time is not None:
            result['BackupStartTime'] = self.backup_start_time

        if self.database_name is not None:
            result['DatabaseName'] = self.database_name

        if self.database_type is not None:
            result['DatabaseType'] = self.database_type

        if self.error_message_list is not None:
            result['ErrorMessageList'] = self.error_message_list

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.instance_name is not None:
            result['InstanceName'] = self.instance_name

        if self.instance_uuid is not None:
            result['InstanceUuid'] = self.instance_uuid

        if self.internet_ip is not None:
            result['InternetIp'] = self.internet_ip

        if self.intranet_ip is not None:
            result['IntranetIp'] = self.intranet_ip

        if self.ip is not None:
            result['Ip'] = self.ip

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.state is not None:
            result['State'] = self.state

        if self.subtype is not None:
            result['Subtype'] = self.subtype

        if self.uuid is not None:
            result['Uuid'] = self.uuid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BackupEndTime') is not None:
            self.backup_end_time = m.get('BackupEndTime')

        if m.get('BackupStartTime') is not None:
            self.backup_start_time = m.get('BackupStartTime')

        if m.get('DatabaseName') is not None:
            self.database_name = m.get('DatabaseName')

        if m.get('DatabaseType') is not None:
            self.database_type = m.get('DatabaseType')

        if m.get('ErrorMessageList') is not None:
            self.error_message_list = m.get('ErrorMessageList')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('InstanceName') is not None:
            self.instance_name = m.get('InstanceName')

        if m.get('InstanceUuid') is not None:
            self.instance_uuid = m.get('InstanceUuid')

        if m.get('InternetIp') is not None:
            self.internet_ip = m.get('InternetIp')

        if m.get('IntranetIp') is not None:
            self.intranet_ip = m.get('IntranetIp')

        if m.get('Ip') is not None:
            self.ip = m.get('Ip')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('State') is not None:
            self.state = m.get('State')

        if m.get('Subtype') is not None:
            self.subtype = m.get('Subtype')

        if m.get('Uuid') is not None:
            self.uuid = m.get('Uuid')

        return self

class ListUniBackupRecordResponseBodyPageInfo(DaraModel):
    def __init__(
        self,
        count: int = None,
        current_page: int = None,
        page_size: int = None,
        total_count: int = None,
    ):
        # The number of entries displayed on the current page during paging in a paged query.
        self.count = count
        # The page number of the current page displayed during paging in a paged query.
        self.current_page = current_page
        # The amount of statistics information displayed per page during paging in a paged query.
        self.page_size = page_size
        # The total number of returned entries.
        self.total_count = total_count

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.count is not None:
            result['Count'] = self.count

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Count') is not None:
            self.count = m.get('Count')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

