# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListInstancesRequest(DaraModel):
    def __init__(
        self,
        db_type: str = None,
        env_type: str = None,
        instance_source: str = None,
        instance_state: str = None,
        net_type: str = None,
        page_number: int = None,
        page_size: int = None,
        real_login_user_uid: str = None,
        region: str = None,
        search_key: str = None,
        sell_trust: bool = None,
        tid: int = None,
    ):
        # The database type. For valid values, see [DbType parameter description](https://help.aliyun.com/document_detail/198106.html).
        self.db_type = db_type
        # The environment type. Valid values:
        # - **product**: production environment
        # - **dev**: development environment
        # - **pre**: pre-release environment
        # - **test**: test environment
        # - **sit**: SIT environment
        # - **uat**: UAT environment
        # - **pet**: stress testing environment
        # - **stag**: STAG environment
        self.env_type = env_type
        # The instance source. Valid values:
        # 
        # - **PUBLIC_OWN**: self-managed instance on the Internet
        # - **RDS**: ApsaraDB RDS instance
        # - **ECS_OWN**: self-managed instance on an ECS instance
        # - **VPC_IDC**: self-managed instance in a VPC-connected IDC
        self.instance_source = instance_source
        # The instance status. Valid values:
        # - **NORMAL**: normal
        # - **DISABLE**: disabled
        self.instance_state = instance_state
        # The network type of the instance. Valid values:
        # - **CLASSIC**: classic network
        # - **VPC**: VPC
        self.net_type = net_type
        # The page number.
        self.page_number = page_number
        # The number of entries per page. The value cannot exceed 100.
        self.page_size = page_size
        # The Alibaba Cloud account UID of the user who calls the API.
        self.real_login_user_uid = real_login_user_uid
        # The region ID of the instance.
        self.region = region
        # The search keyword.
        self.search_key = search_key
        # Specifies whether to filter instances by security hosting status. Valid values:
        # 
        # - **true**: Only instances with security hosting enabled are returned.
        # - **false**: Only instances with security hosting disabled are returned.
        # - Not specified: Instances are not filtered by security hosting status.
        self.sell_trust = sell_trust
        # The tenant ID. You can call the [GetUserActiveTenant](https://help.aliyun.com/document_detail/198073.html) operation to obtain the value of this parameter.
        self.tid = tid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.db_type is not None:
            result['DbType'] = self.db_type

        if self.env_type is not None:
            result['EnvType'] = self.env_type

        if self.instance_source is not None:
            result['InstanceSource'] = self.instance_source

        if self.instance_state is not None:
            result['InstanceState'] = self.instance_state

        if self.net_type is not None:
            result['NetType'] = self.net_type

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.real_login_user_uid is not None:
            result['RealLoginUserUid'] = self.real_login_user_uid

        if self.region is not None:
            result['Region'] = self.region

        if self.search_key is not None:
            result['SearchKey'] = self.search_key

        if self.sell_trust is not None:
            result['SellTrust'] = self.sell_trust

        if self.tid is not None:
            result['Tid'] = self.tid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DbType') is not None:
            self.db_type = m.get('DbType')

        if m.get('EnvType') is not None:
            self.env_type = m.get('EnvType')

        if m.get('InstanceSource') is not None:
            self.instance_source = m.get('InstanceSource')

        if m.get('InstanceState') is not None:
            self.instance_state = m.get('InstanceState')

        if m.get('NetType') is not None:
            self.net_type = m.get('NetType')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RealLoginUserUid') is not None:
            self.real_login_user_uid = m.get('RealLoginUserUid')

        if m.get('Region') is not None:
            self.region = m.get('Region')

        if m.get('SearchKey') is not None:
            self.search_key = m.get('SearchKey')

        if m.get('SellTrust') is not None:
            self.sell_trust = m.get('SellTrust')

        if m.get('Tid') is not None:
            self.tid = m.get('Tid')

        return self

