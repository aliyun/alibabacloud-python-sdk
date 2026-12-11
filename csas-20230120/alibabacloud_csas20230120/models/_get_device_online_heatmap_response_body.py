# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_csas20230120 import models as main_models
from darabonba.model import DaraModel

class GetDeviceOnlineHeatmapResponseBody(DaraModel):
    def __init__(
        self,
        device_online_details: List[main_models.GetDeviceOnlineHeatmapResponseBodyDeviceOnlineDetails] = None,
        device_online_heatmap: List[List[int]] = None,
        request_id: str = None,
    ):
        # The minute-level heartbeat details of the user endpoint device, sorted in ascending order by minute timestamp. A maximum of one record is retained per minute for the same device. Some online minutes may only have heatmap ticks without heartbeat details. An empty array is returned if no heartbeat details exist within the query range.
        self.device_online_details = device_online_details
        # The distribution of online periods.
        self.device_online_heatmap = device_online_heatmap
        # The ID of the request.
        self.request_id = request_id

    def validate(self):
        if self.device_online_details:
            for v1 in self.device_online_details:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['DeviceOnlineDetails'] = []
        if self.device_online_details is not None:
            for k1 in self.device_online_details:
                result['DeviceOnlineDetails'].append(k1.to_map() if k1 else None)

        if self.device_online_heatmap is not None:
            result['DeviceOnlineHeatmap'] = self.device_online_heatmap

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.device_online_details = []
        if m.get('DeviceOnlineDetails') is not None:
            for k1 in m.get('DeviceOnlineDetails'):
                temp_model = main_models.GetDeviceOnlineHeatmapResponseBodyDeviceOnlineDetails()
                self.device_online_details.append(temp_model.from_map(k1))

        if m.get('DeviceOnlineHeatmap') is not None:
            self.device_online_heatmap = m.get('DeviceOnlineHeatmap')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetDeviceOnlineHeatmapResponseBodyDeviceOnlineDetails(DaraModel):
    def __init__(
        self,
        app_status: str = None,
        app_version: str = None,
        auto_login_status: str = None,
        dev_tag: str = None,
        dev_type: str = None,
        dlp_status: str = None,
        edr_status: str = None,
        hostname: str = None,
        ia_status: str = None,
        minute_ts: int = None,
        nac_status: str = None,
        pa_status: str = None,
        sase_user_id: str = None,
        used_cpu: float = None,
        used_memory: float = None,
        username: str = None,
    ):
        # The status of the endpoint client. Valid values:
        # - **Online**: The client is online.
        # - **Offline**: The client is offline.
        # The online tick for the device in the heatmap may still be present when a device heartbeat is received.
        self.app_status = app_status
        # The version number of the SASE endpoint client.
        self.app_version = app_version
        # The status of the client auto-login feature. Valid values:
        # - **Enabled**: In effect.
        # - **Disabled**: Not in effect.
        # - **Unprovisioned**: Not provisioned.
        self.auto_login_status = auto_login_status
        # The ID of the user endpoint device associated with the heartbeat for the minute.
        self.dev_tag = dev_tag
        # The operating system type of the user endpoint device.
        self.dev_type = dev_type
        # The status of the data loss prevention (DLP) feature. Valid values:
        # - **Enabled**: In effect.
        # - **Disabled**: Not in effect.
        # - **Unprovisioned**: Not provisioned.
        # - **Unauthorized**: Not authorized.
        self.dlp_status = dlp_status
        # The status of the anti-intrusion feature. Valid values:
        # - **Enabled**: In effect.
        # - **Disabled**: Not in effect. This value is also returned when the online status of endpoint protection cannot be obtained.
        self.edr_status = edr_status
        # The hostname of the user endpoint device.
        self.hostname = hostname
        # The status of the Internet access feature. Valid values:
        # - **Enabled**: In effect.
        # - **Disabled**: Not in effect.
        # - **Unprovisioned**: Not provisioned.
        self.ia_status = ia_status
        # The UNIX millisecond timestamp of the start of the minute. Online records are grouped into the query date based on UTC+8.
        self.minute_ts = minute_ts
        # The status of the network access control (NAC) feature. Valid values:
        # - **Enabled**: In effect.
        # - **Disabled**: Not in effect.
        # - **Unprovisioned**: Not provisioned.
        self.nac_status = nac_status
        # The status of the private network access feature. Valid values:
        # - **Enabled**: In effect.
        # - **Disabled**: Not in effect.
        # - **Unprovisioned**: Not provisioned.
        self.pa_status = pa_status
        # The ID of the SASE user associated with the heartbeat for the minute.
        self.sase_user_id = sase_user_id
        # The CPU utilization, represented as a decimal from 0 to 1, with up to four decimal places. For example, 0.1429 indicates 14.29%. No value is available if no valid proportion is collected.
        self.used_cpu = used_cpu
        # The memory utilization, represented as a decimal from 0 to 1, with up to four decimal places. For example, 0.5313 indicates 53.13%. No value is available if no valid proportion is collected.
        self.used_memory = used_memory
        # The username associated with the heartbeat for the minute.
        self.username = username

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.app_status is not None:
            result['AppStatus'] = self.app_status

        if self.app_version is not None:
            result['AppVersion'] = self.app_version

        if self.auto_login_status is not None:
            result['AutoLoginStatus'] = self.auto_login_status

        if self.dev_tag is not None:
            result['DevTag'] = self.dev_tag

        if self.dev_type is not None:
            result['DevType'] = self.dev_type

        if self.dlp_status is not None:
            result['DlpStatus'] = self.dlp_status

        if self.edr_status is not None:
            result['EdrStatus'] = self.edr_status

        if self.hostname is not None:
            result['Hostname'] = self.hostname

        if self.ia_status is not None:
            result['IaStatus'] = self.ia_status

        if self.minute_ts is not None:
            result['MinuteTs'] = self.minute_ts

        if self.nac_status is not None:
            result['NacStatus'] = self.nac_status

        if self.pa_status is not None:
            result['PaStatus'] = self.pa_status

        if self.sase_user_id is not None:
            result['SaseUserId'] = self.sase_user_id

        if self.used_cpu is not None:
            result['UsedCpu'] = self.used_cpu

        if self.used_memory is not None:
            result['UsedMemory'] = self.used_memory

        if self.username is not None:
            result['Username'] = self.username

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AppStatus') is not None:
            self.app_status = m.get('AppStatus')

        if m.get('AppVersion') is not None:
            self.app_version = m.get('AppVersion')

        if m.get('AutoLoginStatus') is not None:
            self.auto_login_status = m.get('AutoLoginStatus')

        if m.get('DevTag') is not None:
            self.dev_tag = m.get('DevTag')

        if m.get('DevType') is not None:
            self.dev_type = m.get('DevType')

        if m.get('DlpStatus') is not None:
            self.dlp_status = m.get('DlpStatus')

        if m.get('EdrStatus') is not None:
            self.edr_status = m.get('EdrStatus')

        if m.get('Hostname') is not None:
            self.hostname = m.get('Hostname')

        if m.get('IaStatus') is not None:
            self.ia_status = m.get('IaStatus')

        if m.get('MinuteTs') is not None:
            self.minute_ts = m.get('MinuteTs')

        if m.get('NacStatus') is not None:
            self.nac_status = m.get('NacStatus')

        if m.get('PaStatus') is not None:
            self.pa_status = m.get('PaStatus')

        if m.get('SaseUserId') is not None:
            self.sase_user_id = m.get('SaseUserId')

        if m.get('UsedCpu') is not None:
            self.used_cpu = m.get('UsedCpu')

        if m.get('UsedMemory') is not None:
            self.used_memory = m.get('UsedMemory')

        if m.get('Username') is not None:
            self.username = m.get('Username')

        return self

