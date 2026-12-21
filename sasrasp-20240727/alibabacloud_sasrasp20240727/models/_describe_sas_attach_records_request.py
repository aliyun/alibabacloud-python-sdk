# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class DescribeSasAttachRecordsRequest(DaraModel):
    def __init__(
        self,
        application_id: str = None,
        attach_region_id: str = None,
        attach_state: int = None,
        attach_switch: str = None,
        ecs_uu_id: str = None,
        host_id_list: List[str] = None,
        install_state: str = None,
        instance_name: str = None,
        internet_ip: str = None,
        intranet_ip: str = None,
        lang: str = None,
        page_number: int = None,
        page_size: int = None,
        sae_app_id: str = None,
        vendor_name: str = None,
    ):
        # The application ID.
        # 
        # This parameter is required.
        self.application_id = application_id
        # The region ID of the accessed asset.
        self.attach_region_id = attach_region_id
        # The accessed state of the RASP probe. Valid values:
        # - 0: All accessed.
        # - 1: Partially accessed.
        # - 2: Access failed.
        # - 3: Accessing.
        # - 4: Not accessed.
        self.attach_state = attach_state
        # The RASP probe access switch. Valid values:
        # - ON: Enabled.
        # - OFF: Disabled.
        self.attach_switch = attach_switch
        # The UUID of the ECS asset in Security Center. If both EcsUuID and HostIdList are specified, only records that meet both conditions are returned.
        self.ecs_uu_id = ecs_uu_id
        # The host ID list. If both EcsUuID and HostIdList are specified, only records that meet both conditions are returned.
        self.host_id_list = host_id_list
        # The RASP probe installation status. The value is a numeric string and has the same meaning as the response parameter InstallState. Valid values:
        # - 0: Installation succeeded.
        # - 1: Installing.
        # - 2: Installation failed.
        # - 3: Installation timed out.
        # - 4: Uninstallation succeeded.
        # - 5: Uninstalling.
        # - 6: Uninstallation failed.
        # - 7: Uninstallation timed out.
        # 
        # The list and count of host access records are filtered by this parameter. The list of SAE access records is not filtered by this parameter. If SaeAppId is specified, the SAE count is filtered by this parameter. If SaeAppId is not specified, neither the merged SAE list nor the count is filtered by this parameter.
        self.install_state = install_state
        # The instance name.
        self.instance_name = instance_name
        # The public IP address.
        self.internet_ip = internet_ip
        # The private IP address.
        self.intranet_ip = intranet_ip
        # The compatibility parameter. This parameter does not affect the response.
        self.lang = lang
        # The page number. Pages start from 1.
        # 
        # This parameter is required.
        self.page_number = page_number
        # The number of entries to return on each page. Valid values: 1 to 100.
        # 
        # This parameter is required.
        self.page_size = page_size
        # The application ID of Serverless App Engine (SAE) under the current account. The application is not required to belong to the application group specified by ApplicationId.
        self.sae_app_id = sae_app_id
        # The name of the vendor to which the asset belongs.
        self.vendor_name = vendor_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.application_id is not None:
            result['ApplicationId'] = self.application_id

        if self.attach_region_id is not None:
            result['AttachRegionId'] = self.attach_region_id

        if self.attach_state is not None:
            result['AttachState'] = self.attach_state

        if self.attach_switch is not None:
            result['AttachSwitch'] = self.attach_switch

        if self.ecs_uu_id is not None:
            result['EcsUuID'] = self.ecs_uu_id

        if self.host_id_list is not None:
            result['HostIdList'] = self.host_id_list

        if self.install_state is not None:
            result['InstallState'] = self.install_state

        if self.instance_name is not None:
            result['InstanceName'] = self.instance_name

        if self.internet_ip is not None:
            result['InternetIp'] = self.internet_ip

        if self.intranet_ip is not None:
            result['IntranetIp'] = self.intranet_ip

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.sae_app_id is not None:
            result['SaeAppId'] = self.sae_app_id

        if self.vendor_name is not None:
            result['VendorName'] = self.vendor_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ApplicationId') is not None:
            self.application_id = m.get('ApplicationId')

        if m.get('AttachRegionId') is not None:
            self.attach_region_id = m.get('AttachRegionId')

        if m.get('AttachState') is not None:
            self.attach_state = m.get('AttachState')

        if m.get('AttachSwitch') is not None:
            self.attach_switch = m.get('AttachSwitch')

        if m.get('EcsUuID') is not None:
            self.ecs_uu_id = m.get('EcsUuID')

        if m.get('HostIdList') is not None:
            self.host_id_list = m.get('HostIdList')

        if m.get('InstallState') is not None:
            self.install_state = m.get('InstallState')

        if m.get('InstanceName') is not None:
            self.instance_name = m.get('InstanceName')

        if m.get('InternetIp') is not None:
            self.internet_ip = m.get('InternetIp')

        if m.get('IntranetIp') is not None:
            self.intranet_ip = m.get('IntranetIp')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('SaeAppId') is not None:
            self.sae_app_id = m.get('SaeAppId')

        if m.get('VendorName') is not None:
            self.vendor_name = m.get('VendorName')

        return self

