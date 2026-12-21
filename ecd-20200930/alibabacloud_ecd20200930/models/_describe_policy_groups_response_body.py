# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ecd20200930 import models as main_models
from darabonba.model import DaraModel

class DescribePolicyGroupsResponseBody(DaraModel):
    def __init__(
        self,
        count: int = None,
        describe_policy_groups: List[main_models.DescribePolicyGroupsResponseBodyDescribePolicyGroups] = None,
        next_token: str = None,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
    ):
        # The count.
        self.count = count
        # The details of the cloud computer policies.
        self.describe_policy_groups = describe_policy_groups
        # The token for the next query. An empty NextToken indicates that no more results are available.
        self.next_token = next_token
        # The page number of the current page in a paging query.
        self.page_number = page_number
        # The maximum number of entries per page in a paging query.
        # Default value: 20.
        self.page_size = page_size
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.describe_policy_groups:
            for v1 in self.describe_policy_groups:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.count is not None:
            result['Count'] = self.count

        result['DescribePolicyGroups'] = []
        if self.describe_policy_groups is not None:
            for k1 in self.describe_policy_groups:
                result['DescribePolicyGroups'].append(k1.to_map() if k1 else None)

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Count') is not None:
            self.count = m.get('Count')

        self.describe_policy_groups = []
        if m.get('DescribePolicyGroups') is not None:
            for k1 in m.get('DescribePolicyGroups'):
                temp_model = main_models.DescribePolicyGroupsResponseBodyDescribePolicyGroups()
                self.describe_policy_groups.append(temp_model.from_map(k1))

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class DescribePolicyGroupsResponseBodyDescribePolicyGroups(DaraModel):
    def __init__(
        self,
        academic_proxy: str = None,
        admin_access: str = None,
        admin_keyboard_on_full_screen: str = None,
        admin_keyboard_on_windows: str = None,
        app_content_protection: str = None,
        app_screenshot_buckets: List[main_models.DescribePolicyGroupsResponseBodyDescribePolicyGroupsAppScreenshotBuckets] = None,
        app_screenshot_notice_color: str = None,
        app_screenshot_notice_en: str = None,
        app_screenshot_notice_zh: str = None,
        authorize_access_policy_rules: List[main_models.DescribePolicyGroupsResponseBodyDescribePolicyGroupsAuthorizeAccessPolicyRules] = None,
        authorize_security_policy_rules: List[main_models.DescribePolicyGroupsResponseBodyDescribePolicyGroupsAuthorizeSecurityPolicyRules] = None,
        auto_reconnect: str = None,
        auto_save_app_screenshot: str = None,
        camera_redirect: str = None,
        client_control_menu: str = None,
        client_create_snapshot: str = None,
        client_hibernate: str = None,
        client_restart: str = None,
        client_shutdown: str = None,
        client_types: List[main_models.DescribePolicyGroupsResponseBodyDescribePolicyGroupsClientTypes] = None,
        clipboard: str = None,
        color_enhancement: str = None,
        cpd_drive_clipboard: str = None,
        cpu_down_grade_duration: int = None,
        cpu_overload: str = None,
        cpu_processors: List[str] = None,
        cpu_protected_mode: str = None,
        cpu_rate_limit: int = None,
        cpu_sample_duration: int = None,
        cpu_single_rate_limit: int = None,
        description: str = None,
        desktop_count: int = None,
        desktop_group_count: int = None,
        device_connect_hint: str = None,
        device_redirects: List[main_models.DescribePolicyGroupsResponseBodyDescribePolicyGroupsDeviceRedirects] = None,
        device_rules: List[main_models.DescribePolicyGroupsResponseBodyDescribePolicyGroupsDeviceRules] = None,
        disk_overload: str = None,
        display_mode: str = None,
        domain_list: str = None,
        domain_resolve_rule: List[main_models.DescribePolicyGroupsResponseBodyDescribePolicyGroupsDomainResolveRule] = None,
        domain_resolve_rule_type: str = None,
        eds_count: int = None,
        end_user_apply_admin_coordinate: str = None,
        end_user_count: str = None,
        end_user_group_coordinate: str = None,
        external_drive: str = None,
        file_migrate: str = None,
        file_transfer: str = None,
        file_transfer_address: str = None,
        file_transfer_in_size: int = None,
        file_transfer_in_unit: str = None,
        file_transfer_out_size: int = None,
        file_transfer_out_unit: str = None,
        file_transfer_size_limit: str = None,
        file_transfer_speed: str = None,
        file_transfer_speed_location: str = None,
        folder_sync: str = None,
        gpu_acceleration: str = None,
        hover_config_msg: str = None,
        hover_hibernate: str = None,
        hover_restart: str = None,
        hover_shutdown: str = None,
        html_5access: str = None,
        html_5file_transfer: str = None,
        internet_communication_protocol: str = None,
        internet_printer: str = None,
        keyboard_control: str = None,
        local_drive: str = None,
        max_reconnect_time: int = None,
        mcp_service: str = None,
        memory_down_grade_duration: int = None,
        memory_overload: str = None,
        memory_processors: List[str] = None,
        memory_protected_mode: str = None,
        memory_rate_limit: int = None,
        memory_sample_duration: int = None,
        memory_single_rate_limit: int = None,
        mind_center_config: str = None,
        mobile_restart: str = None,
        mobile_safe_menu: str = None,
        mobile_shutdown: str = None,
        mobile_wuying_keeper: str = None,
        mobile_wy_assistant: str = None,
        model_library: str = None,
        multi_screen: str = None,
        name: str = None,
        net_redirect: str = None,
        net_redirect_rule: List[main_models.DescribePolicyGroupsResponseBodyDescribePolicyGroupsNetRedirectRule] = None,
        network_printer: str = None,
        organization_count: str = None,
        policy_group_id: str = None,
        policy_group_type: str = None,
        policy_status: str = None,
        port_proxy: str = None,
        preempt_login: str = None,
        preempt_login_users: List[str] = None,
        printer_alert: str = None,
        printer_alert_content: str = None,
        printer_alert_title: str = None,
        printer_redirection: str = None,
        quality_enhancement: str = None,
        record_content: str = None,
        record_content_expires: int = None,
        record_event_duration: int = None,
        record_event_file_exts: List[str] = None,
        record_event_file_paths: List[str] = None,
        record_event_levels: List[main_models.DescribePolicyGroupsResponseBodyDescribePolicyGroupsRecordEventLevels] = None,
        record_event_registers: List[str] = None,
        recording: str = None,
        recording_audio: str = None,
        recording_duration: int = None,
        recording_end_time: str = None,
        recording_expires: int = None,
        recording_fps: int = None,
        recording_start_time: str = None,
        recording_user_notify: str = None,
        recording_user_notify_message: str = None,
        remote_coordinate: str = None,
        reset_desktop: str = None,
        resolution_dpi: int = None,
        resolution_height: int = None,
        resolution_model: str = None,
        resolution_width: int = None,
        resource_group_count: int = None,
        resource_region_id: str = None,
        safe_menu: str = None,
        scope: str = None,
        scope_value: List[str] = None,
        screen_display_mode: str = None,
        smooth_enhancement: str = None,
        status_monitor: str = None,
        streaming_mode: str = None,
        target_fps: int = None,
        three_screen: str = None,
        usb_redirect: str = None,
        usb_supply_redirect_rule: List[main_models.DescribePolicyGroupsResponseBodyDescribePolicyGroupsUsbSupplyRedirectRule] = None,
        use_time: str = None,
        video_enc_avg_kbps: int = None,
        video_enc_max_qp: int = None,
        video_enc_min_qp: int = None,
        video_enc_peak_kbps: int = None,
        video_enc_policy: str = None,
        video_redirect: str = None,
        visual_quality: str = None,
        watermark: str = None,
        watermark_anti_cam: str = None,
        watermark_color: int = None,
        watermark_custom_text: str = None,
        watermark_degree: float = None,
        watermark_font_size: int = None,
        watermark_font_style: str = None,
        watermark_power: str = None,
        watermark_row_amount: int = None,
        watermark_security: str = None,
        watermark_shadow: str = None,
        watermark_transparency: str = None,
        watermark_transparency_value: int = None,
        watermark_type: str = None,
        wuying_keeper: str = None,
        wy_assistant: str = None,
    ):
        # Specifies whether to enable the academic proxy feature. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.academic_proxy = academic_proxy
        # Specifies whether users have administrator permissions after connecting to a cloud computer.
        # 
        # > This feature is in closed beta and is not publicly available.
        self.admin_access = admin_access
        # Specifies whether to enable administrator keyboard control in full-screen mode. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.admin_keyboard_on_full_screen = admin_keyboard_on_full_screen
        # Specifies whether to enable administrator keyboard control in Windows. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.admin_keyboard_on_windows = admin_keyboard_on_windows
        # Specifies whether to enable the screen capture prevention feature.
        self.app_content_protection = app_content_protection
        # The list of custom Object Storage Service (OSS) buckets for mobile screenshots with screen capture prevention.
        self.app_screenshot_buckets = app_screenshot_buckets
        # The color of the mobile screenshot reminder text in hexadecimal format.
        self.app_screenshot_notice_color = app_screenshot_notice_color
        # The mobile screenshot reminder text in English.
        self.app_screenshot_notice_en = app_screenshot_notice_en
        # The mobile screenshot reminder text in Chinese.
        self.app_screenshot_notice_zh = app_screenshot_notice_zh
        # The list of client IP address whitelists. Only IP addresses in the whitelisted CIDR blocks can access the cloud computer.
        self.authorize_access_policy_rules = authorize_access_policy_rules
        # The list of security group control rules.
        self.authorize_security_policy_rules = authorize_security_policy_rules
        # The client auto-reconnect configuration.
        self.auto_reconnect = auto_reconnect
        # Specifies whether to automatically save mobile screenshots. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.auto_save_app_screenshot = auto_save_app_screenshot
        # Specifies whether to enable local camera redirection.
        self.camera_redirect = camera_redirect
        # Specifies whether to display the client control menu. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.client_control_menu = client_control_menu
        # Specifies whether to enable the feature that allows clients to create custom snapshots. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.client_create_snapshot = client_create_snapshot
        # Specifies whether to display the hibernate option in the client menu. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.client_hibernate = client_hibernate
        # Specifies whether to display the restart option in the client menu. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.client_restart = client_restart
        # Specifies whether to display the shutdown option in the client menu. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.client_shutdown = client_shutdown
        # The list of logon method control rules. This parameter specifies which clients can be used to access the cloud computer.
        self.client_types = client_types
        # The clipboard permissions.
        self.clipboard = clipboard
        # Specifies whether color enhancement is enabled for design and 3D common scenarios.
        self.color_enhancement = color_enhancement
        # Specifies whether to enable the local drive clipboard feature. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.cpd_drive_clipboard = cpd_drive_clipboard
        # The CPU downclocking duration. Valid values: 30 to 120. Unit: seconds.
        self.cpu_down_grade_duration = cpu_down_grade_duration
        # Specifies whether to enable CPU load protection. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.cpu_overload = cpu_overload
        # The whitelist of processes that are not restricted by the CPU usage limit.
        self.cpu_processors = cpu_processors
        # Specifies whether to enable CPU protection mode.
        self.cpu_protected_mode = cpu_protected_mode
        # The overall CPU usage percentage. Valid values: 70 to 90.
        self.cpu_rate_limit = cpu_rate_limit
        # The overall CPU sampling duration. Valid values: 10 to 60. Unit: seconds.
        self.cpu_sample_duration = cpu_sample_duration
        # The single-core CPU usage percentage. Valid values: 70 to 100.
        self.cpu_single_rate_limit = cpu_single_rate_limit
        # The description of the NAS file system.
        self.description = description
        # The number of cloud computers associated with the policy.
        self.desktop_count = desktop_count
        # The number of cloud computer pools associated with the policy.
        self.desktop_group_count = desktop_group_count
        # The peripheral connection prompt settings.
        self.device_connect_hint = device_connect_hint
        # The list of device redirection rules.
        self.device_redirects = device_redirects
        # The list of custom peripheral rules.
        self.device_rules = device_rules
        # The disk overload protection switch. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.disk_overload = disk_overload
        # The display mode.
        self.display_mode = display_mode
        # The access control for domain names. Domain names support wildcards (\*). Separate multiple domain names with commas (,).
        self.domain_list = domain_list
        # The list of domain name resolution policies.
        self.domain_resolve_rule = domain_resolve_rule
        # The domain name resolution policy switch.
        self.domain_resolve_rule_type = domain_resolve_rule_type
        # The total number of cloud computers and cloud computer pools associated with the policy. This parameter is returned only for custom policies.
        self.eds_count = eds_count
        # The switch for users to request administrator assistance.
        self.end_user_apply_admin_coordinate = end_user_apply_admin_coordinate
        # The number of associated end users.
        self.end_user_count = end_user_count
        # The switch for stream collaboration between users.
        self.end_user_group_coordinate = end_user_group_coordinate
        # The switch for using external storage devices. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.external_drive = external_drive
        # The file migration settings.
        self.file_migrate = file_migrate
        # The file transfer settings.
        self.file_transfer = file_transfer
        # The service address for the file transfer feature.
        self.file_transfer_address = file_transfer_address
        # The file size limit for a single transfer to the cloud computer. This parameter must be used together with the transfer-in unit parameter.
        self.file_transfer_in_size = file_transfer_in_size
        # The unit for the file size limit of a single transfer to the cloud computer.
        self.file_transfer_in_unit = file_transfer_in_unit
        # The file size limit for a single transfer from the cloud computer. This parameter must be used together with the transfer-out unit parameter.
        self.file_transfer_out_size = file_transfer_out_size
        # The unit for the file size limit of a single transfer from the cloud computer.
        self.file_transfer_out_unit = file_transfer_out_unit
        # The switch for the file transfer size limit. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.file_transfer_size_limit = file_transfer_size_limit
        # The file transfer speed level.
        self.file_transfer_speed = file_transfer_speed
        # The effective location of the file transfer speed configured on the client.
        self.file_transfer_speed_location = file_transfer_speed_location
        # The file synchronization switch. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.folder_sync = folder_sync
        # Specifies whether to enable the image quality policy for cloud computers with graphics-optimized specifications. Enable this policy when high performance and user experience are required, such as in professional design scenarios.
        self.gpu_acceleration = gpu_acceleration
        # The switch for the floating ball configuration message prompt. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.hover_config_msg = hover_config_msg
        # The switch for the hibernate button on the floating ball. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.hover_hibernate = hover_hibernate
        # The switch for the restart button on the floating ball. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.hover_restart = hover_restart
        # The switch for the shutdown button on the floating ball. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.hover_shutdown = hover_shutdown
        # The web client access policy.
        self.html_5access = html_5access
        # The web client file transfer policy.
        self.html_5file_transfer = html_5file_transfer
        # The network communication protocol.
        self.internet_communication_protocol = internet_communication_protocol
        # Specifies whether to enable the network printer feature. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.internet_printer = internet_printer
        # Specifies whether to enable the floating menu keyboard control. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.keyboard_control = keyboard_control
        # The local drive mapping permissions.
        self.local_drive = local_drive
        # The maximum retry time for reconnecting a cloud desktop that is disconnected due to objective reasons. Valid values: 30 to 7200. Unit: seconds.
        self.max_reconnect_time = max_reconnect_time
        # Specifies whether to enable the MCP service. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.mcp_service = mcp_service
        # The memory downgrade duration for a single process. Valid values: 30 to 120. Unit: seconds.
        self.memory_down_grade_duration = memory_down_grade_duration
        # Specifies whether to enable memory load protection. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.memory_overload = memory_overload
        # The whitelist of processes that are not restricted by the memory usage limit.
        self.memory_processors = memory_processors
        # Specifies whether to enable the memory protection mode.
        self.memory_protected_mode = memory_protected_mode
        # The overall memory usage percentage. Valid values: 70 to 90.
        self.memory_rate_limit = memory_rate_limit
        # The overall memory sampling duration. Valid values: 30 to 60. Unit: seconds.
        self.memory_sample_duration = memory_sample_duration
        # The memory usage percentage for a single process. Valid values: 30 to 60.
        self.memory_single_rate_limit = memory_single_rate_limit
        # The MindCenter policy configuration.
        self.mind_center_config = mind_center_config
        # Specifies whether to provide a restart button in the floating menu of the cloud desktop when you connect to the cloud desktop from a mobile client, including Android and iOS clients.
        # 
        # > This feature is only applicable to mobile clients of V7.4 or later.
        self.mobile_restart = mobile_restart
        # Specifies whether to enable the Windows security control for mobile clients.
        self.mobile_safe_menu = mobile_safe_menu
        # Specifies whether to provide a shutdown button in the floating menu of the cloud desktop when you connect to the cloud desktop from a mobile client, including Android and iOS clients.
        # 
        # > This feature is only applicable to mobile clients of V7.4 or later.
        self.mobile_shutdown = mobile_shutdown
        # Specifies whether to enable Wuying Keeper for mobile clients.
        self.mobile_wuying_keeper = mobile_wuying_keeper
        # Specifies whether to enable Wuying Assistant for mobile clients.
        self.mobile_wy_assistant = mobile_wy_assistant
        # Specifies whether to enable the model library feature. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.model_library = model_library
        # Specifies whether to enable the multi-screen display feature. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.multi_screen = multi_screen
        # The policy name of the cloud desktop.
        self.name = name
        # The network redirection feature.
        # 
        # > This feature is in targeted invitation-only beta testing and is not available to the public.
        self.net_redirect = net_redirect
        # The list of network redirection policies.
        # 
        # > This feature is in targeted invitation-only beta testing and is not available to the public.
        self.net_redirect_rule = net_redirect_rule
        # Specifies whether to enable the network printer feature. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.network_printer = network_printer
        # The number of associated organizations.
        self.organization_count = organization_count
        # The ID of the cloud desktop policy.
        self.policy_group_id = policy_group_id
        # The type of the cloud desktop policy.
        self.policy_group_type = policy_group_type
        # The status of the cloud desktop policy.
        self.policy_status = policy_status
        # Specifies whether to enable the port proxy feature. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.port_proxy = port_proxy
        # The cloud desktop preemption policy.
        # 
        # > To ensure the user experience and data security of end users who are using the cloud desktop, mutual preemption among multiple users is not allowed. Therefore, this configuration defaults to `off` and cannot be modified.
        self.preempt_login = preempt_login
        # The usernames of the users who can preempt the cloud desktop.
        self.preempt_login_users = preempt_login_users
        # The printer pop-up prompt. Valid values:
        # - default: Default value.
        # - off: Disabled.
        # - custom: Custom.
        self.printer_alert = printer_alert
        # The content of the printer pop-up prompt.
        self.printer_alert_content = printer_alert_content
        # The title of the printer pop-up prompt.
        self.printer_alert_title = printer_alert_title
        # The printer redirection policy.
        self.printer_redirection = printer_redirection
        # Specifies whether image quality enhancement is enabled for design and 3D common scenarios.
        self.quality_enhancement = quality_enhancement
        # Specifies whether to enable custom screen recording.
        self.record_content = record_content
        # The expiration time of custom screen recording files. Default value: 30 days.
        self.record_content_expires = record_content_expires
        # The duration of screen recording after an event is detected in screen recording audit. Unit: minutes. Valid values: 10 to 60.
        self.record_event_duration = record_event_duration
        # The screen recording event file extension.
        self.record_event_file_exts = record_event_file_exts
        # The list of absolute paths for file monitoring in screen recording audit.
        self.record_event_file_paths = record_event_file_paths
        # The screen recording event level switch.
        self.record_event_levels = record_event_levels
        # The list of absolute paths for registry monitoring in screen recording audit.
        self.record_event_registers = record_event_registers
        # Specifies whether screen recording is enabled.
        self.recording = recording
        # The option for recording cloud desktop audio.
        self.recording_audio = recording_audio
        # The playback duration of screen recording files. Unit: minutes. Recorded files are automatically split and uploaded to the storage space based on the specified duration. When a file reaches 300 MB, it is overwritten on a rolling basis.
        self.recording_duration = recording_duration
        # The end time of screen recording. Format: HH:MM:SS. This value is valid only when Recording is set to PERIOD.
        self.recording_end_time = recording_end_time
        # The retention period of screen recording files. Valid values: 1 to 180 days.
        self.recording_expires = recording_expires
        # The frame rate of screen recording. Unit: FPS (frames per second).
        self.recording_fps = recording_fps
        # The start time of screen recording. Format: HH:MM:SS. This value is valid only when Recording is set to PERIOD.
        self.recording_start_time = recording_start_time
        # The screen recording notification feature on the client.
        self.recording_user_notify = recording_user_notify
        # The screen recording notification content on the client. By default, you do not need to specify this parameter.
        self.recording_user_notify_message = recording_user_notify_message
        # The keyboard and mouse control permissions for remote assistance.
        self.remote_coordinate = remote_coordinate
        # The cloud desktop reset configuration.
        self.reset_desktop = reset_desktop
        # The DPI value of the screen resolution.
        self.resolution_dpi = resolution_dpi
        # The height of the resolution. Unit: pixels. Valid values for cloud applications: 500 to 50000. Valid values for cloud desktops: 480 to 4096.
        self.resolution_height = resolution_height
        # The resolution type.
        self.resolution_model = resolution_model
        # The width of the resolution. Unit: pixels. Valid values for cloud applications: 500 to 50000. Valid values for cloud desktops: 640 to 4096.
        self.resolution_width = resolution_width
        # The number of resource groups associated with the policy.
        self.resource_group_count = resource_group_count
        # The region to which the cloud desktop policy belongs.
        # 
        # > If the policy is region-independent, this value is `center`.
        self.resource_region_id = resource_region_id
        # The shortcut key switch for Security Center. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.safe_menu = safe_menu
        # The effective scope of the policy.
        self.scope = scope
        # Specify this parameter when `Scope` is set to `IP`. This parameter takes effect only when `Scope` is set to `IP`.
        self.scope_value = scope_value
        # The screen display mode.
        self.screen_display_mode = screen_display_mode
        # Specifies whether to enable smoothness enhancement for daily office scenarios.
        self.smooth_enhancement = smooth_enhancement
        # Specifies whether to provide the status monitoring feature entry in the floating ball of the cloud desktop.
        self.status_monitor = status_monitor
        # The applicable scenario for the streaming mode.
        self.streaming_mode = streaming_mode
        # The target frame rate. Valid values: 10 to 60.
        self.target_fps = target_fps
        # The triple-screen switch. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.three_screen = three_screen
        # The USB redirection setting.
        self.usb_redirect = usb_redirect
        # The USB redirection rule.
        self.usb_supply_redirect_rule = usb_supply_redirect_rule
        # Specifies whether to display the usage duration on the floating ball. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.use_time = use_time
        # The average video encoding bitrate. Valid values: 1000 to 50000.
        self.video_enc_avg_kbps = video_enc_avg_kbps
        # The maximum quantization parameter (QP) for video encoding, which corresponds to the lowest image quality. Valid values: 0 to 51.
        self.video_enc_max_qp = video_enc_max_qp
        # The minimum quantization parameter (QP) for video encoding, which corresponds to the highest image quality. Valid values: 0 to 51.
        self.video_enc_min_qp = video_enc_min_qp
        # The peak video encoding bitrate. Valid values: 1000 to 50000.
        self.video_enc_peak_kbps = video_enc_peak_kbps
        # The video encoding policy.
        self.video_enc_policy = video_enc_policy
        # The multimedia redirection setting.
        self.video_redirect = video_redirect
        # The image display quality policy.
        self.visual_quality = visual_quality
        # The watermark setting.
        self.watermark = watermark
        # The anti-camera capture feature for blind watermarks.
        self.watermark_anti_cam = watermark_anti_cam
        # The font color of the watermark. Valid values: 0 to 16777215.
        self.watermark_color = watermark_color
        # If the WatermarkType parameter is set to custom, you must specify the custom text by using the WatermarkCustomText parameter.
        self.watermark_custom_text = watermark_custom_text
        # The tilt angle of the watermark. Valid values: -10 to -30.
        self.watermark_degree = watermark_degree
        # The font size of the watermark. Valid values: 10 to 20.
        self.watermark_font_size = watermark_font_size
        # The font style of the watermark.
        self.watermark_font_style = watermark_font_style
        # The blind watermark enhancement feature.
        self.watermark_power = watermark_power
        # The number of watermark rows.
        # 
        # > This parameter is not yet available.
        self.watermark_row_amount = watermark_row_amount
        # The security priority rule for blind watermarks.
        self.watermark_security = watermark_security
        # Specifies whether to enable the shadow effect for the watermark. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.watermark_shadow = watermark_shadow
        # The display depth of the watermark.
        self.watermark_transparency = watermark_transparency
        # The transparency of the watermark. A larger value indicates lower transparency. Valid values: 10 to 100.
        self.watermark_transparency_value = watermark_transparency_value
        # The watermark type.
        self.watermark_type = watermark_type
        # Specifies whether to enable Wuying Keeper.
        self.wuying_keeper = wuying_keeper
        # Specifies whether to display the Wuying AI Assistant entry point in the floating ball of the cloud computer.
        self.wy_assistant = wy_assistant

    def validate(self):
        if self.app_screenshot_buckets:
            for v1 in self.app_screenshot_buckets:
                 if v1:
                    v1.validate()
        if self.authorize_access_policy_rules:
            for v1 in self.authorize_access_policy_rules:
                 if v1:
                    v1.validate()
        if self.authorize_security_policy_rules:
            for v1 in self.authorize_security_policy_rules:
                 if v1:
                    v1.validate()
        if self.client_types:
            for v1 in self.client_types:
                 if v1:
                    v1.validate()
        if self.device_redirects:
            for v1 in self.device_redirects:
                 if v1:
                    v1.validate()
        if self.device_rules:
            for v1 in self.device_rules:
                 if v1:
                    v1.validate()
        if self.domain_resolve_rule:
            for v1 in self.domain_resolve_rule:
                 if v1:
                    v1.validate()
        if self.net_redirect_rule:
            for v1 in self.net_redirect_rule:
                 if v1:
                    v1.validate()
        if self.record_event_levels:
            for v1 in self.record_event_levels:
                 if v1:
                    v1.validate()
        if self.usb_supply_redirect_rule:
            for v1 in self.usb_supply_redirect_rule:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.academic_proxy is not None:
            result['AcademicProxy'] = self.academic_proxy

        if self.admin_access is not None:
            result['AdminAccess'] = self.admin_access

        if self.admin_keyboard_on_full_screen is not None:
            result['AdminKeyboardOnFullScreen'] = self.admin_keyboard_on_full_screen

        if self.admin_keyboard_on_windows is not None:
            result['AdminKeyboardOnWindows'] = self.admin_keyboard_on_windows

        if self.app_content_protection is not None:
            result['AppContentProtection'] = self.app_content_protection

        result['AppScreenshotBuckets'] = []
        if self.app_screenshot_buckets is not None:
            for k1 in self.app_screenshot_buckets:
                result['AppScreenshotBuckets'].append(k1.to_map() if k1 else None)

        if self.app_screenshot_notice_color is not None:
            result['AppScreenshotNoticeColor'] = self.app_screenshot_notice_color

        if self.app_screenshot_notice_en is not None:
            result['AppScreenshotNoticeEn'] = self.app_screenshot_notice_en

        if self.app_screenshot_notice_zh is not None:
            result['AppScreenshotNoticeZh'] = self.app_screenshot_notice_zh

        result['AuthorizeAccessPolicyRules'] = []
        if self.authorize_access_policy_rules is not None:
            for k1 in self.authorize_access_policy_rules:
                result['AuthorizeAccessPolicyRules'].append(k1.to_map() if k1 else None)

        result['AuthorizeSecurityPolicyRules'] = []
        if self.authorize_security_policy_rules is not None:
            for k1 in self.authorize_security_policy_rules:
                result['AuthorizeSecurityPolicyRules'].append(k1.to_map() if k1 else None)

        if self.auto_reconnect is not None:
            result['AutoReconnect'] = self.auto_reconnect

        if self.auto_save_app_screenshot is not None:
            result['AutoSaveAppScreenshot'] = self.auto_save_app_screenshot

        if self.camera_redirect is not None:
            result['CameraRedirect'] = self.camera_redirect

        if self.client_control_menu is not None:
            result['ClientControlMenu'] = self.client_control_menu

        if self.client_create_snapshot is not None:
            result['ClientCreateSnapshot'] = self.client_create_snapshot

        if self.client_hibernate is not None:
            result['ClientHibernate'] = self.client_hibernate

        if self.client_restart is not None:
            result['ClientRestart'] = self.client_restart

        if self.client_shutdown is not None:
            result['ClientShutdown'] = self.client_shutdown

        result['ClientTypes'] = []
        if self.client_types is not None:
            for k1 in self.client_types:
                result['ClientTypes'].append(k1.to_map() if k1 else None)

        if self.clipboard is not None:
            result['Clipboard'] = self.clipboard

        if self.color_enhancement is not None:
            result['ColorEnhancement'] = self.color_enhancement

        if self.cpd_drive_clipboard is not None:
            result['CpdDriveClipboard'] = self.cpd_drive_clipboard

        if self.cpu_down_grade_duration is not None:
            result['CpuDownGradeDuration'] = self.cpu_down_grade_duration

        if self.cpu_overload is not None:
            result['CpuOverload'] = self.cpu_overload

        if self.cpu_processors is not None:
            result['CpuProcessors'] = self.cpu_processors

        if self.cpu_protected_mode is not None:
            result['CpuProtectedMode'] = self.cpu_protected_mode

        if self.cpu_rate_limit is not None:
            result['CpuRateLimit'] = self.cpu_rate_limit

        if self.cpu_sample_duration is not None:
            result['CpuSampleDuration'] = self.cpu_sample_duration

        if self.cpu_single_rate_limit is not None:
            result['CpuSingleRateLimit'] = self.cpu_single_rate_limit

        if self.description is not None:
            result['Description'] = self.description

        if self.desktop_count is not None:
            result['DesktopCount'] = self.desktop_count

        if self.desktop_group_count is not None:
            result['DesktopGroupCount'] = self.desktop_group_count

        if self.device_connect_hint is not None:
            result['DeviceConnectHint'] = self.device_connect_hint

        result['DeviceRedirects'] = []
        if self.device_redirects is not None:
            for k1 in self.device_redirects:
                result['DeviceRedirects'].append(k1.to_map() if k1 else None)

        result['DeviceRules'] = []
        if self.device_rules is not None:
            for k1 in self.device_rules:
                result['DeviceRules'].append(k1.to_map() if k1 else None)

        if self.disk_overload is not None:
            result['DiskOverload'] = self.disk_overload

        if self.display_mode is not None:
            result['DisplayMode'] = self.display_mode

        if self.domain_list is not None:
            result['DomainList'] = self.domain_list

        result['DomainResolveRule'] = []
        if self.domain_resolve_rule is not None:
            for k1 in self.domain_resolve_rule:
                result['DomainResolveRule'].append(k1.to_map() if k1 else None)

        if self.domain_resolve_rule_type is not None:
            result['DomainResolveRuleType'] = self.domain_resolve_rule_type

        if self.eds_count is not None:
            result['EdsCount'] = self.eds_count

        if self.end_user_apply_admin_coordinate is not None:
            result['EndUserApplyAdminCoordinate'] = self.end_user_apply_admin_coordinate

        if self.end_user_count is not None:
            result['EndUserCount'] = self.end_user_count

        if self.end_user_group_coordinate is not None:
            result['EndUserGroupCoordinate'] = self.end_user_group_coordinate

        if self.external_drive is not None:
            result['ExternalDrive'] = self.external_drive

        if self.file_migrate is not None:
            result['FileMigrate'] = self.file_migrate

        if self.file_transfer is not None:
            result['FileTransfer'] = self.file_transfer

        if self.file_transfer_address is not None:
            result['FileTransferAddress'] = self.file_transfer_address

        if self.file_transfer_in_size is not None:
            result['FileTransferInSize'] = self.file_transfer_in_size

        if self.file_transfer_in_unit is not None:
            result['FileTransferInUnit'] = self.file_transfer_in_unit

        if self.file_transfer_out_size is not None:
            result['FileTransferOutSize'] = self.file_transfer_out_size

        if self.file_transfer_out_unit is not None:
            result['FileTransferOutUnit'] = self.file_transfer_out_unit

        if self.file_transfer_size_limit is not None:
            result['FileTransferSizeLimit'] = self.file_transfer_size_limit

        if self.file_transfer_speed is not None:
            result['FileTransferSpeed'] = self.file_transfer_speed

        if self.file_transfer_speed_location is not None:
            result['FileTransferSpeedLocation'] = self.file_transfer_speed_location

        if self.folder_sync is not None:
            result['FolderSync'] = self.folder_sync

        if self.gpu_acceleration is not None:
            result['GpuAcceleration'] = self.gpu_acceleration

        if self.hover_config_msg is not None:
            result['HoverConfigMsg'] = self.hover_config_msg

        if self.hover_hibernate is not None:
            result['HoverHibernate'] = self.hover_hibernate

        if self.hover_restart is not None:
            result['HoverRestart'] = self.hover_restart

        if self.hover_shutdown is not None:
            result['HoverShutdown'] = self.hover_shutdown

        if self.html_5access is not None:
            result['Html5Access'] = self.html_5access

        if self.html_5file_transfer is not None:
            result['Html5FileTransfer'] = self.html_5file_transfer

        if self.internet_communication_protocol is not None:
            result['InternetCommunicationProtocol'] = self.internet_communication_protocol

        if self.internet_printer is not None:
            result['InternetPrinter'] = self.internet_printer

        if self.keyboard_control is not None:
            result['KeyboardControl'] = self.keyboard_control

        if self.local_drive is not None:
            result['LocalDrive'] = self.local_drive

        if self.max_reconnect_time is not None:
            result['MaxReconnectTime'] = self.max_reconnect_time

        if self.mcp_service is not None:
            result['McpService'] = self.mcp_service

        if self.memory_down_grade_duration is not None:
            result['MemoryDownGradeDuration'] = self.memory_down_grade_duration

        if self.memory_overload is not None:
            result['MemoryOverload'] = self.memory_overload

        if self.memory_processors is not None:
            result['MemoryProcessors'] = self.memory_processors

        if self.memory_protected_mode is not None:
            result['MemoryProtectedMode'] = self.memory_protected_mode

        if self.memory_rate_limit is not None:
            result['MemoryRateLimit'] = self.memory_rate_limit

        if self.memory_sample_duration is not None:
            result['MemorySampleDuration'] = self.memory_sample_duration

        if self.memory_single_rate_limit is not None:
            result['MemorySingleRateLimit'] = self.memory_single_rate_limit

        if self.mind_center_config is not None:
            result['MindCenterConfig'] = self.mind_center_config

        if self.mobile_restart is not None:
            result['MobileRestart'] = self.mobile_restart

        if self.mobile_safe_menu is not None:
            result['MobileSafeMenu'] = self.mobile_safe_menu

        if self.mobile_shutdown is not None:
            result['MobileShutdown'] = self.mobile_shutdown

        if self.mobile_wuying_keeper is not None:
            result['MobileWuyingKeeper'] = self.mobile_wuying_keeper

        if self.mobile_wy_assistant is not None:
            result['MobileWyAssistant'] = self.mobile_wy_assistant

        if self.model_library is not None:
            result['ModelLibrary'] = self.model_library

        if self.multi_screen is not None:
            result['MultiScreen'] = self.multi_screen

        if self.name is not None:
            result['Name'] = self.name

        if self.net_redirect is not None:
            result['NetRedirect'] = self.net_redirect

        result['NetRedirectRule'] = []
        if self.net_redirect_rule is not None:
            for k1 in self.net_redirect_rule:
                result['NetRedirectRule'].append(k1.to_map() if k1 else None)

        if self.network_printer is not None:
            result['NetworkPrinter'] = self.network_printer

        if self.organization_count is not None:
            result['OrganizationCount'] = self.organization_count

        if self.policy_group_id is not None:
            result['PolicyGroupId'] = self.policy_group_id

        if self.policy_group_type is not None:
            result['PolicyGroupType'] = self.policy_group_type

        if self.policy_status is not None:
            result['PolicyStatus'] = self.policy_status

        if self.port_proxy is not None:
            result['PortProxy'] = self.port_proxy

        if self.preempt_login is not None:
            result['PreemptLogin'] = self.preempt_login

        if self.preempt_login_users is not None:
            result['PreemptLoginUsers'] = self.preempt_login_users

        if self.printer_alert is not None:
            result['PrinterAlert'] = self.printer_alert

        if self.printer_alert_content is not None:
            result['PrinterAlertContent'] = self.printer_alert_content

        if self.printer_alert_title is not None:
            result['PrinterAlertTitle'] = self.printer_alert_title

        if self.printer_redirection is not None:
            result['PrinterRedirection'] = self.printer_redirection

        if self.quality_enhancement is not None:
            result['QualityEnhancement'] = self.quality_enhancement

        if self.record_content is not None:
            result['RecordContent'] = self.record_content

        if self.record_content_expires is not None:
            result['RecordContentExpires'] = self.record_content_expires

        if self.record_event_duration is not None:
            result['RecordEventDuration'] = self.record_event_duration

        if self.record_event_file_exts is not None:
            result['RecordEventFileExts'] = self.record_event_file_exts

        if self.record_event_file_paths is not None:
            result['RecordEventFilePaths'] = self.record_event_file_paths

        result['RecordEventLevels'] = []
        if self.record_event_levels is not None:
            for k1 in self.record_event_levels:
                result['RecordEventLevels'].append(k1.to_map() if k1 else None)

        if self.record_event_registers is not None:
            result['RecordEventRegisters'] = self.record_event_registers

        if self.recording is not None:
            result['Recording'] = self.recording

        if self.recording_audio is not None:
            result['RecordingAudio'] = self.recording_audio

        if self.recording_duration is not None:
            result['RecordingDuration'] = self.recording_duration

        if self.recording_end_time is not None:
            result['RecordingEndTime'] = self.recording_end_time

        if self.recording_expires is not None:
            result['RecordingExpires'] = self.recording_expires

        if self.recording_fps is not None:
            result['RecordingFps'] = self.recording_fps

        if self.recording_start_time is not None:
            result['RecordingStartTime'] = self.recording_start_time

        if self.recording_user_notify is not None:
            result['RecordingUserNotify'] = self.recording_user_notify

        if self.recording_user_notify_message is not None:
            result['RecordingUserNotifyMessage'] = self.recording_user_notify_message

        if self.remote_coordinate is not None:
            result['RemoteCoordinate'] = self.remote_coordinate

        if self.reset_desktop is not None:
            result['ResetDesktop'] = self.reset_desktop

        if self.resolution_dpi is not None:
            result['ResolutionDpi'] = self.resolution_dpi

        if self.resolution_height is not None:
            result['ResolutionHeight'] = self.resolution_height

        if self.resolution_model is not None:
            result['ResolutionModel'] = self.resolution_model

        if self.resolution_width is not None:
            result['ResolutionWidth'] = self.resolution_width

        if self.resource_group_count is not None:
            result['ResourceGroupCount'] = self.resource_group_count

        if self.resource_region_id is not None:
            result['ResourceRegionId'] = self.resource_region_id

        if self.safe_menu is not None:
            result['SafeMenu'] = self.safe_menu

        if self.scope is not None:
            result['Scope'] = self.scope

        if self.scope_value is not None:
            result['ScopeValue'] = self.scope_value

        if self.screen_display_mode is not None:
            result['ScreenDisplayMode'] = self.screen_display_mode

        if self.smooth_enhancement is not None:
            result['SmoothEnhancement'] = self.smooth_enhancement

        if self.status_monitor is not None:
            result['StatusMonitor'] = self.status_monitor

        if self.streaming_mode is not None:
            result['StreamingMode'] = self.streaming_mode

        if self.target_fps is not None:
            result['TargetFps'] = self.target_fps

        if self.three_screen is not None:
            result['ThreeScreen'] = self.three_screen

        if self.usb_redirect is not None:
            result['UsbRedirect'] = self.usb_redirect

        result['UsbSupplyRedirectRule'] = []
        if self.usb_supply_redirect_rule is not None:
            for k1 in self.usb_supply_redirect_rule:
                result['UsbSupplyRedirectRule'].append(k1.to_map() if k1 else None)

        if self.use_time is not None:
            result['UseTime'] = self.use_time

        if self.video_enc_avg_kbps is not None:
            result['VideoEncAvgKbps'] = self.video_enc_avg_kbps

        if self.video_enc_max_qp is not None:
            result['VideoEncMaxQP'] = self.video_enc_max_qp

        if self.video_enc_min_qp is not None:
            result['VideoEncMinQP'] = self.video_enc_min_qp

        if self.video_enc_peak_kbps is not None:
            result['VideoEncPeakKbps'] = self.video_enc_peak_kbps

        if self.video_enc_policy is not None:
            result['VideoEncPolicy'] = self.video_enc_policy

        if self.video_redirect is not None:
            result['VideoRedirect'] = self.video_redirect

        if self.visual_quality is not None:
            result['VisualQuality'] = self.visual_quality

        if self.watermark is not None:
            result['Watermark'] = self.watermark

        if self.watermark_anti_cam is not None:
            result['WatermarkAntiCam'] = self.watermark_anti_cam

        if self.watermark_color is not None:
            result['WatermarkColor'] = self.watermark_color

        if self.watermark_custom_text is not None:
            result['WatermarkCustomText'] = self.watermark_custom_text

        if self.watermark_degree is not None:
            result['WatermarkDegree'] = self.watermark_degree

        if self.watermark_font_size is not None:
            result['WatermarkFontSize'] = self.watermark_font_size

        if self.watermark_font_style is not None:
            result['WatermarkFontStyle'] = self.watermark_font_style

        if self.watermark_power is not None:
            result['WatermarkPower'] = self.watermark_power

        if self.watermark_row_amount is not None:
            result['WatermarkRowAmount'] = self.watermark_row_amount

        if self.watermark_security is not None:
            result['WatermarkSecurity'] = self.watermark_security

        if self.watermark_shadow is not None:
            result['WatermarkShadow'] = self.watermark_shadow

        if self.watermark_transparency is not None:
            result['WatermarkTransparency'] = self.watermark_transparency

        if self.watermark_transparency_value is not None:
            result['WatermarkTransparencyValue'] = self.watermark_transparency_value

        if self.watermark_type is not None:
            result['WatermarkType'] = self.watermark_type

        if self.wuying_keeper is not None:
            result['WuyingKeeper'] = self.wuying_keeper

        if self.wy_assistant is not None:
            result['WyAssistant'] = self.wy_assistant

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AcademicProxy') is not None:
            self.academic_proxy = m.get('AcademicProxy')

        if m.get('AdminAccess') is not None:
            self.admin_access = m.get('AdminAccess')

        if m.get('AdminKeyboardOnFullScreen') is not None:
            self.admin_keyboard_on_full_screen = m.get('AdminKeyboardOnFullScreen')

        if m.get('AdminKeyboardOnWindows') is not None:
            self.admin_keyboard_on_windows = m.get('AdminKeyboardOnWindows')

        if m.get('AppContentProtection') is not None:
            self.app_content_protection = m.get('AppContentProtection')

        self.app_screenshot_buckets = []
        if m.get('AppScreenshotBuckets') is not None:
            for k1 in m.get('AppScreenshotBuckets'):
                temp_model = main_models.DescribePolicyGroupsResponseBodyDescribePolicyGroupsAppScreenshotBuckets()
                self.app_screenshot_buckets.append(temp_model.from_map(k1))

        if m.get('AppScreenshotNoticeColor') is not None:
            self.app_screenshot_notice_color = m.get('AppScreenshotNoticeColor')

        if m.get('AppScreenshotNoticeEn') is not None:
            self.app_screenshot_notice_en = m.get('AppScreenshotNoticeEn')

        if m.get('AppScreenshotNoticeZh') is not None:
            self.app_screenshot_notice_zh = m.get('AppScreenshotNoticeZh')

        self.authorize_access_policy_rules = []
        if m.get('AuthorizeAccessPolicyRules') is not None:
            for k1 in m.get('AuthorizeAccessPolicyRules'):
                temp_model = main_models.DescribePolicyGroupsResponseBodyDescribePolicyGroupsAuthorizeAccessPolicyRules()
                self.authorize_access_policy_rules.append(temp_model.from_map(k1))

        self.authorize_security_policy_rules = []
        if m.get('AuthorizeSecurityPolicyRules') is not None:
            for k1 in m.get('AuthorizeSecurityPolicyRules'):
                temp_model = main_models.DescribePolicyGroupsResponseBodyDescribePolicyGroupsAuthorizeSecurityPolicyRules()
                self.authorize_security_policy_rules.append(temp_model.from_map(k1))

        if m.get('AutoReconnect') is not None:
            self.auto_reconnect = m.get('AutoReconnect')

        if m.get('AutoSaveAppScreenshot') is not None:
            self.auto_save_app_screenshot = m.get('AutoSaveAppScreenshot')

        if m.get('CameraRedirect') is not None:
            self.camera_redirect = m.get('CameraRedirect')

        if m.get('ClientControlMenu') is not None:
            self.client_control_menu = m.get('ClientControlMenu')

        if m.get('ClientCreateSnapshot') is not None:
            self.client_create_snapshot = m.get('ClientCreateSnapshot')

        if m.get('ClientHibernate') is not None:
            self.client_hibernate = m.get('ClientHibernate')

        if m.get('ClientRestart') is not None:
            self.client_restart = m.get('ClientRestart')

        if m.get('ClientShutdown') is not None:
            self.client_shutdown = m.get('ClientShutdown')

        self.client_types = []
        if m.get('ClientTypes') is not None:
            for k1 in m.get('ClientTypes'):
                temp_model = main_models.DescribePolicyGroupsResponseBodyDescribePolicyGroupsClientTypes()
                self.client_types.append(temp_model.from_map(k1))

        if m.get('Clipboard') is not None:
            self.clipboard = m.get('Clipboard')

        if m.get('ColorEnhancement') is not None:
            self.color_enhancement = m.get('ColorEnhancement')

        if m.get('CpdDriveClipboard') is not None:
            self.cpd_drive_clipboard = m.get('CpdDriveClipboard')

        if m.get('CpuDownGradeDuration') is not None:
            self.cpu_down_grade_duration = m.get('CpuDownGradeDuration')

        if m.get('CpuOverload') is not None:
            self.cpu_overload = m.get('CpuOverload')

        if m.get('CpuProcessors') is not None:
            self.cpu_processors = m.get('CpuProcessors')

        if m.get('CpuProtectedMode') is not None:
            self.cpu_protected_mode = m.get('CpuProtectedMode')

        if m.get('CpuRateLimit') is not None:
            self.cpu_rate_limit = m.get('CpuRateLimit')

        if m.get('CpuSampleDuration') is not None:
            self.cpu_sample_duration = m.get('CpuSampleDuration')

        if m.get('CpuSingleRateLimit') is not None:
            self.cpu_single_rate_limit = m.get('CpuSingleRateLimit')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('DesktopCount') is not None:
            self.desktop_count = m.get('DesktopCount')

        if m.get('DesktopGroupCount') is not None:
            self.desktop_group_count = m.get('DesktopGroupCount')

        if m.get('DeviceConnectHint') is not None:
            self.device_connect_hint = m.get('DeviceConnectHint')

        self.device_redirects = []
        if m.get('DeviceRedirects') is not None:
            for k1 in m.get('DeviceRedirects'):
                temp_model = main_models.DescribePolicyGroupsResponseBodyDescribePolicyGroupsDeviceRedirects()
                self.device_redirects.append(temp_model.from_map(k1))

        self.device_rules = []
        if m.get('DeviceRules') is not None:
            for k1 in m.get('DeviceRules'):
                temp_model = main_models.DescribePolicyGroupsResponseBodyDescribePolicyGroupsDeviceRules()
                self.device_rules.append(temp_model.from_map(k1))

        if m.get('DiskOverload') is not None:
            self.disk_overload = m.get('DiskOverload')

        if m.get('DisplayMode') is not None:
            self.display_mode = m.get('DisplayMode')

        if m.get('DomainList') is not None:
            self.domain_list = m.get('DomainList')

        self.domain_resolve_rule = []
        if m.get('DomainResolveRule') is not None:
            for k1 in m.get('DomainResolveRule'):
                temp_model = main_models.DescribePolicyGroupsResponseBodyDescribePolicyGroupsDomainResolveRule()
                self.domain_resolve_rule.append(temp_model.from_map(k1))

        if m.get('DomainResolveRuleType') is not None:
            self.domain_resolve_rule_type = m.get('DomainResolveRuleType')

        if m.get('EdsCount') is not None:
            self.eds_count = m.get('EdsCount')

        if m.get('EndUserApplyAdminCoordinate') is not None:
            self.end_user_apply_admin_coordinate = m.get('EndUserApplyAdminCoordinate')

        if m.get('EndUserCount') is not None:
            self.end_user_count = m.get('EndUserCount')

        if m.get('EndUserGroupCoordinate') is not None:
            self.end_user_group_coordinate = m.get('EndUserGroupCoordinate')

        if m.get('ExternalDrive') is not None:
            self.external_drive = m.get('ExternalDrive')

        if m.get('FileMigrate') is not None:
            self.file_migrate = m.get('FileMigrate')

        if m.get('FileTransfer') is not None:
            self.file_transfer = m.get('FileTransfer')

        if m.get('FileTransferAddress') is not None:
            self.file_transfer_address = m.get('FileTransferAddress')

        if m.get('FileTransferInSize') is not None:
            self.file_transfer_in_size = m.get('FileTransferInSize')

        if m.get('FileTransferInUnit') is not None:
            self.file_transfer_in_unit = m.get('FileTransferInUnit')

        if m.get('FileTransferOutSize') is not None:
            self.file_transfer_out_size = m.get('FileTransferOutSize')

        if m.get('FileTransferOutUnit') is not None:
            self.file_transfer_out_unit = m.get('FileTransferOutUnit')

        if m.get('FileTransferSizeLimit') is not None:
            self.file_transfer_size_limit = m.get('FileTransferSizeLimit')

        if m.get('FileTransferSpeed') is not None:
            self.file_transfer_speed = m.get('FileTransferSpeed')

        if m.get('FileTransferSpeedLocation') is not None:
            self.file_transfer_speed_location = m.get('FileTransferSpeedLocation')

        if m.get('FolderSync') is not None:
            self.folder_sync = m.get('FolderSync')

        if m.get('GpuAcceleration') is not None:
            self.gpu_acceleration = m.get('GpuAcceleration')

        if m.get('HoverConfigMsg') is not None:
            self.hover_config_msg = m.get('HoverConfigMsg')

        if m.get('HoverHibernate') is not None:
            self.hover_hibernate = m.get('HoverHibernate')

        if m.get('HoverRestart') is not None:
            self.hover_restart = m.get('HoverRestart')

        if m.get('HoverShutdown') is not None:
            self.hover_shutdown = m.get('HoverShutdown')

        if m.get('Html5Access') is not None:
            self.html_5access = m.get('Html5Access')

        if m.get('Html5FileTransfer') is not None:
            self.html_5file_transfer = m.get('Html5FileTransfer')

        if m.get('InternetCommunicationProtocol') is not None:
            self.internet_communication_protocol = m.get('InternetCommunicationProtocol')

        if m.get('InternetPrinter') is not None:
            self.internet_printer = m.get('InternetPrinter')

        if m.get('KeyboardControl') is not None:
            self.keyboard_control = m.get('KeyboardControl')

        if m.get('LocalDrive') is not None:
            self.local_drive = m.get('LocalDrive')

        if m.get('MaxReconnectTime') is not None:
            self.max_reconnect_time = m.get('MaxReconnectTime')

        if m.get('McpService') is not None:
            self.mcp_service = m.get('McpService')

        if m.get('MemoryDownGradeDuration') is not None:
            self.memory_down_grade_duration = m.get('MemoryDownGradeDuration')

        if m.get('MemoryOverload') is not None:
            self.memory_overload = m.get('MemoryOverload')

        if m.get('MemoryProcessors') is not None:
            self.memory_processors = m.get('MemoryProcessors')

        if m.get('MemoryProtectedMode') is not None:
            self.memory_protected_mode = m.get('MemoryProtectedMode')

        if m.get('MemoryRateLimit') is not None:
            self.memory_rate_limit = m.get('MemoryRateLimit')

        if m.get('MemorySampleDuration') is not None:
            self.memory_sample_duration = m.get('MemorySampleDuration')

        if m.get('MemorySingleRateLimit') is not None:
            self.memory_single_rate_limit = m.get('MemorySingleRateLimit')

        if m.get('MindCenterConfig') is not None:
            self.mind_center_config = m.get('MindCenterConfig')

        if m.get('MobileRestart') is not None:
            self.mobile_restart = m.get('MobileRestart')

        if m.get('MobileSafeMenu') is not None:
            self.mobile_safe_menu = m.get('MobileSafeMenu')

        if m.get('MobileShutdown') is not None:
            self.mobile_shutdown = m.get('MobileShutdown')

        if m.get('MobileWuyingKeeper') is not None:
            self.mobile_wuying_keeper = m.get('MobileWuyingKeeper')

        if m.get('MobileWyAssistant') is not None:
            self.mobile_wy_assistant = m.get('MobileWyAssistant')

        if m.get('ModelLibrary') is not None:
            self.model_library = m.get('ModelLibrary')

        if m.get('MultiScreen') is not None:
            self.multi_screen = m.get('MultiScreen')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('NetRedirect') is not None:
            self.net_redirect = m.get('NetRedirect')

        self.net_redirect_rule = []
        if m.get('NetRedirectRule') is not None:
            for k1 in m.get('NetRedirectRule'):
                temp_model = main_models.DescribePolicyGroupsResponseBodyDescribePolicyGroupsNetRedirectRule()
                self.net_redirect_rule.append(temp_model.from_map(k1))

        if m.get('NetworkPrinter') is not None:
            self.network_printer = m.get('NetworkPrinter')

        if m.get('OrganizationCount') is not None:
            self.organization_count = m.get('OrganizationCount')

        if m.get('PolicyGroupId') is not None:
            self.policy_group_id = m.get('PolicyGroupId')

        if m.get('PolicyGroupType') is not None:
            self.policy_group_type = m.get('PolicyGroupType')

        if m.get('PolicyStatus') is not None:
            self.policy_status = m.get('PolicyStatus')

        if m.get('PortProxy') is not None:
            self.port_proxy = m.get('PortProxy')

        if m.get('PreemptLogin') is not None:
            self.preempt_login = m.get('PreemptLogin')

        if m.get('PreemptLoginUsers') is not None:
            self.preempt_login_users = m.get('PreemptLoginUsers')

        if m.get('PrinterAlert') is not None:
            self.printer_alert = m.get('PrinterAlert')

        if m.get('PrinterAlertContent') is not None:
            self.printer_alert_content = m.get('PrinterAlertContent')

        if m.get('PrinterAlertTitle') is not None:
            self.printer_alert_title = m.get('PrinterAlertTitle')

        if m.get('PrinterRedirection') is not None:
            self.printer_redirection = m.get('PrinterRedirection')

        if m.get('QualityEnhancement') is not None:
            self.quality_enhancement = m.get('QualityEnhancement')

        if m.get('RecordContent') is not None:
            self.record_content = m.get('RecordContent')

        if m.get('RecordContentExpires') is not None:
            self.record_content_expires = m.get('RecordContentExpires')

        if m.get('RecordEventDuration') is not None:
            self.record_event_duration = m.get('RecordEventDuration')

        if m.get('RecordEventFileExts') is not None:
            self.record_event_file_exts = m.get('RecordEventFileExts')

        if m.get('RecordEventFilePaths') is not None:
            self.record_event_file_paths = m.get('RecordEventFilePaths')

        self.record_event_levels = []
        if m.get('RecordEventLevels') is not None:
            for k1 in m.get('RecordEventLevels'):
                temp_model = main_models.DescribePolicyGroupsResponseBodyDescribePolicyGroupsRecordEventLevels()
                self.record_event_levels.append(temp_model.from_map(k1))

        if m.get('RecordEventRegisters') is not None:
            self.record_event_registers = m.get('RecordEventRegisters')

        if m.get('Recording') is not None:
            self.recording = m.get('Recording')

        if m.get('RecordingAudio') is not None:
            self.recording_audio = m.get('RecordingAudio')

        if m.get('RecordingDuration') is not None:
            self.recording_duration = m.get('RecordingDuration')

        if m.get('RecordingEndTime') is not None:
            self.recording_end_time = m.get('RecordingEndTime')

        if m.get('RecordingExpires') is not None:
            self.recording_expires = m.get('RecordingExpires')

        if m.get('RecordingFps') is not None:
            self.recording_fps = m.get('RecordingFps')

        if m.get('RecordingStartTime') is not None:
            self.recording_start_time = m.get('RecordingStartTime')

        if m.get('RecordingUserNotify') is not None:
            self.recording_user_notify = m.get('RecordingUserNotify')

        if m.get('RecordingUserNotifyMessage') is not None:
            self.recording_user_notify_message = m.get('RecordingUserNotifyMessage')

        if m.get('RemoteCoordinate') is not None:
            self.remote_coordinate = m.get('RemoteCoordinate')

        if m.get('ResetDesktop') is not None:
            self.reset_desktop = m.get('ResetDesktop')

        if m.get('ResolutionDpi') is not None:
            self.resolution_dpi = m.get('ResolutionDpi')

        if m.get('ResolutionHeight') is not None:
            self.resolution_height = m.get('ResolutionHeight')

        if m.get('ResolutionModel') is not None:
            self.resolution_model = m.get('ResolutionModel')

        if m.get('ResolutionWidth') is not None:
            self.resolution_width = m.get('ResolutionWidth')

        if m.get('ResourceGroupCount') is not None:
            self.resource_group_count = m.get('ResourceGroupCount')

        if m.get('ResourceRegionId') is not None:
            self.resource_region_id = m.get('ResourceRegionId')

        if m.get('SafeMenu') is not None:
            self.safe_menu = m.get('SafeMenu')

        if m.get('Scope') is not None:
            self.scope = m.get('Scope')

        if m.get('ScopeValue') is not None:
            self.scope_value = m.get('ScopeValue')

        if m.get('ScreenDisplayMode') is not None:
            self.screen_display_mode = m.get('ScreenDisplayMode')

        if m.get('SmoothEnhancement') is not None:
            self.smooth_enhancement = m.get('SmoothEnhancement')

        if m.get('StatusMonitor') is not None:
            self.status_monitor = m.get('StatusMonitor')

        if m.get('StreamingMode') is not None:
            self.streaming_mode = m.get('StreamingMode')

        if m.get('TargetFps') is not None:
            self.target_fps = m.get('TargetFps')

        if m.get('ThreeScreen') is not None:
            self.three_screen = m.get('ThreeScreen')

        if m.get('UsbRedirect') is not None:
            self.usb_redirect = m.get('UsbRedirect')

        self.usb_supply_redirect_rule = []
        if m.get('UsbSupplyRedirectRule') is not None:
            for k1 in m.get('UsbSupplyRedirectRule'):
                temp_model = main_models.DescribePolicyGroupsResponseBodyDescribePolicyGroupsUsbSupplyRedirectRule()
                self.usb_supply_redirect_rule.append(temp_model.from_map(k1))

        if m.get('UseTime') is not None:
            self.use_time = m.get('UseTime')

        if m.get('VideoEncAvgKbps') is not None:
            self.video_enc_avg_kbps = m.get('VideoEncAvgKbps')

        if m.get('VideoEncMaxQP') is not None:
            self.video_enc_max_qp = m.get('VideoEncMaxQP')

        if m.get('VideoEncMinQP') is not None:
            self.video_enc_min_qp = m.get('VideoEncMinQP')

        if m.get('VideoEncPeakKbps') is not None:
            self.video_enc_peak_kbps = m.get('VideoEncPeakKbps')

        if m.get('VideoEncPolicy') is not None:
            self.video_enc_policy = m.get('VideoEncPolicy')

        if m.get('VideoRedirect') is not None:
            self.video_redirect = m.get('VideoRedirect')

        if m.get('VisualQuality') is not None:
            self.visual_quality = m.get('VisualQuality')

        if m.get('Watermark') is not None:
            self.watermark = m.get('Watermark')

        if m.get('WatermarkAntiCam') is not None:
            self.watermark_anti_cam = m.get('WatermarkAntiCam')

        if m.get('WatermarkColor') is not None:
            self.watermark_color = m.get('WatermarkColor')

        if m.get('WatermarkCustomText') is not None:
            self.watermark_custom_text = m.get('WatermarkCustomText')

        if m.get('WatermarkDegree') is not None:
            self.watermark_degree = m.get('WatermarkDegree')

        if m.get('WatermarkFontSize') is not None:
            self.watermark_font_size = m.get('WatermarkFontSize')

        if m.get('WatermarkFontStyle') is not None:
            self.watermark_font_style = m.get('WatermarkFontStyle')

        if m.get('WatermarkPower') is not None:
            self.watermark_power = m.get('WatermarkPower')

        if m.get('WatermarkRowAmount') is not None:
            self.watermark_row_amount = m.get('WatermarkRowAmount')

        if m.get('WatermarkSecurity') is not None:
            self.watermark_security = m.get('WatermarkSecurity')

        if m.get('WatermarkShadow') is not None:
            self.watermark_shadow = m.get('WatermarkShadow')

        if m.get('WatermarkTransparency') is not None:
            self.watermark_transparency = m.get('WatermarkTransparency')

        if m.get('WatermarkTransparencyValue') is not None:
            self.watermark_transparency_value = m.get('WatermarkTransparencyValue')

        if m.get('WatermarkType') is not None:
            self.watermark_type = m.get('WatermarkType')

        if m.get('WuyingKeeper') is not None:
            self.wuying_keeper = m.get('WuyingKeeper')

        if m.get('WyAssistant') is not None:
            self.wy_assistant = m.get('WyAssistant')

        return self

class DescribePolicyGroupsResponseBodyDescribePolicyGroupsUsbSupplyRedirectRule(DaraModel):
    def __init__(
        self,
        description: str = None,
        device_class: str = None,
        device_subclass: str = None,
        product_id: str = None,
        usb_redirect_type: int = None,
        usb_rule_type: int = None,
        vendor_id: str = None,
    ):
        # The rule description.
        self.description = description
        # The device class. This parameter is required when `usbRuleType` is set to 1. For more information, see [Defined Class Codes](https://www.usb.org/defined-class-codes).
        self.device_class = device_class
        # The device subclass. This parameter is required when `usbRuleType` is set to 1. For more information, see [Defined Class Codes](https://www.usb.org/defined-class-codes).
        self.device_subclass = device_subclass
        # The product ID.
        self.product_id = product_id
        # The USB redirection type.
        self.usb_redirect_type = usb_redirect_type
        # The type of the USB redirection rule.
        self.usb_rule_type = usb_rule_type
        # The vendor ID. For more information, see [Valid USB Vendor IDs (VIDs)](https://www.usb.org/sites/default/files/vendor_ids032322.pdf_1.pdf).
        self.vendor_id = vendor_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['Description'] = self.description

        if self.device_class is not None:
            result['DeviceClass'] = self.device_class

        if self.device_subclass is not None:
            result['DeviceSubclass'] = self.device_subclass

        if self.product_id is not None:
            result['ProductId'] = self.product_id

        if self.usb_redirect_type is not None:
            result['UsbRedirectType'] = self.usb_redirect_type

        if self.usb_rule_type is not None:
            result['UsbRuleType'] = self.usb_rule_type

        if self.vendor_id is not None:
            result['VendorId'] = self.vendor_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('DeviceClass') is not None:
            self.device_class = m.get('DeviceClass')

        if m.get('DeviceSubclass') is not None:
            self.device_subclass = m.get('DeviceSubclass')

        if m.get('ProductId') is not None:
            self.product_id = m.get('ProductId')

        if m.get('UsbRedirectType') is not None:
            self.usb_redirect_type = m.get('UsbRedirectType')

        if m.get('UsbRuleType') is not None:
            self.usb_rule_type = m.get('UsbRuleType')

        if m.get('VendorId') is not None:
            self.vendor_id = m.get('VendorId')

        return self

class DescribePolicyGroupsResponseBodyDescribePolicyGroupsRecordEventLevels(DaraModel):
    def __init__(
        self,
        event_level: str = None,
        event_type: str = None,
    ):
        # The event level.
        self.event_level = event_level
        # The event type.
        self.event_type = event_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.event_level is not None:
            result['EventLevel'] = self.event_level

        if self.event_type is not None:
            result['EventType'] = self.event_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EventLevel') is not None:
            self.event_level = m.get('EventLevel')

        if m.get('EventType') is not None:
            self.event_type = m.get('EventType')

        return self

class DescribePolicyGroupsResponseBodyDescribePolicyGroupsNetRedirectRule(DaraModel):
    def __init__(
        self,
        domain: str = None,
        policy: str = None,
        rule_type: str = None,
    ):
        # The policy content.
        self.domain = domain
        # The policy type.
        self.policy = policy
        # The policy type.
        self.rule_type = rule_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.domain is not None:
            result['Domain'] = self.domain

        if self.policy is not None:
            result['Policy'] = self.policy

        if self.rule_type is not None:
            result['RuleType'] = self.rule_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Domain') is not None:
            self.domain = m.get('Domain')

        if m.get('Policy') is not None:
            self.policy = m.get('Policy')

        if m.get('RuleType') is not None:
            self.rule_type = m.get('RuleType')

        return self

class DescribePolicyGroupsResponseBodyDescribePolicyGroupsDomainResolveRule(DaraModel):
    def __init__(
        self,
        description: str = None,
        domain: str = None,
        policy: str = None,
    ):
        # The policy description.
        self.description = description
        # The domain name.
        self.domain = domain
        # The resolution policy.
        self.policy = policy

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['Description'] = self.description

        if self.domain is not None:
            result['Domain'] = self.domain

        if self.policy is not None:
            result['Policy'] = self.policy

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Domain') is not None:
            self.domain = m.get('Domain')

        if m.get('Policy') is not None:
            self.policy = m.get('Policy')

        return self

class DescribePolicyGroupsResponseBodyDescribePolicyGroupsDeviceRules(DaraModel):
    def __init__(
        self,
        device_name: str = None,
        device_pid: str = None,
        device_type: str = None,
        device_vid: str = None,
        opt_command: str = None,
        platforms: str = None,
        redirect_type: str = None,
    ):
        # The device name.
        self.device_name = device_name
        # The product ID.
        self.device_pid = device_pid
        # The peripheral type.
        self.device_type = device_type
        # The vendor ID. For more information, see [Valid USB Vendor IDs (VIDs)](https://www.usb.org/sites/default/files/vendor_ids032322.pdf_1.pdf).
        self.device_vid = device_vid
        # The link optimization command.
        self.opt_command = opt_command
        # The platform types to which the device rule applies.
        self.platforms = platforms
        # The redirection type.
        self.redirect_type = redirect_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.device_name is not None:
            result['DeviceName'] = self.device_name

        if self.device_pid is not None:
            result['DevicePid'] = self.device_pid

        if self.device_type is not None:
            result['DeviceType'] = self.device_type

        if self.device_vid is not None:
            result['DeviceVid'] = self.device_vid

        if self.opt_command is not None:
            result['OptCommand'] = self.opt_command

        if self.platforms is not None:
            result['Platforms'] = self.platforms

        if self.redirect_type is not None:
            result['RedirectType'] = self.redirect_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DeviceName') is not None:
            self.device_name = m.get('DeviceName')

        if m.get('DevicePid') is not None:
            self.device_pid = m.get('DevicePid')

        if m.get('DeviceType') is not None:
            self.device_type = m.get('DeviceType')

        if m.get('DeviceVid') is not None:
            self.device_vid = m.get('DeviceVid')

        if m.get('OptCommand') is not None:
            self.opt_command = m.get('OptCommand')

        if m.get('Platforms') is not None:
            self.platforms = m.get('Platforms')

        if m.get('RedirectType') is not None:
            self.redirect_type = m.get('RedirectType')

        return self

class DescribePolicyGroupsResponseBodyDescribePolicyGroupsDeviceRedirects(DaraModel):
    def __init__(
        self,
        device_type: str = None,
        redirect_type: str = None,
    ):
        # The peripheral type.
        self.device_type = device_type
        # The redirection type. Valid values:
        # 
        # - usbRedirect: USB redirection.
        # - deviceRedirect: Device redirection.
        # - off: Disabled.
        self.redirect_type = redirect_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.device_type is not None:
            result['DeviceType'] = self.device_type

        if self.redirect_type is not None:
            result['RedirectType'] = self.redirect_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DeviceType') is not None:
            self.device_type = m.get('DeviceType')

        if m.get('RedirectType') is not None:
            self.redirect_type = m.get('RedirectType')

        return self

class DescribePolicyGroupsResponseBodyDescribePolicyGroupsClientTypes(DaraModel):
    def __init__(
        self,
        client_type: str = None,
        status: str = None,
    ):
        # The client type.
        self.client_type = client_type
        # Specifies whether to allow a specific type of client to connect to the cloud computer.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_type is not None:
            result['ClientType'] = self.client_type

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientType') is not None:
            self.client_type = m.get('ClientType')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

class DescribePolicyGroupsResponseBodyDescribePolicyGroupsAuthorizeSecurityPolicyRules(DaraModel):
    def __init__(
        self,
        cidr_ip: str = None,
        description: str = None,
        ip_protocol: str = None,
        policy: str = None,
        port_range: str = None,
        priority: str = None,
        type: str = None,
    ):
        # The target of the security group control rule. The value must be an IPv4 CIDR block.
        self.cidr_ip = cidr_ip
        # The description of the security group control rule.
        self.description = description
        # The protocol type of the security group control rule.
        self.ip_protocol = ip_protocol
        # The authorization policy of the security group control rule.
        self.policy = policy
        # The port range of the security group control rule.
        self.port_range = port_range
        # The priority of the security group control rule. A smaller value indicates a higher priority.
        self.priority = priority
        # The direction of the security group control rule.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cidr_ip is not None:
            result['CidrIp'] = self.cidr_ip

        if self.description is not None:
            result['Description'] = self.description

        if self.ip_protocol is not None:
            result['IpProtocol'] = self.ip_protocol

        if self.policy is not None:
            result['Policy'] = self.policy

        if self.port_range is not None:
            result['PortRange'] = self.port_range

        if self.priority is not None:
            result['Priority'] = self.priority

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CidrIp') is not None:
            self.cidr_ip = m.get('CidrIp')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('IpProtocol') is not None:
            self.ip_protocol = m.get('IpProtocol')

        if m.get('Policy') is not None:
            self.policy = m.get('Policy')

        if m.get('PortRange') is not None:
            self.port_range = m.get('PortRange')

        if m.get('Priority') is not None:
            self.priority = m.get('Priority')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class DescribePolicyGroupsResponseBodyDescribePolicyGroupsAuthorizeAccessPolicyRules(DaraModel):
    def __init__(
        self,
        cidr_ip: str = None,
        description: str = None,
    ):
        # The client access IP address CIDR block. The value must be an IPv4 CIDR block.
        self.cidr_ip = cidr_ip
        # The description of the client access IP address CIDR block.
        self.description = description

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cidr_ip is not None:
            result['CidrIp'] = self.cidr_ip

        if self.description is not None:
            result['Description'] = self.description

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CidrIp') is not None:
            self.cidr_ip = m.get('CidrIp')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        return self

class DescribePolicyGroupsResponseBodyDescribePolicyGroupsAppScreenshotBuckets(DaraModel):
    def __init__(
        self,
        bucket_name: str = None,
        bucket_region_id: str = None,
    ):
        # The bucket name.
        self.bucket_name = bucket_name
        # The region where the user\"s OSS bucket is located. It must match the actual region of the bucket.
        self.bucket_region_id = bucket_region_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bucket_name is not None:
            result['BucketName'] = self.bucket_name

        if self.bucket_region_id is not None:
            result['BucketRegionId'] = self.bucket_region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BucketName') is not None:
            self.bucket_name = m.get('BucketName')

        if m.get('BucketRegionId') is not None:
            self.bucket_region_id = m.get('BucketRegionId')

        return self

