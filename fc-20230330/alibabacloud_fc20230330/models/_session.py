# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_fc20230330 import models as main_models
from darabonba.model import DaraModel

class Session(DaraModel):
    def __init__(
        self,
        allow_internet_access: bool = None,
        auto_pause_file_system_only: bool = None,
        container_id: str = None,
        created_time: str = None,
        disable_session_id_reuse: bool = None,
        enable_auto_pause: bool = None,
        enable_auto_resume: bool = None,
        function_name: str = None,
        juice_fs_config: main_models.JuiceFsConfig = None,
        last_modified_time: str = None,
        nas_config: main_models.NASConfig = None,
        network: main_models.CreateSessionNetworkConfig = None,
        oss_mount_config: main_models.OSSMountConfig = None,
        paused_expiration_seconds: int = None,
        polar_fs_config: main_models.PolarFsConfig = None,
        qualifier: str = None,
        session_affinity_type: str = None,
        session_id: str = None,
        session_idle_timeout_in_seconds: int = None,
        session_status: str = None,
        session_ttlin_seconds: int = None,
        snapshot_expiration_seconds: int = None,
        traffic_access_token: str = None,
    ):
        # Specifies whether to allow the session to access the Internet.
        self.allow_internet_access = allow_internet_access
        # Specifies whether to save only the file system during auto-pause.
        self.auto_pause_file_system_only = auto_pause_file_system_only
        # The instance ID of the function associated with the session.
        self.container_id = container_id
        # The time when the session was created.
        self.created_time = created_time
        # Specifies whether to disable session ID reuse. Default value: false. A value of false indicates that after a session expires, you can continue to send requests with the same session ID, and the system treats it as a new session and binds it to a new instance. A value of true indicates that the session ID cannot be reused after the session expires.
        self.disable_session_id_reuse = disable_session_id_reuse
        # Specifies whether to enable auto-pause for the session.
        self.enable_auto_pause = enable_auto_pause
        # Specifies whether to enable auto-resume for the session.
        self.enable_auto_resume = enable_auto_resume
        # The name of the function to which the session belongs.
        self.function_name = function_name
        # The JuiceFS mount configuration.
        self.juice_fs_config = juice_fs_config
        # The time when the session was last updated.
        self.last_modified_time = last_modified_time
        # The NAS configuration. After this configuration is applied, the instance associated with the session can access specified NAS resources.
        self.nas_config = nas_config
        # The network configuration of the session.
        self.network = network
        # The OSS mount configuration, which allows the associated function instance to access specified OSS resources.
        self.oss_mount_config = oss_mount_config
        # The retention duration for the session in deep hibernation, in seconds. The minimum value is 600. The timing starts each time the session successfully enters deep hibernation. If not configured, this field may not be returned.
        self.paused_expiration_seconds = paused_expiration_seconds
        # The PolarFS mount configuration, which allows the associated function instance to access specified PolarFS resources.
        self.polar_fs_config = polar_fs_config
        # The qualifier passed when the session is created. If not specified, the default value LATEST is used.
        self.qualifier = qualifier
        # The session affinity type.
        self.session_affinity_type = session_affinity_type
        # The unique identifier of the function session.
        self.session_id = session_id
        # The idle timeout of the session.
        self.session_idle_timeout_in_seconds = session_idle_timeout_in_seconds
        # The status of the session. Valid values: Active: The session is valid. Expired: The session has expired.
        self.session_status = session_status
        # The maximum time-to-live (TTL) of the session.
        self.session_ttlin_seconds = session_ttlin_seconds
        # The retention duration for subsequent user snapshots saved by the session, in seconds. The minimum value is 600. Updating this policy only affects newly created user snapshots and does not modify the expiration time of existing snapshots.
        self.snapshot_expiration_seconds = snapshot_expiration_seconds
        # The traffic access token of the session.
        self.traffic_access_token = traffic_access_token

    def validate(self):
        if self.juice_fs_config:
            self.juice_fs_config.validate()
        if self.nas_config:
            self.nas_config.validate()
        if self.network:
            self.network.validate()
        if self.oss_mount_config:
            self.oss_mount_config.validate()
        if self.polar_fs_config:
            self.polar_fs_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.allow_internet_access is not None:
            result['allowInternetAccess'] = self.allow_internet_access

        if self.auto_pause_file_system_only is not None:
            result['autoPauseFileSystemOnly'] = self.auto_pause_file_system_only

        if self.container_id is not None:
            result['containerId'] = self.container_id

        if self.created_time is not None:
            result['createdTime'] = self.created_time

        if self.disable_session_id_reuse is not None:
            result['disableSessionIdReuse'] = self.disable_session_id_reuse

        if self.enable_auto_pause is not None:
            result['enableAutoPause'] = self.enable_auto_pause

        if self.enable_auto_resume is not None:
            result['enableAutoResume'] = self.enable_auto_resume

        if self.function_name is not None:
            result['functionName'] = self.function_name

        if self.juice_fs_config is not None:
            result['juiceFsConfig'] = self.juice_fs_config.to_map()

        if self.last_modified_time is not None:
            result['lastModifiedTime'] = self.last_modified_time

        if self.nas_config is not None:
            result['nasConfig'] = self.nas_config.to_map()

        if self.network is not None:
            result['network'] = self.network.to_map()

        if self.oss_mount_config is not None:
            result['ossMountConfig'] = self.oss_mount_config.to_map()

        if self.paused_expiration_seconds is not None:
            result['pausedExpirationSeconds'] = self.paused_expiration_seconds

        if self.polar_fs_config is not None:
            result['polarFsConfig'] = self.polar_fs_config.to_map()

        if self.qualifier is not None:
            result['qualifier'] = self.qualifier

        if self.session_affinity_type is not None:
            result['sessionAffinityType'] = self.session_affinity_type

        if self.session_id is not None:
            result['sessionId'] = self.session_id

        if self.session_idle_timeout_in_seconds is not None:
            result['sessionIdleTimeoutInSeconds'] = self.session_idle_timeout_in_seconds

        if self.session_status is not None:
            result['sessionStatus'] = self.session_status

        if self.session_ttlin_seconds is not None:
            result['sessionTTLInSeconds'] = self.session_ttlin_seconds

        if self.snapshot_expiration_seconds is not None:
            result['snapshotExpirationSeconds'] = self.snapshot_expiration_seconds

        if self.traffic_access_token is not None:
            result['trafficAccessToken'] = self.traffic_access_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('allowInternetAccess') is not None:
            self.allow_internet_access = m.get('allowInternetAccess')

        if m.get('autoPauseFileSystemOnly') is not None:
            self.auto_pause_file_system_only = m.get('autoPauseFileSystemOnly')

        if m.get('containerId') is not None:
            self.container_id = m.get('containerId')

        if m.get('createdTime') is not None:
            self.created_time = m.get('createdTime')

        if m.get('disableSessionIdReuse') is not None:
            self.disable_session_id_reuse = m.get('disableSessionIdReuse')

        if m.get('enableAutoPause') is not None:
            self.enable_auto_pause = m.get('enableAutoPause')

        if m.get('enableAutoResume') is not None:
            self.enable_auto_resume = m.get('enableAutoResume')

        if m.get('functionName') is not None:
            self.function_name = m.get('functionName')

        if m.get('juiceFsConfig') is not None:
            temp_model = main_models.JuiceFsConfig()
            self.juice_fs_config = temp_model.from_map(m.get('juiceFsConfig'))

        if m.get('lastModifiedTime') is not None:
            self.last_modified_time = m.get('lastModifiedTime')

        if m.get('nasConfig') is not None:
            temp_model = main_models.NASConfig()
            self.nas_config = temp_model.from_map(m.get('nasConfig'))

        if m.get('network') is not None:
            temp_model = main_models.CreateSessionNetworkConfig()
            self.network = temp_model.from_map(m.get('network'))

        if m.get('ossMountConfig') is not None:
            temp_model = main_models.OSSMountConfig()
            self.oss_mount_config = temp_model.from_map(m.get('ossMountConfig'))

        if m.get('pausedExpirationSeconds') is not None:
            self.paused_expiration_seconds = m.get('pausedExpirationSeconds')

        if m.get('polarFsConfig') is not None:
            temp_model = main_models.PolarFsConfig()
            self.polar_fs_config = temp_model.from_map(m.get('polarFsConfig'))

        if m.get('qualifier') is not None:
            self.qualifier = m.get('qualifier')

        if m.get('sessionAffinityType') is not None:
            self.session_affinity_type = m.get('sessionAffinityType')

        if m.get('sessionId') is not None:
            self.session_id = m.get('sessionId')

        if m.get('sessionIdleTimeoutInSeconds') is not None:
            self.session_idle_timeout_in_seconds = m.get('sessionIdleTimeoutInSeconds')

        if m.get('sessionStatus') is not None:
            self.session_status = m.get('sessionStatus')

        if m.get('sessionTTLInSeconds') is not None:
            self.session_ttlin_seconds = m.get('sessionTTLInSeconds')

        if m.get('snapshotExpirationSeconds') is not None:
            self.snapshot_expiration_seconds = m.get('snapshotExpirationSeconds')

        if m.get('trafficAccessToken') is not None:
            self.traffic_access_token = m.get('trafficAccessToken')

        return self

