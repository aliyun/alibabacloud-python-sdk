# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ecd20200930 import models as main_models
from darabonba.model import DaraModel

class ModifyCenterPolicyRequest(DaraModel):
    def __init__(
        self,
        academic_proxy: str = None,
        admin_access: str = None,
        admin_keyboard_on_full_screen: str = None,
        admin_keyboard_on_windows: str = None,
        app_content_protection: str = None,
        app_screenshot_buckets: List[main_models.ModifyCenterPolicyRequestAppScreenshotBuckets] = None,
        app_screenshot_notice_color: str = None,
        app_screenshot_notice_en: str = None,
        app_screenshot_notice_zh: str = None,
        authorize_access_policy_rule: List[main_models.ModifyCenterPolicyRequestAuthorizeAccessPolicyRule] = None,
        authorize_security_policy_rule: List[main_models.ModifyCenterPolicyRequestAuthorizeSecurityPolicyRule] = None,
        auto_reconnect: str = None,
        auto_save_app_screenshot: str = None,
        business_channel: str = None,
        business_type: int = None,
        camera_redirect: str = None,
        client_control_menu: str = None,
        client_create_snapshot: str = None,
        client_type: List[main_models.ModifyCenterPolicyRequestClientType] = None,
        clipboard: str = None,
        clipboard_graineds: List[main_models.ModifyCenterPolicyRequestClipboardGraineds] = None,
        clipboard_scope: str = None,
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
        device_connect_hint: str = None,
        device_redirects: List[main_models.ModifyCenterPolicyRequestDeviceRedirects] = None,
        device_rules: List[main_models.ModifyCenterPolicyRequestDeviceRules] = None,
        disconnect_keep_session: str = None,
        disconnect_keep_session_time: int = None,
        disk_overload: str = None,
        display_mode: str = None,
        domain_resolve_rule: List[main_models.ModifyCenterPolicyRequestDomainResolveRule] = None,
        domain_resolve_rule_type: str = None,
        enable_session_rate_limiting: str = None,
        end_user_apply_admin_coordinate: str = None,
        end_user_group_coordinate: str = None,
        external_drive: str = None,
        file_migrate: str = None,
        file_transfer_address: str = None,
        file_transfer_in_size: str = None,
        file_transfer_in_unit: str = None,
        file_transfer_out_size: str = None,
        file_transfer_out_unit: str = None,
        file_transfer_size_limit: str = None,
        file_transfer_speed: str = None,
        file_transfer_speed_location: str = None,
        folder_sync: str = None,
        gpu_acceleration: str = None,
        hover_config_msg: str = None,
        html_5file_transfer: str = None,
        internet_communication_protocol: str = None,
        internet_printer: str = None,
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
        net_redirect_rule: List[main_models.ModifyCenterPolicyRequestNetRedirectRule] = None,
        no_operation_disconnect: str = None,
        no_operation_disconnect_time: int = None,
        policy_group_id: str = None,
        port_proxy: str = None,
        printer_alert: str = None,
        printer_alert_content: str = None,
        printer_alert_title: str = None,
        printer_redirect: str = None,
        quality_enhancement: str = None,
        record_event_duration: int = None,
        record_event_file_exts: List[str] = None,
        record_event_file_paths: List[str] = None,
        record_event_levels: List[main_models.ModifyCenterPolicyRequestRecordEventLevels] = None,
        record_event_registers: List[str] = None,
        record_events: List[str] = None,
        recording: str = None,
        recording_audio: str = None,
        recording_duration: int = None,
        recording_end_time: str = None,
        recording_expires: int = None,
        recording_fps: str = None,
        recording_start_time: str = None,
        recording_user_notify: str = None,
        recording_user_notify_message: str = None,
        region_id: str = None,
        remote_coordinate: str = None,
        reset_desktop: str = None,
        resolution_dpi: int = None,
        resolution_height: int = None,
        resolution_model: str = None,
        resolution_width: int = None,
        resource_type: str = None,
        revoke_access_policy_rule: List[main_models.ModifyCenterPolicyRequestRevokeAccessPolicyRule] = None,
        revoke_security_policy_rule: List[main_models.ModifyCenterPolicyRequestRevokeSecurityPolicyRule] = None,
        safe_menu: str = None,
        scope: str = None,
        scope_value: List[str] = None,
        screen_display_mode: str = None,
        session_max_rate_kbps: int = None,
        smooth_enhancement: str = None,
        status_monitor: str = None,
        streaming_mode: str = None,
        target_fps: int = None,
        taskbar: str = None,
        three_screen: str = None,
        usb_redirect: str = None,
        usb_supply_redirect_rule: List[main_models.ModifyCenterPolicyRequestUsbSupplyRedirectRule] = None,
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
        watermark_column_amount: int = None,
        watermark_custom_text: str = None,
        watermark_degree: float = None,
        watermark_font_size: int = None,
        watermark_font_style: str = None,
        watermark_power: str = None,
        watermark_row_amount: int = None,
        watermark_security: str = None,
        watermark_shadow: str = None,
        watermark_transparency_value: int = None,
        watermark_type: str = None,
        wuying_keeper: str = None,
        wy_assistant: str = None,
    ):
        # Specifies whether to enable the academic proxy feature. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.academic_proxy = academic_proxy
        # Specifies whether the user has administrator permissions after logging on to the cloud computer.
        # > This feature is in targeted invitation-only preview and is not available to the public.
        self.admin_access = admin_access
        # Specifies whether to enable administrator keyboard control in full-screen mode. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.admin_keyboard_on_full_screen = admin_keyboard_on_full_screen
        # Specifies whether to enable administrator keyboard control in Windows systems. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.admin_keyboard_on_windows = admin_keyboard_on_windows
        # Specifies whether to enable the screen capture prevention feature.
        self.app_content_protection = app_content_protection
        # The list of custom OSS buckets for mobile screenshots used for screen capture prevention.
        self.app_screenshot_buckets = app_screenshot_buckets
        # The color of the mobile screenshot reminder text in hexadecimal format.
        self.app_screenshot_notice_color = app_screenshot_notice_color
        # The mobile screenshot reminder text (English).
        self.app_screenshot_notice_en = app_screenshot_notice_en
        # The mobile screenshot reminder text (Chinese).
        self.app_screenshot_notice_zh = app_screenshot_notice_zh
        # The list of client IP address whitelists to add.
        self.authorize_access_policy_rule = authorize_access_policy_rule
        # The list of security group control rules to be added.
        self.authorize_security_policy_rule = authorize_security_policy_rule
        # Specifies whether to automatically reconnect after disconnection.
        self.auto_reconnect = auto_reconnect
        # Specifies whether to automatically save mobile screenshots. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.auto_save_app_screenshot = auto_save_app_screenshot
        # The business channel. Valid values:
        # - Enterprise: Enterprise Edition.
        # - Business: Business Edition.
        self.business_channel = business_channel
        # The business type.
        # 
        # This parameter is required.
        self.business_type = business_type
        # The local camera redirection setting. This parameter takes effect when no local camera redirection policy is specified in DeviceRedirects.
        self.camera_redirect = camera_redirect
        # The client control menu display switch. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.client_control_menu = client_control_menu
        # Specifies whether to enable the feature that allows clients to create custom snapshots. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.client_create_snapshot = client_create_snapshot
        # The list of logon method control rules. This parameter is used to control which clients can be used to access the cloud computer.
        self.client_type = client_type
        # The clipboard permissions.
        self.clipboard = clipboard
        # The fine-grained clipboard control configuration.
        self.clipboard_graineds = clipboard_graineds
        # The effective scope of the clipboard.
        self.clipboard_scope = clipboard_scope
        # Specifies whether color enhancement is enabled in common scenarios for design and 3D applications.
        self.color_enhancement = color_enhancement
        # The local drive clipboard feature switch. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.cpd_drive_clipboard = cpd_drive_clipboard
        # The CPU frequency reduction duration. Valid values: 30 to 120. Unit: seconds.
        self.cpu_down_grade_duration = cpu_down_grade_duration
        # Specifies whether to enable CPU overload protection. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.cpu_overload = cpu_overload
        # The process name.
        self.cpu_processors = cpu_processors
        # Specifies whether to enable the CPU protection mode.
        self.cpu_protected_mode = cpu_protected_mode
        # The overall CPU utilization percentage. Valid values: 70 to 90.
        self.cpu_rate_limit = cpu_rate_limit
        # The overall CPU sampling duration. Valid values: 10 to 60. Unit: seconds.
        self.cpu_sample_duration = cpu_sample_duration
        # The single-core CPU utilization percentage. Valid values: 70 to 100.
        self.cpu_single_rate_limit = cpu_single_rate_limit
        # The description of the NAS file system.
        self.description = description
        # The prompt control for peripheral connections.
        self.device_connect_hint = device_connect_hint
        # The list of device redirection rules.
        self.device_redirects = device_redirects
        # The list of custom peripheral rules.
        self.device_rules = device_rules
        # The session retention setting after disconnection.
        # >  This applies only to cloud application policies.
        self.disconnect_keep_session = disconnect_keep_session
        # The session retention duration after disconnection. Valid values: 30 to 7200. Unit: seconds.
        # >  This applies only to cloud application policies.
        self.disconnect_keep_session_time = disconnect_keep_session_time
        # Specifies whether to enable disk overload protection. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.disk_overload = disk_overload
        # The display mode.
        self.display_mode = display_mode
        # The domain name resolution policies.
        self.domain_resolve_rule = domain_resolve_rule
        # The domain name resolution policy type.
        self.domain_resolve_rule_type = domain_resolve_rule_type
        # Specifies whether to enable session bandwidth throttling.
        self.enable_session_rate_limiting = enable_session_rate_limiting
        # Specifies whether users can request administrator assistance.
        self.end_user_apply_admin_coordinate = end_user_apply_admin_coordinate
        # Specifies whether users in the same office network can share cloud computers.
        self.end_user_group_coordinate = end_user_group_coordinate
        # Specifies whether to allow the use of external storage devices. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.external_drive = external_drive
        # The file migration setting.
        self.file_migrate = file_migrate
        # The service address for the file transfer feature.
        self.file_transfer_address = file_transfer_address
        # The maximum file size allowed for a single transfer to the cloud computer. This parameter must be used together with the transfer-in unit parameter.
        self.file_transfer_in_size = file_transfer_in_size
        # The unit for the maximum file size allowed for a single transfer to the cloud computer.
        self.file_transfer_in_unit = file_transfer_in_unit
        # The maximum file size allowed for a single transfer from the cloud computer. This parameter must be used together with the transfer-out unit parameter.
        self.file_transfer_out_size = file_transfer_out_size
        # The unit for the maximum file size allowed for a single transfer from the cloud computer.
        self.file_transfer_out_unit = file_transfer_out_unit
        # Specifies whether to enable the file transfer size limit. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.file_transfer_size_limit = file_transfer_size_limit
        # The file transfer speed level.
        self.file_transfer_speed = file_transfer_speed
        # The effective location of the file transfer speed configured on the client.
        self.file_transfer_speed_location = file_transfer_speed_location
        # Specifies whether to enable file synchronization. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.folder_sync = folder_sync
        # Specifies whether to enable the image quality policy for cloud desktops with graphics-optimized specifications. Enable this policy when high performance and user experience are required, such as in professional design scenarios.
        self.gpu_acceleration = gpu_acceleration
        # Specifies whether to enable message prompts for floating ball configurations. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.hover_config_msg = hover_config_msg
        # The file transfer policy for the web client.
        self.html_5file_transfer = html_5file_transfer
        # The network communication protocol.
        self.internet_communication_protocol = internet_communication_protocol
        # The network printer feature switch. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.internet_printer = internet_printer
        # The local disk mapping permissions.
        self.local_drive = local_drive
        # The maximum retry time for reconnecting to a cloud computer when the connection is disconnected due to unexpected issues. Valid values: 30 to 7200. Unit: seconds.
        self.max_reconnect_time = max_reconnect_time
        # Specifies whether to enable the MCP service. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.mcp_service = mcp_service
        # The memory downgrade duration for a single process. Valid values: 30 to 120. Unit: seconds.
        self.memory_down_grade_duration = memory_down_grade_duration
        # Specifies whether to enable memory overload protection. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.memory_overload = memory_overload
        # The process name.
        self.memory_processors = memory_processors
        # Specifies whether to enable the memory protection mode.
        self.memory_protected_mode = memory_protected_mode
        # The overall memory utilization percentage. Valid values: 70 to 90.
        self.memory_rate_limit = memory_rate_limit
        # The overall memory sampling duration. Valid values: 30 to 60. Unit: seconds.
        self.memory_sample_duration = memory_sample_duration
        # The memory utilization percentage of a single process. Valid values: 30 to 60.
        self.memory_single_rate_limit = memory_single_rate_limit
        # The MindCenter policy configuration.
        self.mind_center_config = mind_center_config
        # Specifies whether to provide a restart button in the floating ball of the cloud desktop when you connect to the cloud desktop from a mobile client (Android client<props="china"> and iOS client).
        # 
        # > This applies only to mobile clients of V7.4 or later.
        self.mobile_restart = mobile_restart
        # The security button switch for the Windows system on mobile clients.
        self.mobile_safe_menu = mobile_safe_menu
        # Specifies whether to provide a shutdown button in the floating ball of the cloud desktop when you connect to the cloud desktop from a mobile client (Android client<props="china"> and iOS client).
        # 
        # > This applies only to mobile clients of V7.4 or later.
        self.mobile_shutdown = mobile_shutdown
        # The mobile Wuying Keeper switch.
        self.mobile_wuying_keeper = mobile_wuying_keeper
        # Specifies whether the mobile WyAssistant is enabled.
        self.mobile_wy_assistant = mobile_wy_assistant
        # Specifies whether to enable the model library feature. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.model_library = model_library
        # Specifies whether to enable the multi-screen display feature. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.multi_screen = multi_screen
        # The policy name.
        self.name = name
        # Specifies whether to enable network redirection.
        # 
        # > This feature is in closed beta and is not publicly available.
        self.net_redirect = net_redirect
        # The details of the network redirection policy.
        # 
        # > This feature is in closed beta and is not publicly available.
        # >
        self.net_redirect_rule = net_redirect_rule
        # Specifies whether to disconnect on inactivity.
        # >  This applies only to cloud application policies.
        self.no_operation_disconnect = no_operation_disconnect
        # The duration of inactivity before disconnection. Valid values: 120 to 7200. Unit: seconds.
        # >  This applies only to cloud application policies.
        self.no_operation_disconnect_time = no_operation_disconnect_time
        # The ID of the cloud desktop policy.
        # 
        # This parameter is required.
        self.policy_group_id = policy_group_id
        # Specifies whether to enable the port proxy feature. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.port_proxy = port_proxy
        # The printer pop-up prompt. Valid values:
        # - default: Default value.
        # - off: Disabled.
        # - custom: Custom.
        self.printer_alert = printer_alert
        # The content of the printer pop-up prompt.
        self.printer_alert_content = printer_alert_content
        # The title of the printer pop-up prompt.
        self.printer_alert_title = printer_alert_title
        # The printer redirection policy. This parameter takes effect when no printer redirection policy is specified in DeviceRedirects.
        self.printer_redirect = printer_redirect
        # Specifies whether image quality enhancement is enabled in common scenarios for design and 3D applications.
        self.quality_enhancement = quality_enhancement
        # The screen recording duration after an event is detected in screen recording audit. Unit: minutes. Valid values: 10 to 60.
        self.record_event_duration = record_event_duration
        # The file extensions for screen recording events.
        self.record_event_file_exts = record_event_file_exts
        # The absolute paths for file monitoring in screen recording audit.
        self.record_event_file_paths = record_event_file_paths
        # The levels of screen recording events.
        self.record_event_levels = record_event_levels
        # The absolute paths for registry monitoring in screen recording audit.
        self.record_event_registers = record_event_registers
        # The list of screen recording events.
        self.record_events = record_events
        # Specifies whether to enable screen recording.
        self.recording = recording
        # The audio recording option for the cloud computer.
        self.recording_audio = recording_audio
        # The duration of the screen recording file. Unit: minutes. The recording file is automatically split and uploaded to the storage space based on the specified duration. When the file size reaches 300 MB, it is rotated. Valid values: 10 to 60.
        self.recording_duration = recording_duration
        # The end time of screen recording. Format: HH:MM:SS. This parameter is valid only when Recording is set to PERIOD.
        self.recording_end_time = recording_end_time
        # The retention period of the screen recording file. Valid values: 1 to 180 days.
        self.recording_expires = recording_expires
        # The frame rate of screen recording. Unit: FPS.
        self.recording_fps = recording_fps
        # The start time of screen recording. Format: HH:MM:SS. This parameter is valid only when Recording is set to PERIOD.
        self.recording_start_time = recording_start_time
        # Specifies whether to notify the end user that screen recording is enabled.
        self.recording_user_notify = recording_user_notify
        # The notification message displayed to the end user when screen recording is enabled.
        self.recording_user_notify_message = recording_user_notify_message
        # The region ID. This feature is region-independent. Set this parameter to cn-shanghai.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The keyboard and mouse control permissions for remote assistance.
        self.remote_coordinate = remote_coordinate
        # Specifies whether to reset the cloud desktop.
        self.reset_desktop = reset_desktop
        # The DPI value of the screen resolution.
        self.resolution_dpi = resolution_dpi
        # The height of the resolution. Unit: pixels. Valid values for cloud applications: 500 to 50000. Valid values for cloud desktops: 480 to 4096.
        self.resolution_height = resolution_height
        # The resolution type.
        self.resolution_model = resolution_model
        # The width of the resolution. Unit: pixels. Valid values for cloud applications: 500 to 50000. Valid values for cloud desktops: 480 to 4096.
        self.resolution_width = resolution_width
        # The resource type.
        # 
        # This parameter is required.
        self.resource_type = resource_type
        # The list of client IP address whitelists to delete.
        self.revoke_access_policy_rule = revoke_access_policy_rule
        # The list of security group control rules to delete.
        self.revoke_security_policy_rule = revoke_security_policy_rule
        # The security center shortcut switch. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.safe_menu = safe_menu
        # The effective scope of the policy.
        self.scope = scope
        # The value to be filled in when Scope is set to IP. This parameter takes effect only when Scope is set to IP.
        self.scope_value = scope_value
        # The screen display mode.
        self.screen_display_mode = screen_display_mode
        # The maximum value for session bandwidth throttling. Unit: Kbit/s. Valid values: 2000 to 100000.
        self.session_max_rate_kbps = session_max_rate_kbps
        # Specifies whether to enable smoothness enhancement in daily office scenarios.
        self.smooth_enhancement = smooth_enhancement
        # Specifies whether to provide an entry for the status monitoring feature in the floating ball of the cloud desktop.
        self.status_monitor = status_monitor
        # The streaming mode.
        self.streaming_mode = streaming_mode
        # The target frame rate. Valid values: 10 to 60.
        self.target_fps = target_fps
        # The application taskbar.
        # >  This applies only to cloud application policies.
        self.taskbar = taskbar
        # Specifies whether to enable the triple-screen display feature. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.three_screen = three_screen
        # The USB redirection setting.
        self.usb_redirect = usb_redirect
        # The USB redirection rule.
        self.usb_supply_redirect_rule = usb_supply_redirect_rule
        # The floating ball usage duration display switch. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.use_time = use_time
        # The average bitrate for video encoding. Unit: Kbit/s. Valid values: 1000 to 50000.
        self.video_enc_avg_kbps = video_enc_avg_kbps
        # The maximum QP for video encoding, which indicates the lowest image quality. Valid values: 0 to 51.
        self.video_enc_max_qp = video_enc_max_qp
        # The minimum quantization parameter (QP) for video encoding, which indicates the highest quality. Valid values: 0 to 51.
        self.video_enc_min_qp = video_enc_min_qp
        # The peak video encoding bitrate. Unit: Kbps. Valid values: 1000 to 50000.
        self.video_enc_peak_kbps = video_enc_peak_kbps
        # The video encoding policy.
        self.video_enc_policy = video_enc_policy
        # The multimedia redirection setting.
        self.video_redirect = video_redirect
        # The image display quality policy.
        self.visual_quality = visual_quality
        # The watermark setting.
        self.watermark = watermark
        # The blind watermark anti-camera feature.
        self.watermark_anti_cam = watermark_anti_cam
        # The font color of the watermark. Valid values: 0 to 16777215.
        self.watermark_color = watermark_color
        # The number of watermark columns. Valid values: 3 to 10.
        self.watermark_column_amount = watermark_column_amount
        # If you set the WatermarkType parameter to custom, you must also use the WatermarkCustomText parameter to specify the custom text.
        self.watermark_custom_text = watermark_custom_text
        # The tilt angle of the watermark. Valid values: -10 to -30.
        self.watermark_degree = watermark_degree
        # The font size of the watermark. Valid values: 10 to 20.
        self.watermark_font_size = watermark_font_size
        # The font style of the watermark.
        self.watermark_font_style = watermark_font_style
        # The blind watermark enhancement level.
        self.watermark_power = watermark_power
        # The number of watermark rows. Valid values: 3 to 10.
        self.watermark_row_amount = watermark_row_amount
        # The security priority rule for blind watermarks.
        self.watermark_security = watermark_security
        # Specifies whether to enable the watermark shadow effect. Valid values:
        # - on: Enabled.
        # - off: Disabled.
        self.watermark_shadow = watermark_shadow
        # The watermark opacity. A larger value indicates lower transparency. Valid values: 10 to 100.
        self.watermark_transparency_value = watermark_transparency_value
        # The watermark type. You can select up to three types and separate them with commas (,).
        # 
        # > If you set this parameter to custom, you must also use the WatermarkCustomText parameter to specify the custom text.
        self.watermark_type = watermark_type
        # The Wuying Keeper switch.
        self.wuying_keeper = wuying_keeper
        # Specifies whether to provide the entry point for the Wuying AI Assistant feature in the floating widget of the cloud computer when connecting to the cloud computer through a desktop client, including Windows and macOS clients.
        # 
        # > This parameter is applicable only to desktop clients of V7.7 or later.
        self.wy_assistant = wy_assistant

    def validate(self):
        if self.app_screenshot_buckets:
            for v1 in self.app_screenshot_buckets:
                 if v1:
                    v1.validate()
        if self.authorize_access_policy_rule:
            for v1 in self.authorize_access_policy_rule:
                 if v1:
                    v1.validate()
        if self.authorize_security_policy_rule:
            for v1 in self.authorize_security_policy_rule:
                 if v1:
                    v1.validate()
        if self.client_type:
            for v1 in self.client_type:
                 if v1:
                    v1.validate()
        if self.clipboard_graineds:
            for v1 in self.clipboard_graineds:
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
        if self.revoke_access_policy_rule:
            for v1 in self.revoke_access_policy_rule:
                 if v1:
                    v1.validate()
        if self.revoke_security_policy_rule:
            for v1 in self.revoke_security_policy_rule:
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

        result['AuthorizeAccessPolicyRule'] = []
        if self.authorize_access_policy_rule is not None:
            for k1 in self.authorize_access_policy_rule:
                result['AuthorizeAccessPolicyRule'].append(k1.to_map() if k1 else None)

        result['AuthorizeSecurityPolicyRule'] = []
        if self.authorize_security_policy_rule is not None:
            for k1 in self.authorize_security_policy_rule:
                result['AuthorizeSecurityPolicyRule'].append(k1.to_map() if k1 else None)

        if self.auto_reconnect is not None:
            result['AutoReconnect'] = self.auto_reconnect

        if self.auto_save_app_screenshot is not None:
            result['AutoSaveAppScreenshot'] = self.auto_save_app_screenshot

        if self.business_channel is not None:
            result['BusinessChannel'] = self.business_channel

        if self.business_type is not None:
            result['BusinessType'] = self.business_type

        if self.camera_redirect is not None:
            result['CameraRedirect'] = self.camera_redirect

        if self.client_control_menu is not None:
            result['ClientControlMenu'] = self.client_control_menu

        if self.client_create_snapshot is not None:
            result['ClientCreateSnapshot'] = self.client_create_snapshot

        result['ClientType'] = []
        if self.client_type is not None:
            for k1 in self.client_type:
                result['ClientType'].append(k1.to_map() if k1 else None)

        if self.clipboard is not None:
            result['Clipboard'] = self.clipboard

        result['ClipboardGraineds'] = []
        if self.clipboard_graineds is not None:
            for k1 in self.clipboard_graineds:
                result['ClipboardGraineds'].append(k1.to_map() if k1 else None)

        if self.clipboard_scope is not None:
            result['ClipboardScope'] = self.clipboard_scope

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

        if self.disconnect_keep_session is not None:
            result['DisconnectKeepSession'] = self.disconnect_keep_session

        if self.disconnect_keep_session_time is not None:
            result['DisconnectKeepSessionTime'] = self.disconnect_keep_session_time

        if self.disk_overload is not None:
            result['DiskOverload'] = self.disk_overload

        if self.display_mode is not None:
            result['DisplayMode'] = self.display_mode

        result['DomainResolveRule'] = []
        if self.domain_resolve_rule is not None:
            for k1 in self.domain_resolve_rule:
                result['DomainResolveRule'].append(k1.to_map() if k1 else None)

        if self.domain_resolve_rule_type is not None:
            result['DomainResolveRuleType'] = self.domain_resolve_rule_type

        if self.enable_session_rate_limiting is not None:
            result['EnableSessionRateLimiting'] = self.enable_session_rate_limiting

        if self.end_user_apply_admin_coordinate is not None:
            result['EndUserApplyAdminCoordinate'] = self.end_user_apply_admin_coordinate

        if self.end_user_group_coordinate is not None:
            result['EndUserGroupCoordinate'] = self.end_user_group_coordinate

        if self.external_drive is not None:
            result['ExternalDrive'] = self.external_drive

        if self.file_migrate is not None:
            result['FileMigrate'] = self.file_migrate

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

        if self.html_5file_transfer is not None:
            result['Html5FileTransfer'] = self.html_5file_transfer

        if self.internet_communication_protocol is not None:
            result['InternetCommunicationProtocol'] = self.internet_communication_protocol

        if self.internet_printer is not None:
            result['InternetPrinter'] = self.internet_printer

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

        if self.no_operation_disconnect is not None:
            result['NoOperationDisconnect'] = self.no_operation_disconnect

        if self.no_operation_disconnect_time is not None:
            result['NoOperationDisconnectTime'] = self.no_operation_disconnect_time

        if self.policy_group_id is not None:
            result['PolicyGroupId'] = self.policy_group_id

        if self.port_proxy is not None:
            result['PortProxy'] = self.port_proxy

        if self.printer_alert is not None:
            result['PrinterAlert'] = self.printer_alert

        if self.printer_alert_content is not None:
            result['PrinterAlertContent'] = self.printer_alert_content

        if self.printer_alert_title is not None:
            result['PrinterAlertTitle'] = self.printer_alert_title

        if self.printer_redirect is not None:
            result['PrinterRedirect'] = self.printer_redirect

        if self.quality_enhancement is not None:
            result['QualityEnhancement'] = self.quality_enhancement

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

        if self.record_events is not None:
            result['RecordEvents'] = self.record_events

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

        if self.region_id is not None:
            result['RegionId'] = self.region_id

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

        if self.resource_type is not None:
            result['ResourceType'] = self.resource_type

        result['RevokeAccessPolicyRule'] = []
        if self.revoke_access_policy_rule is not None:
            for k1 in self.revoke_access_policy_rule:
                result['RevokeAccessPolicyRule'].append(k1.to_map() if k1 else None)

        result['RevokeSecurityPolicyRule'] = []
        if self.revoke_security_policy_rule is not None:
            for k1 in self.revoke_security_policy_rule:
                result['RevokeSecurityPolicyRule'].append(k1.to_map() if k1 else None)

        if self.safe_menu is not None:
            result['SafeMenu'] = self.safe_menu

        if self.scope is not None:
            result['Scope'] = self.scope

        if self.scope_value is not None:
            result['ScopeValue'] = self.scope_value

        if self.screen_display_mode is not None:
            result['ScreenDisplayMode'] = self.screen_display_mode

        if self.session_max_rate_kbps is not None:
            result['SessionMaxRateKbps'] = self.session_max_rate_kbps

        if self.smooth_enhancement is not None:
            result['SmoothEnhancement'] = self.smooth_enhancement

        if self.status_monitor is not None:
            result['StatusMonitor'] = self.status_monitor

        if self.streaming_mode is not None:
            result['StreamingMode'] = self.streaming_mode

        if self.target_fps is not None:
            result['TargetFps'] = self.target_fps

        if self.taskbar is not None:
            result['Taskbar'] = self.taskbar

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

        if self.watermark_column_amount is not None:
            result['WatermarkColumnAmount'] = self.watermark_column_amount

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
                temp_model = main_models.ModifyCenterPolicyRequestAppScreenshotBuckets()
                self.app_screenshot_buckets.append(temp_model.from_map(k1))

        if m.get('AppScreenshotNoticeColor') is not None:
            self.app_screenshot_notice_color = m.get('AppScreenshotNoticeColor')

        if m.get('AppScreenshotNoticeEn') is not None:
            self.app_screenshot_notice_en = m.get('AppScreenshotNoticeEn')

        if m.get('AppScreenshotNoticeZh') is not None:
            self.app_screenshot_notice_zh = m.get('AppScreenshotNoticeZh')

        self.authorize_access_policy_rule = []
        if m.get('AuthorizeAccessPolicyRule') is not None:
            for k1 in m.get('AuthorizeAccessPolicyRule'):
                temp_model = main_models.ModifyCenterPolicyRequestAuthorizeAccessPolicyRule()
                self.authorize_access_policy_rule.append(temp_model.from_map(k1))

        self.authorize_security_policy_rule = []
        if m.get('AuthorizeSecurityPolicyRule') is not None:
            for k1 in m.get('AuthorizeSecurityPolicyRule'):
                temp_model = main_models.ModifyCenterPolicyRequestAuthorizeSecurityPolicyRule()
                self.authorize_security_policy_rule.append(temp_model.from_map(k1))

        if m.get('AutoReconnect') is not None:
            self.auto_reconnect = m.get('AutoReconnect')

        if m.get('AutoSaveAppScreenshot') is not None:
            self.auto_save_app_screenshot = m.get('AutoSaveAppScreenshot')

        if m.get('BusinessChannel') is not None:
            self.business_channel = m.get('BusinessChannel')

        if m.get('BusinessType') is not None:
            self.business_type = m.get('BusinessType')

        if m.get('CameraRedirect') is not None:
            self.camera_redirect = m.get('CameraRedirect')

        if m.get('ClientControlMenu') is not None:
            self.client_control_menu = m.get('ClientControlMenu')

        if m.get('ClientCreateSnapshot') is not None:
            self.client_create_snapshot = m.get('ClientCreateSnapshot')

        self.client_type = []
        if m.get('ClientType') is not None:
            for k1 in m.get('ClientType'):
                temp_model = main_models.ModifyCenterPolicyRequestClientType()
                self.client_type.append(temp_model.from_map(k1))

        if m.get('Clipboard') is not None:
            self.clipboard = m.get('Clipboard')

        self.clipboard_graineds = []
        if m.get('ClipboardGraineds') is not None:
            for k1 in m.get('ClipboardGraineds'):
                temp_model = main_models.ModifyCenterPolicyRequestClipboardGraineds()
                self.clipboard_graineds.append(temp_model.from_map(k1))

        if m.get('ClipboardScope') is not None:
            self.clipboard_scope = m.get('ClipboardScope')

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

        if m.get('DeviceConnectHint') is not None:
            self.device_connect_hint = m.get('DeviceConnectHint')

        self.device_redirects = []
        if m.get('DeviceRedirects') is not None:
            for k1 in m.get('DeviceRedirects'):
                temp_model = main_models.ModifyCenterPolicyRequestDeviceRedirects()
                self.device_redirects.append(temp_model.from_map(k1))

        self.device_rules = []
        if m.get('DeviceRules') is not None:
            for k1 in m.get('DeviceRules'):
                temp_model = main_models.ModifyCenterPolicyRequestDeviceRules()
                self.device_rules.append(temp_model.from_map(k1))

        if m.get('DisconnectKeepSession') is not None:
            self.disconnect_keep_session = m.get('DisconnectKeepSession')

        if m.get('DisconnectKeepSessionTime') is not None:
            self.disconnect_keep_session_time = m.get('DisconnectKeepSessionTime')

        if m.get('DiskOverload') is not None:
            self.disk_overload = m.get('DiskOverload')

        if m.get('DisplayMode') is not None:
            self.display_mode = m.get('DisplayMode')

        self.domain_resolve_rule = []
        if m.get('DomainResolveRule') is not None:
            for k1 in m.get('DomainResolveRule'):
                temp_model = main_models.ModifyCenterPolicyRequestDomainResolveRule()
                self.domain_resolve_rule.append(temp_model.from_map(k1))

        if m.get('DomainResolveRuleType') is not None:
            self.domain_resolve_rule_type = m.get('DomainResolveRuleType')

        if m.get('EnableSessionRateLimiting') is not None:
            self.enable_session_rate_limiting = m.get('EnableSessionRateLimiting')

        if m.get('EndUserApplyAdminCoordinate') is not None:
            self.end_user_apply_admin_coordinate = m.get('EndUserApplyAdminCoordinate')

        if m.get('EndUserGroupCoordinate') is not None:
            self.end_user_group_coordinate = m.get('EndUserGroupCoordinate')

        if m.get('ExternalDrive') is not None:
            self.external_drive = m.get('ExternalDrive')

        if m.get('FileMigrate') is not None:
            self.file_migrate = m.get('FileMigrate')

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

        if m.get('Html5FileTransfer') is not None:
            self.html_5file_transfer = m.get('Html5FileTransfer')

        if m.get('InternetCommunicationProtocol') is not None:
            self.internet_communication_protocol = m.get('InternetCommunicationProtocol')

        if m.get('InternetPrinter') is not None:
            self.internet_printer = m.get('InternetPrinter')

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
                temp_model = main_models.ModifyCenterPolicyRequestNetRedirectRule()
                self.net_redirect_rule.append(temp_model.from_map(k1))

        if m.get('NoOperationDisconnect') is not None:
            self.no_operation_disconnect = m.get('NoOperationDisconnect')

        if m.get('NoOperationDisconnectTime') is not None:
            self.no_operation_disconnect_time = m.get('NoOperationDisconnectTime')

        if m.get('PolicyGroupId') is not None:
            self.policy_group_id = m.get('PolicyGroupId')

        if m.get('PortProxy') is not None:
            self.port_proxy = m.get('PortProxy')

        if m.get('PrinterAlert') is not None:
            self.printer_alert = m.get('PrinterAlert')

        if m.get('PrinterAlertContent') is not None:
            self.printer_alert_content = m.get('PrinterAlertContent')

        if m.get('PrinterAlertTitle') is not None:
            self.printer_alert_title = m.get('PrinterAlertTitle')

        if m.get('PrinterRedirect') is not None:
            self.printer_redirect = m.get('PrinterRedirect')

        if m.get('QualityEnhancement') is not None:
            self.quality_enhancement = m.get('QualityEnhancement')

        if m.get('RecordEventDuration') is not None:
            self.record_event_duration = m.get('RecordEventDuration')

        if m.get('RecordEventFileExts') is not None:
            self.record_event_file_exts = m.get('RecordEventFileExts')

        if m.get('RecordEventFilePaths') is not None:
            self.record_event_file_paths = m.get('RecordEventFilePaths')

        self.record_event_levels = []
        if m.get('RecordEventLevels') is not None:
            for k1 in m.get('RecordEventLevels'):
                temp_model = main_models.ModifyCenterPolicyRequestRecordEventLevels()
                self.record_event_levels.append(temp_model.from_map(k1))

        if m.get('RecordEventRegisters') is not None:
            self.record_event_registers = m.get('RecordEventRegisters')

        if m.get('RecordEvents') is not None:
            self.record_events = m.get('RecordEvents')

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

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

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

        if m.get('ResourceType') is not None:
            self.resource_type = m.get('ResourceType')

        self.revoke_access_policy_rule = []
        if m.get('RevokeAccessPolicyRule') is not None:
            for k1 in m.get('RevokeAccessPolicyRule'):
                temp_model = main_models.ModifyCenterPolicyRequestRevokeAccessPolicyRule()
                self.revoke_access_policy_rule.append(temp_model.from_map(k1))

        self.revoke_security_policy_rule = []
        if m.get('RevokeSecurityPolicyRule') is not None:
            for k1 in m.get('RevokeSecurityPolicyRule'):
                temp_model = main_models.ModifyCenterPolicyRequestRevokeSecurityPolicyRule()
                self.revoke_security_policy_rule.append(temp_model.from_map(k1))

        if m.get('SafeMenu') is not None:
            self.safe_menu = m.get('SafeMenu')

        if m.get('Scope') is not None:
            self.scope = m.get('Scope')

        if m.get('ScopeValue') is not None:
            self.scope_value = m.get('ScopeValue')

        if m.get('ScreenDisplayMode') is not None:
            self.screen_display_mode = m.get('ScreenDisplayMode')

        if m.get('SessionMaxRateKbps') is not None:
            self.session_max_rate_kbps = m.get('SessionMaxRateKbps')

        if m.get('SmoothEnhancement') is not None:
            self.smooth_enhancement = m.get('SmoothEnhancement')

        if m.get('StatusMonitor') is not None:
            self.status_monitor = m.get('StatusMonitor')

        if m.get('StreamingMode') is not None:
            self.streaming_mode = m.get('StreamingMode')

        if m.get('TargetFps') is not None:
            self.target_fps = m.get('TargetFps')

        if m.get('Taskbar') is not None:
            self.taskbar = m.get('Taskbar')

        if m.get('ThreeScreen') is not None:
            self.three_screen = m.get('ThreeScreen')

        if m.get('UsbRedirect') is not None:
            self.usb_redirect = m.get('UsbRedirect')

        self.usb_supply_redirect_rule = []
        if m.get('UsbSupplyRedirectRule') is not None:
            for k1 in m.get('UsbSupplyRedirectRule'):
                temp_model = main_models.ModifyCenterPolicyRequestUsbSupplyRedirectRule()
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

        if m.get('WatermarkColumnAmount') is not None:
            self.watermark_column_amount = m.get('WatermarkColumnAmount')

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

        if m.get('WatermarkTransparencyValue') is not None:
            self.watermark_transparency_value = m.get('WatermarkTransparencyValue')

        if m.get('WatermarkType') is not None:
            self.watermark_type = m.get('WatermarkType')

        if m.get('WuyingKeeper') is not None:
            self.wuying_keeper = m.get('WuyingKeeper')

        if m.get('WyAssistant') is not None:
            self.wy_assistant = m.get('WyAssistant')

        return self

class ModifyCenterPolicyRequestUsbSupplyRedirectRule(DaraModel):
    def __init__(
        self,
        description: str = None,
        product_id: str = None,
        usb_redirect_type: str = None,
        usb_rule_type: str = None,
        vendor_id: str = None,
    ):
        # The rule description.
        self.description = description
        # The product ID.
        self.product_id = product_id
        # The USB redirection type.
        self.usb_redirect_type = usb_redirect_type
        # The USB redirection rule type.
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

        if m.get('ProductId') is not None:
            self.product_id = m.get('ProductId')

        if m.get('UsbRedirectType') is not None:
            self.usb_redirect_type = m.get('UsbRedirectType')

        if m.get('UsbRuleType') is not None:
            self.usb_rule_type = m.get('UsbRuleType')

        if m.get('VendorId') is not None:
            self.vendor_id = m.get('VendorId')

        return self

class ModifyCenterPolicyRequestRevokeSecurityPolicyRule(DaraModel):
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
        # The target IPv4 CIDR block of the security group control rule to delete.
        self.cidr_ip = cidr_ip
        # The description of the security group control rule to delete.
        self.description = description
        # The protocol type of the security group control rule to delete.
        self.ip_protocol = ip_protocol
        # The authorization policy of the security group control rule to delete.
        self.policy = policy
        # The port range of the security group control rule to delete. The valid port range is determined by the value of IpProtocol:
        # 
        # - TCP or UDP: 1 to 65535. Separate the start port and the end port with a forward slash (/). Example: 1/200.
        # - ICMP: -1/-1.
        # - GRE: -1/-1.
        # - all: -1/-1.
        # 
        # For more information about common ports used by typical applications, see [Common ports](https://help.aliyun.com/document_detail/40724.html).
        self.port_range = port_range
        # The priority of the security group control rule to delete. A smaller value indicates a higher priority. Valid values: 1 to 60. Default value: 1.
        self.priority = priority
        # The direction of the security group control rule to delete.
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

class ModifyCenterPolicyRequestRevokeAccessPolicyRule(DaraModel):
    def __init__(
        self,
        cidr_ip: str = None,
        description: str = None,
    ):
        # The client access IPv4 CIDR block to delete.
        self.cidr_ip = cidr_ip
        # The description of the client IP address whitelist to delete.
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

class ModifyCenterPolicyRequestRecordEventLevels(DaraModel):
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

class ModifyCenterPolicyRequestNetRedirectRule(DaraModel):
    def __init__(
        self,
        domain: str = None,
        policy: str = None,
        rule_type: str = None,
    ):
        # The domain name.
        self.domain = domain
        # The redirection policy.
        self.policy = policy
        # The rule type.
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

class ModifyCenterPolicyRequestDomainResolveRule(DaraModel):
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

class ModifyCenterPolicyRequestDeviceRules(DaraModel):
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

class ModifyCenterPolicyRequestDeviceRedirects(DaraModel):
    def __init__(
        self,
        device_type: str = None,
        redirect_type: str = None,
    ):
        # The peripheral type.
        self.device_type = device_type
        # The redirection type.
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

class ModifyCenterPolicyRequestClipboardGraineds(DaraModel):
    def __init__(
        self,
        clipboard_size: int = None,
        clipboard_size_unit: str = None,
        clipboard_type: str = None,
        grained_type: str = None,
        in_clipboard_size: int = None,
        in_clipboard_size_unit: str = None,
        out_clipboard_size: int = None,
        out_clipboard_size_unit: str = None,
    ):
        # The maximum size limit for a single clipboard transfer. This parameter must be used together with the size unit parameter.
        self.clipboard_size = clipboard_size
        # The unit for the maximum size limit of a single clipboard transfer.
        self.clipboard_size_unit = clipboard_size_unit
        # The fine-grained clipboard control type. Valid values:
        # - off: Disabled.
        # - read: Read-only.
        # - write: Write-only.
        # - readwrite: Read and write.
        self.clipboard_type = clipboard_type
        # The content type for fine-grained clipboard control. Valid values:
        # - text: Text.
        # - richtext: Rich text.
        # - file: File.
        # - picture: Picture.
        self.grained_type = grained_type
        # The maximum size limit for a single clipboard transfer to the cloud desktop. This parameter must be used together with the inbound unit parameter.
        self.in_clipboard_size = in_clipboard_size
        # The unit for the maximum size limit of a single clipboard transfer to the cloud desktop.
        self.in_clipboard_size_unit = in_clipboard_size_unit
        # The maximum size limit for a single clipboard transfer from the cloud desktop. This parameter must be used together with the outbound unit parameter.
        self.out_clipboard_size = out_clipboard_size
        # The unit for the maximum size limit of a single clipboard transfer from the cloud desktop.
        self.out_clipboard_size_unit = out_clipboard_size_unit

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.clipboard_size is not None:
            result['ClipboardSize'] = self.clipboard_size

        if self.clipboard_size_unit is not None:
            result['ClipboardSizeUnit'] = self.clipboard_size_unit

        if self.clipboard_type is not None:
            result['ClipboardType'] = self.clipboard_type

        if self.grained_type is not None:
            result['GrainedType'] = self.grained_type

        if self.in_clipboard_size is not None:
            result['InClipboardSize'] = self.in_clipboard_size

        if self.in_clipboard_size_unit is not None:
            result['InClipboardSizeUnit'] = self.in_clipboard_size_unit

        if self.out_clipboard_size is not None:
            result['OutClipboardSize'] = self.out_clipboard_size

        if self.out_clipboard_size_unit is not None:
            result['OutClipboardSizeUnit'] = self.out_clipboard_size_unit

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClipboardSize') is not None:
            self.clipboard_size = m.get('ClipboardSize')

        if m.get('ClipboardSizeUnit') is not None:
            self.clipboard_size_unit = m.get('ClipboardSizeUnit')

        if m.get('ClipboardType') is not None:
            self.clipboard_type = m.get('ClipboardType')

        if m.get('GrainedType') is not None:
            self.grained_type = m.get('GrainedType')

        if m.get('InClipboardSize') is not None:
            self.in_clipboard_size = m.get('InClipboardSize')

        if m.get('InClipboardSizeUnit') is not None:
            self.in_clipboard_size_unit = m.get('InClipboardSizeUnit')

        if m.get('OutClipboardSize') is not None:
            self.out_clipboard_size = m.get('OutClipboardSize')

        if m.get('OutClipboardSizeUnit') is not None:
            self.out_clipboard_size_unit = m.get('OutClipboardSizeUnit')

        return self

class ModifyCenterPolicyRequestClientType(DaraModel):
    def __init__(
        self,
        client_type: str = None,
        status: str = None,
    ):
        # The client type for logon method control.
        self.client_type = client_type
        # Specifies whether to allow a specific type of client to log on to the cloud computer.
        # 
        # > If you do not configure the ClientType-related parameters, all types of clients are allowed to log on to the cloud computer by default.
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

class ModifyCenterPolicyRequestAuthorizeSecurityPolicyRule(DaraModel):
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
        # The destination of the security group control rule, which is an IPv4 CIDR block.
        self.cidr_ip = cidr_ip
        # The description of the security group control rule.
        self.description = description
        # The protocol type of the security group control rule.
        self.ip_protocol = ip_protocol
        # The authorization policy of the security group control rule.
        self.policy = policy
        # The port range of the security group control rule. The valid port range depends on the value of IpProtocol:
        # 
        # - TCP or UDP: 1 to 65535. Separate the start port and the end port with a forward slash (/). Example: 1/200.
        # - ICMP: -1/-1.
        # - GRE: -1/-1.
        # - all: -1/-1.
        # 
        # For more information about common ports of typical applications, see [Common ports](https://help.aliyun.com/document_detail/40724.html).
        self.port_range = port_range
        # The priority of the security group control rule. A smaller value indicates a higher priority. Valid values: 1 to 60. Default value: 1.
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

class ModifyCenterPolicyRequestAuthorizeAccessPolicyRule(DaraModel):
    def __init__(
        self,
        cidr_ip: str = None,
        description: str = None,
    ):
        # The client access IPv4 CIDR block.
        self.cidr_ip = cidr_ip
        # The description of the client IP address whitelist.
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

class ModifyCenterPolicyRequestAppScreenshotBuckets(DaraModel):
    def __init__(
        self,
        bucket_name: str = None,
        bucket_region_id: str = None,
    ):
        # The name of the bucket.
        self.bucket_name = bucket_name
        # The region where the user\"s OSS bucket is located. The value must match the actual region of the bucket.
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

