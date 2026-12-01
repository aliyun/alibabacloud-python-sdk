# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SetNotifyConfigRequest(DaraModel):
    def __init__(
        self,
        aiagent_id: str = None,
        audio_oss_path: str = None,
        callback_url: str = None,
        enable_audio_recording: bool = None,
        enable_notify: bool = None,
        event_types: str = None,
        token: str = None,
    ):
        # The agent ID.
        # 
        # This parameter is required.
        self.aiagent_id = aiagent_id
        # Required when custom OSS recording is enabled. The Object Storage Service (OSS) output directory prefix for sentence-level audio recording, in the format of `oss://<bucket>/<prefix>/`. The service automatically generates the recording directory and WAV file names under this prefix. This is not the path to a specific final WAV file, nor is it an HTTPS download URL.
        self.audio_oss_path = audio_oss_path
        # The URL for receiving callback notifications. By default, this parameter is not specified.
        self.callback_url = callback_url
        # Specifies whether to enable user OSS output for sentence-level audio recording. Valid values:
        # - true: Enabled.
        # - false: Disabled.
        # When this feature is enabled, you must also enable notifications, configure a callback URL, specify a valid OSS directory, and subscribe to the corresponding recording events.
        self.enable_audio_recording = enable_audio_recording
        # Specifies whether to enable or disable event callbacks.
        # 
        # This parameter is required.
        self.enable_notify = enable_notify
        # The event types. If you do not specify this parameter, all event types are selected. Valid values:
        # - agent_start: The agent is ready.
        # - agent_stop: The agent is stopped.
        # - error: A task error occurs.
        # - session_start: The session is ready.
        self.event_types = event_types
        # The authentication token for callbacks. This token is included in the Authorization header of the callback request. By default, this parameter is not specified.
        self.token = token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.aiagent_id is not None:
            result['AIAgentId'] = self.aiagent_id

        if self.audio_oss_path is not None:
            result['AudioOssPath'] = self.audio_oss_path

        if self.callback_url is not None:
            result['CallbackUrl'] = self.callback_url

        if self.enable_audio_recording is not None:
            result['EnableAudioRecording'] = self.enable_audio_recording

        if self.enable_notify is not None:
            result['EnableNotify'] = self.enable_notify

        if self.event_types is not None:
            result['EventTypes'] = self.event_types

        if self.token is not None:
            result['Token'] = self.token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AIAgentId') is not None:
            self.aiagent_id = m.get('AIAgentId')

        if m.get('AudioOssPath') is not None:
            self.audio_oss_path = m.get('AudioOssPath')

        if m.get('CallbackUrl') is not None:
            self.callback_url = m.get('CallbackUrl')

        if m.get('EnableAudioRecording') is not None:
            self.enable_audio_recording = m.get('EnableAudioRecording')

        if m.get('EnableNotify') is not None:
            self.enable_notify = m.get('EnableNotify')

        if m.get('EventTypes') is not None:
            self.event_types = m.get('EventTypes')

        if m.get('Token') is not None:
            self.token = m.get('Token')

        return self

