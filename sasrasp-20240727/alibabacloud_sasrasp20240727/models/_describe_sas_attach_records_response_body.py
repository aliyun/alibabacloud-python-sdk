# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sasrasp20240727 import models as main_models
from darabonba.model import DaraModel

class DescribeSasAttachRecordsResponseBody(DaraModel):
    def __init__(
        self,
        access_list: List[main_models.DescribeSasAttachRecordsResponseBodyAccessList] = None,
        request_id: str = None,
        total_count: int = None,
    ):
        # The list of RASP probe access records, which can include host or SAE application access records.
        self.access_list = access_list
        # The request ID.
        self.request_id = request_id
        # The total number of access records. When SAE records are involved, the filtering and merging rules for the list and count are not completely consistent. This value is not guaranteed to be equal to the total number of records counted according to the list rules.
        self.total_count = total_count

    def validate(self):
        if self.access_list:
            for v1 in self.access_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['AccessList'] = []
        if self.access_list is not None:
            for k1 in self.access_list:
                result['AccessList'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.access_list = []
        if m.get('AccessList') is not None:
            for k1 in m.get('AccessList'):
                temp_model = main_models.DescribeSasAttachRecordsResponseBodyAccessList()
                self.access_list.append(temp_model.from_map(k1))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class DescribeSasAttachRecordsResponseBodyAccessList(DaraModel):
    def __init__(
        self,
        all_attach_num: int = None,
        asset_type: str = None,
        attach_region_id: str = None,
        attach_state: int = None,
        attach_switch: str = None,
        install_msg: str = None,
        install_state: int = None,
        instance_name: str = None,
        internet_ip: str = None,
        intranet_ip: str = None,
        success_attach_num: int = None,
        target_id: str = None,
        vendor_name: str = None,
    ):
        # The total number of accessed assets.
        self.all_attach_num = all_attach_num
        # The type of the accessed asset. Valid values:
        # - host: Host.
        # - sae: SAE application.
        self.asset_type = asset_type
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
        # The RASP probe installation message.
        self.install_msg = install_msg
        # The RASP probe installation status. Valid values:
        # - 0: Installation succeeded.
        # - 1: Installing.
        # - 2: Installation failed.
        # - 3: Installation timed out.
        # - 4: Uninstallation succeeded.
        # - 5: Uninstalling.
        # - 6: Uninstallation failed.
        # - 7: Uninstallation timed out.
        self.install_state = install_state
        # The instance name.
        self.instance_name = instance_name
        # The public IP address.
        self.internet_ip = internet_ip
        # The private IP address.
        self.intranet_ip = intranet_ip
        # The number of successfully accessed assets.
        self.success_attach_num = success_attach_num
        # The target ID.
        self.target_id = target_id
        # The name of the vendor to which the asset belongs.
        self.vendor_name = vendor_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.all_attach_num is not None:
            result['AllAttachNum'] = self.all_attach_num

        if self.asset_type is not None:
            result['AssetType'] = self.asset_type

        if self.attach_region_id is not None:
            result['AttachRegionId'] = self.attach_region_id

        if self.attach_state is not None:
            result['AttachState'] = self.attach_state

        if self.attach_switch is not None:
            result['AttachSwitch'] = self.attach_switch

        if self.install_msg is not None:
            result['InstallMsg'] = self.install_msg

        if self.install_state is not None:
            result['InstallState'] = self.install_state

        if self.instance_name is not None:
            result['InstanceName'] = self.instance_name

        if self.internet_ip is not None:
            result['InternetIp'] = self.internet_ip

        if self.intranet_ip is not None:
            result['IntranetIp'] = self.intranet_ip

        if self.success_attach_num is not None:
            result['SuccessAttachNum'] = self.success_attach_num

        if self.target_id is not None:
            result['TargetId'] = self.target_id

        if self.vendor_name is not None:
            result['VendorName'] = self.vendor_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AllAttachNum') is not None:
            self.all_attach_num = m.get('AllAttachNum')

        if m.get('AssetType') is not None:
            self.asset_type = m.get('AssetType')

        if m.get('AttachRegionId') is not None:
            self.attach_region_id = m.get('AttachRegionId')

        if m.get('AttachState') is not None:
            self.attach_state = m.get('AttachState')

        if m.get('AttachSwitch') is not None:
            self.attach_switch = m.get('AttachSwitch')

        if m.get('InstallMsg') is not None:
            self.install_msg = m.get('InstallMsg')

        if m.get('InstallState') is not None:
            self.install_state = m.get('InstallState')

        if m.get('InstanceName') is not None:
            self.instance_name = m.get('InstanceName')

        if m.get('InternetIp') is not None:
            self.internet_ip = m.get('InternetIp')

        if m.get('IntranetIp') is not None:
            self.intranet_ip = m.get('IntranetIp')

        if m.get('SuccessAttachNum') is not None:
            self.success_attach_num = m.get('SuccessAttachNum')

        if m.get('TargetId') is not None:
            self.target_id = m.get('TargetId')

        if m.get('VendorName') is not None:
            self.vendor_name = m.get('VendorName')

        return self

