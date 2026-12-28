# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_csas20230120 import models as main_models
from darabonba.model import DaraModel

class GetUserDeviceResponseBody(DaraModel):
    def __init__(
        self,
        device: main_models.GetUserDeviceResponseBodyDevice = None,
        request_id: str = None,
    ):
        # The endpoint device.
        self.device = device
        # The ID of the request.
        self.request_id = request_id

    def validate(self):
        if self.device:
            self.device.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.device is not None:
            result['Device'] = self.device.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Device') is not None:
            temp_model = main_models.GetUserDeviceResponseBodyDevice()
            self.device = temp_model.from_map(m.get('Device'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetUserDeviceResponseBodyDevice(DaraModel):
    def __init__(
        self,
        app_status: str = None,
        app_version: str = None,
        auto_login_status: str = None,
        battery_health_percentage: int = None,
        battery_remaining_percentage: int = None,
        cpu: str = None,
        city: str = None,
        city_en: str = None,
        city_zh: str = None,
        continent: str = None,
        continent_en: str = None,
        continent_zh: str = None,
        country: str = None,
        country_en: str = None,
        country_zh: str = None,
        create_time: str = None,
        department: str = None,
        device_belong: str = None,
        device_model: str = None,
        device_status: str = None,
        device_tag: str = None,
        device_type: str = None,
        device_version: str = None,
        disk: str = None,
        disk_available: int = None,
        disk_encrypt_status: str = None,
        disk_encrypt_status_reason: str = None,
        disk_used: int = None,
        dlp_status: str = None,
        edr_status: str = None,
        graphics_adapter_info: List[main_models.GetUserDeviceResponseBodyDeviceGraphicsAdapterInfo] = None,
        history_users: List[main_models.GetUserDeviceResponseBodyDeviceHistoryUsers] = None,
        hostname: str = None,
        ia_status: str = None,
        inner_ip: str = None,
        join_ad_domain: bool = None,
        mac: str = None,
        match_device_group_ids: List[str] = None,
        memory: str = None,
        nac_status: str = None,
        net_interface_info: List[main_models.GetUserDeviceResponseBodyDeviceNetInterfaceInfo] = None,
        pa_status: str = None,
        processes: List[main_models.GetUserDeviceResponseBodyDeviceProcesses] = None,
        province: str = None,
        province_en: str = None,
        province_zh: str = None,
        sase_user_id: str = None,
        sharing_status: bool = None,
        sn_base_board: str = None,
        sn_bios: str = None,
        sn_disk_drive: str = None,
        sn_processor: str = None,
        sn_system: str = None,
        src_ip: str = None,
        terminal_info_collect_time: int = None,
        tunnel_disabled_until: int = None,
        tunnel_status: str = None,
        update_time: str = None,
        username: str = None,
        workshop: str = None,
    ):
        # The status of the client. Valid values:
        # - **Online**: Online.
        # - **Offline**: Offline.
        self.app_status = app_status
        # The client version.
        self.app_version = app_version
        # The passwordless logon status of the device. Valid values:
        # - **Enabled**: Enabled.
        # - **Disabled**: Disabled.
        # - **Unprovisioned**: Unprovisioned.
        self.auto_login_status = auto_login_status
        # The battery health percentage.
        self.battery_health_percentage = battery_health_percentage
        # The remaining battery percentage.
        self.battery_remaining_percentage = battery_remaining_percentage
        # The CPU model of the endpoint device.
        self.cpu = cpu
        # The city to which the public IP address belongs.
        self.city = city
        # The city in English.
        self.city_en = city_en
        # The city in Chinese.
        self.city_zh = city_zh
        # The continent to which the public IP address belongs.
        self.continent = continent
        # The continent in English.
        self.continent_en = continent_en
        # The continent in Chinese.
        self.continent_zh = continent_zh
        # The country to which the public IP address belongs.
        self.country = country
        # The country in English.
        self.country_en = country_en
        # The country in Chinese.
        self.country_zh = country_zh
        # The registration time of the endpoint device. Format: YYYY-MM-DD HH:mm:ss.
        self.create_time = create_time
        # The department to which the user belongs.
        self.department = department
        # The ownership of the endpoint device. Valid values:
        # - **Personal**: Personal device.
        # - **Company**: Corporate device.
        self.device_belong = device_belong
        # The model of the endpoint device.
        self.device_model = device_model
        # The status of the endpoint device. Valid values:
        # - **Online**: Online.
        # - **Offline**: Offline.
        # - **LongTermOffline**: Long-term offline.
        # - **Locked**: Locked.
        # - **Lost**: Lost.
        # - **Unbound**: Unbound.
        self.device_status = device_status
        # The ID of the endpoint device.
        self.device_tag = device_tag
        # The operating system type of the endpoint device. Valid values:
        # - **Windows**: Windows.
        # - **macOS**: macOS.
        # - **Linux**: Linux.
        # - **Android**: Android.
        # - **iOS**: iOS.
        # - **Windows_Wuying**: WUYING Workspace.
        self.device_type = device_type
        # The operating system version of the endpoint device.
        self.device_version = device_version
        # The disk model of the endpoint device.
        self.disk = disk
        # The available disk space, in GB.
        self.disk_available = disk_available
        # The disk encryption status of the endpoint device. Valid values: Unsupported (encryption is not supported), Unencrypted (not encrypted), Encrypting (encrypting), Encrypted (encrypted), and EncryptFailed (encryption failed). Unreported, null, and unknown statuses are uniformly returned as Unencrypted.
        self.disk_encrypt_status = disk_encrypt_status
        # The reason why disk encryption failed or is not supported on the user terminal device. This reason is returned only when DiskEncryptStatus is Unsupported or EncryptFailed. An empty string is returned for other statuses. Maximum length: 512 characters.
        self.disk_encrypt_status_reason = disk_encrypt_status_reason
        # The used disk space, in GB.
        self.disk_used = disk_used
        # The office data protection status. Valid values:
        # - **Enabled**: Enabled.
        # - **Disabled**: Disabled.
        # - **Unprovisioned**: Unprovisioned.
        # - **Unauthorized**: Unauthorized.
        self.dlp_status = dlp_status
        # The anti-intrusion status. Valid values:
        # - **Enabled**: Enabled.
        # - **Disabled**: Disabled.
        self.edr_status = edr_status
        # The list of graphics adapters for the user terminal device. Each element represents a graphics adapter. This field may not be returned if graphics adapter information is not reported.
        self.graphics_adapter_info = graphics_adapter_info
        # The collection of historical users of the endpoint device.
        self.history_users = history_users
        # The name of the endpoint device.
        self.hostname = hostname
        # The Internet access status. Valid values:
        # - **Enabled**: Enabled.
        # - **Disabled**: Disabled.
        # - **Unprovisioned**: Unprovisioned.
        self.ia_status = ia_status
        # The internal IP address of the endpoint device.
        self.inner_ip = inner_ip
        # Indicates whether the terminal is joined to an Active Directory (AD) domain.
        self.join_ad_domain = join_ad_domain
        # The MAC address of the endpoint device.
        self.mac = mac
        # The IDs of the matched device groups.
        self.match_device_group_ids = match_device_group_ids
        # The memory capacity of the endpoint device. Unit: GB.
        self.memory = memory
        # The network access control status. Valid values:
        # - **Enabled**: Enabled.
        # - **Disabled**: Disabled.
        # - **Unprovisioned**: Unprovisioned.
        self.nac_status = nac_status
        # The list of network interfaces of the endpoint device.
        self.net_interface_info = net_interface_info
        # The internal network access status. Valid values:
        # - **Enabled**: Enabled.
        # - **Disabled**: Disabled.
        # - **Unprovisioned**: Unprovisioned.
        self.pa_status = pa_status
        # The list of processes running on the terminal.
        self.processes = processes
        # The province to which the public IP address belongs.
        self.province = province
        # The province in English.
        self.province_en = province_en
        # The province in Chinese.
        self.province_zh = province_zh
        # The user ID.
        self.sase_user_id = sase_user_id
        # Indicates whether sharing is enabled for the device. Valid values:
        # - **true**: Enabled.
        # - **false**: Disabled.
        self.sharing_status = sharing_status
        # The serial number of the baseboard.
        self.sn_base_board = sn_base_board
        # The serial number of the BIOS.
        self.sn_bios = sn_bios
        # The serial number of the hard disk.
        self.sn_disk_drive = sn_disk_drive
        # The serial number of the processor.
        self.sn_processor = sn_processor
        # The serial number of the system.
        self.sn_system = sn_system
        # The logon IP address of the endpoint device.
        self.src_ip = src_ip
        # The timestamp when the terminal process information was collected.
        self.terminal_info_collect_time = terminal_info_collect_time
        # The expiration time for temporarily disabling network access control, represented as a UNIX timestamp in seconds. A value of 0 is returned if temporary disablement is not configured, is enabled in advance, or has expired.
        self.tunnel_disabled_until = tunnel_disabled_until
        # The network access control configuration status of the user terminal device. This field only reflects the configuration and cannot be used to determine the actual connection status of the client. Network access control applies only to Windows, macOS, and Linux clients, and does not affect mobile devices. Valid values:
        # - **Enabled**: Enabled. The terminal connects according to the original policy.
        # - **Disabled**: Temporarily disabled. It will be automatically enabled after expiration.
        self.tunnel_status = tunnel_status
        # The last online time of the endpoint device. Format: YYYY-MM-DD HH:mm:ss.
        self.update_time = update_time
        # The username.
        self.username = username
        # The name of the office area.
        self.workshop = workshop

    def validate(self):
        if self.graphics_adapter_info:
            for v1 in self.graphics_adapter_info:
                 if v1:
                    v1.validate()
        if self.history_users:
            for v1 in self.history_users:
                 if v1:
                    v1.validate()
        if self.net_interface_info:
            for v1 in self.net_interface_info:
                 if v1:
                    v1.validate()
        if self.processes:
            for v1 in self.processes:
                 if v1:
                    v1.validate()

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

        if self.battery_health_percentage is not None:
            result['BatteryHealthPercentage'] = self.battery_health_percentage

        if self.battery_remaining_percentage is not None:
            result['BatteryRemainingPercentage'] = self.battery_remaining_percentage

        if self.cpu is not None:
            result['CPU'] = self.cpu

        if self.city is not None:
            result['City'] = self.city

        if self.city_en is not None:
            result['CityEn'] = self.city_en

        if self.city_zh is not None:
            result['CityZh'] = self.city_zh

        if self.continent is not None:
            result['Continent'] = self.continent

        if self.continent_en is not None:
            result['ContinentEn'] = self.continent_en

        if self.continent_zh is not None:
            result['ContinentZh'] = self.continent_zh

        if self.country is not None:
            result['Country'] = self.country

        if self.country_en is not None:
            result['CountryEn'] = self.country_en

        if self.country_zh is not None:
            result['CountryZh'] = self.country_zh

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.department is not None:
            result['Department'] = self.department

        if self.device_belong is not None:
            result['DeviceBelong'] = self.device_belong

        if self.device_model is not None:
            result['DeviceModel'] = self.device_model

        if self.device_status is not None:
            result['DeviceStatus'] = self.device_status

        if self.device_tag is not None:
            result['DeviceTag'] = self.device_tag

        if self.device_type is not None:
            result['DeviceType'] = self.device_type

        if self.device_version is not None:
            result['DeviceVersion'] = self.device_version

        if self.disk is not None:
            result['Disk'] = self.disk

        if self.disk_available is not None:
            result['DiskAvailable'] = self.disk_available

        if self.disk_encrypt_status is not None:
            result['DiskEncryptStatus'] = self.disk_encrypt_status

        if self.disk_encrypt_status_reason is not None:
            result['DiskEncryptStatusReason'] = self.disk_encrypt_status_reason

        if self.disk_used is not None:
            result['DiskUsed'] = self.disk_used

        if self.dlp_status is not None:
            result['DlpStatus'] = self.dlp_status

        if self.edr_status is not None:
            result['EdrStatus'] = self.edr_status

        result['GraphicsAdapterInfo'] = []
        if self.graphics_adapter_info is not None:
            for k1 in self.graphics_adapter_info:
                result['GraphicsAdapterInfo'].append(k1.to_map() if k1 else None)

        result['HistoryUsers'] = []
        if self.history_users is not None:
            for k1 in self.history_users:
                result['HistoryUsers'].append(k1.to_map() if k1 else None)

        if self.hostname is not None:
            result['Hostname'] = self.hostname

        if self.ia_status is not None:
            result['IaStatus'] = self.ia_status

        if self.inner_ip is not None:
            result['InnerIP'] = self.inner_ip

        if self.join_ad_domain is not None:
            result['JoinAdDomain'] = self.join_ad_domain

        if self.mac is not None:
            result['Mac'] = self.mac

        if self.match_device_group_ids is not None:
            result['MatchDeviceGroupIds'] = self.match_device_group_ids

        if self.memory is not None:
            result['Memory'] = self.memory

        if self.nac_status is not None:
            result['NacStatus'] = self.nac_status

        result['NetInterfaceInfo'] = []
        if self.net_interface_info is not None:
            for k1 in self.net_interface_info:
                result['NetInterfaceInfo'].append(k1.to_map() if k1 else None)

        if self.pa_status is not None:
            result['PaStatus'] = self.pa_status

        result['Processes'] = []
        if self.processes is not None:
            for k1 in self.processes:
                result['Processes'].append(k1.to_map() if k1 else None)

        if self.province is not None:
            result['Province'] = self.province

        if self.province_en is not None:
            result['ProvinceEn'] = self.province_en

        if self.province_zh is not None:
            result['ProvinceZh'] = self.province_zh

        if self.sase_user_id is not None:
            result['SaseUserId'] = self.sase_user_id

        if self.sharing_status is not None:
            result['SharingStatus'] = self.sharing_status

        if self.sn_base_board is not None:
            result['SnBaseBoard'] = self.sn_base_board

        if self.sn_bios is not None:
            result['SnBios'] = self.sn_bios

        if self.sn_disk_drive is not None:
            result['SnDiskDrive'] = self.sn_disk_drive

        if self.sn_processor is not None:
            result['SnProcessor'] = self.sn_processor

        if self.sn_system is not None:
            result['SnSystem'] = self.sn_system

        if self.src_ip is not None:
            result['SrcIP'] = self.src_ip

        if self.terminal_info_collect_time is not None:
            result['TerminalInfoCollectTime'] = self.terminal_info_collect_time

        if self.tunnel_disabled_until is not None:
            result['TunnelDisabledUntil'] = self.tunnel_disabled_until

        if self.tunnel_status is not None:
            result['TunnelStatus'] = self.tunnel_status

        if self.update_time is not None:
            result['UpdateTime'] = self.update_time

        if self.username is not None:
            result['Username'] = self.username

        if self.workshop is not None:
            result['Workshop'] = self.workshop

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AppStatus') is not None:
            self.app_status = m.get('AppStatus')

        if m.get('AppVersion') is not None:
            self.app_version = m.get('AppVersion')

        if m.get('AutoLoginStatus') is not None:
            self.auto_login_status = m.get('AutoLoginStatus')

        if m.get('BatteryHealthPercentage') is not None:
            self.battery_health_percentage = m.get('BatteryHealthPercentage')

        if m.get('BatteryRemainingPercentage') is not None:
            self.battery_remaining_percentage = m.get('BatteryRemainingPercentage')

        if m.get('CPU') is not None:
            self.cpu = m.get('CPU')

        if m.get('City') is not None:
            self.city = m.get('City')

        if m.get('CityEn') is not None:
            self.city_en = m.get('CityEn')

        if m.get('CityZh') is not None:
            self.city_zh = m.get('CityZh')

        if m.get('Continent') is not None:
            self.continent = m.get('Continent')

        if m.get('ContinentEn') is not None:
            self.continent_en = m.get('ContinentEn')

        if m.get('ContinentZh') is not None:
            self.continent_zh = m.get('ContinentZh')

        if m.get('Country') is not None:
            self.country = m.get('Country')

        if m.get('CountryEn') is not None:
            self.country_en = m.get('CountryEn')

        if m.get('CountryZh') is not None:
            self.country_zh = m.get('CountryZh')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('Department') is not None:
            self.department = m.get('Department')

        if m.get('DeviceBelong') is not None:
            self.device_belong = m.get('DeviceBelong')

        if m.get('DeviceModel') is not None:
            self.device_model = m.get('DeviceModel')

        if m.get('DeviceStatus') is not None:
            self.device_status = m.get('DeviceStatus')

        if m.get('DeviceTag') is not None:
            self.device_tag = m.get('DeviceTag')

        if m.get('DeviceType') is not None:
            self.device_type = m.get('DeviceType')

        if m.get('DeviceVersion') is not None:
            self.device_version = m.get('DeviceVersion')

        if m.get('Disk') is not None:
            self.disk = m.get('Disk')

        if m.get('DiskAvailable') is not None:
            self.disk_available = m.get('DiskAvailable')

        if m.get('DiskEncryptStatus') is not None:
            self.disk_encrypt_status = m.get('DiskEncryptStatus')

        if m.get('DiskEncryptStatusReason') is not None:
            self.disk_encrypt_status_reason = m.get('DiskEncryptStatusReason')

        if m.get('DiskUsed') is not None:
            self.disk_used = m.get('DiskUsed')

        if m.get('DlpStatus') is not None:
            self.dlp_status = m.get('DlpStatus')

        if m.get('EdrStatus') is not None:
            self.edr_status = m.get('EdrStatus')

        self.graphics_adapter_info = []
        if m.get('GraphicsAdapterInfo') is not None:
            for k1 in m.get('GraphicsAdapterInfo'):
                temp_model = main_models.GetUserDeviceResponseBodyDeviceGraphicsAdapterInfo()
                self.graphics_adapter_info.append(temp_model.from_map(k1))

        self.history_users = []
        if m.get('HistoryUsers') is not None:
            for k1 in m.get('HistoryUsers'):
                temp_model = main_models.GetUserDeviceResponseBodyDeviceHistoryUsers()
                self.history_users.append(temp_model.from_map(k1))

        if m.get('Hostname') is not None:
            self.hostname = m.get('Hostname')

        if m.get('IaStatus') is not None:
            self.ia_status = m.get('IaStatus')

        if m.get('InnerIP') is not None:
            self.inner_ip = m.get('InnerIP')

        if m.get('JoinAdDomain') is not None:
            self.join_ad_domain = m.get('JoinAdDomain')

        if m.get('Mac') is not None:
            self.mac = m.get('Mac')

        if m.get('MatchDeviceGroupIds') is not None:
            self.match_device_group_ids = m.get('MatchDeviceGroupIds')

        if m.get('Memory') is not None:
            self.memory = m.get('Memory')

        if m.get('NacStatus') is not None:
            self.nac_status = m.get('NacStatus')

        self.net_interface_info = []
        if m.get('NetInterfaceInfo') is not None:
            for k1 in m.get('NetInterfaceInfo'):
                temp_model = main_models.GetUserDeviceResponseBodyDeviceNetInterfaceInfo()
                self.net_interface_info.append(temp_model.from_map(k1))

        if m.get('PaStatus') is not None:
            self.pa_status = m.get('PaStatus')

        self.processes = []
        if m.get('Processes') is not None:
            for k1 in m.get('Processes'):
                temp_model = main_models.GetUserDeviceResponseBodyDeviceProcesses()
                self.processes.append(temp_model.from_map(k1))

        if m.get('Province') is not None:
            self.province = m.get('Province')

        if m.get('ProvinceEn') is not None:
            self.province_en = m.get('ProvinceEn')

        if m.get('ProvinceZh') is not None:
            self.province_zh = m.get('ProvinceZh')

        if m.get('SaseUserId') is not None:
            self.sase_user_id = m.get('SaseUserId')

        if m.get('SharingStatus') is not None:
            self.sharing_status = m.get('SharingStatus')

        if m.get('SnBaseBoard') is not None:
            self.sn_base_board = m.get('SnBaseBoard')

        if m.get('SnBios') is not None:
            self.sn_bios = m.get('SnBios')

        if m.get('SnDiskDrive') is not None:
            self.sn_disk_drive = m.get('SnDiskDrive')

        if m.get('SnProcessor') is not None:
            self.sn_processor = m.get('SnProcessor')

        if m.get('SnSystem') is not None:
            self.sn_system = m.get('SnSystem')

        if m.get('SrcIP') is not None:
            self.src_ip = m.get('SrcIP')

        if m.get('TerminalInfoCollectTime') is not None:
            self.terminal_info_collect_time = m.get('TerminalInfoCollectTime')

        if m.get('TunnelDisabledUntil') is not None:
            self.tunnel_disabled_until = m.get('TunnelDisabledUntil')

        if m.get('TunnelStatus') is not None:
            self.tunnel_status = m.get('TunnelStatus')

        if m.get('UpdateTime') is not None:
            self.update_time = m.get('UpdateTime')

        if m.get('Username') is not None:
            self.username = m.get('Username')

        if m.get('Workshop') is not None:
            self.workshop = m.get('Workshop')

        return self

class GetUserDeviceResponseBodyDeviceProcesses(DaraModel):
    def __init__(
        self,
        cpu: float = None,
        description: str = None,
        memory: int = None,
        name: str = None,
    ):
        # The CPU usage percentage of the process.
        self.cpu = cpu
        # The description of the running process.
        self.description = description
        # The memory usage of the process, in MB.
        self.memory = memory
        # The name of the process.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cpu is not None:
            result['Cpu'] = self.cpu

        if self.description is not None:
            result['Description'] = self.description

        if self.memory is not None:
            result['Memory'] = self.memory

        if self.name is not None:
            result['Name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Cpu') is not None:
            self.cpu = m.get('Cpu')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Memory') is not None:
            self.memory = m.get('Memory')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        return self

class GetUserDeviceResponseBodyDeviceNetInterfaceInfo(DaraModel):
    def __init__(
        self,
        ip: str = None,
        interface_name: str = None,
        is_primary: bool = None,
        mac: str = None,
        model: str = None,
        name: str = None,
        status: str = None,
        type: str = None,
    ):
        # The IPv4 address of the network interface.
        self.ip = ip
        # The alias of the network interface in Windows.
        self.interface_name = interface_name
        # Indicates whether the network adapter is the primary network adapter. A value of true indicates that the network adapter is the primary network adapter, and a value of false indicates that it is not. If this field is not returned, you cannot determine whether the network adapter is the primary network adapter.
        self.is_primary = is_primary
        # The MAC address of the network interface.
        self.mac = mac
        # The model of the NIC in macOS or Linux.
        self.model = model
        # The name of the network interface. Windows returns the device description of the NIC, while macOS and Linux return the network interface name.
        self.name = name
        # The connection status of the network adapter. Valid values:
        # - **connected**: Connected.
        # - **disconnected**: Disconnected.
        self.status = status
        # The type of the network interface. Valid values:
        # - **wired**: Wired NIC.
        # - **wifi**: Wireless NIC.
        # - **virtual**: Virtual NIC.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ip is not None:
            result['IP'] = self.ip

        if self.interface_name is not None:
            result['InterfaceName'] = self.interface_name

        if self.is_primary is not None:
            result['IsPrimary'] = self.is_primary

        if self.mac is not None:
            result['Mac'] = self.mac

        if self.model is not None:
            result['Model'] = self.model

        if self.name is not None:
            result['Name'] = self.name

        if self.status is not None:
            result['Status'] = self.status

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('IP') is not None:
            self.ip = m.get('IP')

        if m.get('InterfaceName') is not None:
            self.interface_name = m.get('InterfaceName')

        if m.get('IsPrimary') is not None:
            self.is_primary = m.get('IsPrimary')

        if m.get('Mac') is not None:
            self.mac = m.get('Mac')

        if m.get('Model') is not None:
            self.model = m.get('Model')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class GetUserDeviceResponseBodyDeviceHistoryUsers(DaraModel):
    def __init__(
        self,
        sase_user_id: str = None,
        username: str = None,
    ):
        # The user ID.
        self.sase_user_id = sase_user_id
        # The username.
        self.username = username

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.sase_user_id is not None:
            result['SaseUserId'] = self.sase_user_id

        if self.username is not None:
            result['Username'] = self.username

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('SaseUserId') is not None:
            self.sase_user_id = m.get('SaseUserId')

        if m.get('Username') is not None:
            self.username = m.get('Username')

        return self

class GetUserDeviceResponseBodyDeviceGraphicsAdapterInfo(DaraModel):
    def __init__(
        self,
        driver_version: str = None,
        memory: str = None,
        name: str = None,
        type: str = None,
    ):
        # The version number of the graphics adapter driver.
        self.driver_version = driver_version
        # The video memory capacity or memory sharing method of the graphics adapter. For example, 8 GB indicates a video memory capacity of 8 GB, shared indicates shared memory, and unified indicates unified memory.
        self.memory = memory
        # The model of the graphics adapter.
        self.name = name
        # The type of the graphics adapter. Valid values:
        # - **integrated**: Integrated graphics.
        # - **discrete**: Discrete graphics.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.driver_version is not None:
            result['DriverVersion'] = self.driver_version

        if self.memory is not None:
            result['Memory'] = self.memory

        if self.name is not None:
            result['Name'] = self.name

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DriverVersion') is not None:
            self.driver_version = m.get('DriverVersion')

        if m.get('Memory') is not None:
            self.memory = m.get('Memory')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

