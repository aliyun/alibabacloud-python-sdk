# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeNotifyConfigResponseBody(DaraModel):
    def __init__(
        self,
        audio_oss_path: str = None,
        callback_url: str = None,
        enable_audio_recording: bool = None,
        enable_notify: bool = None,
        event_types: str = None,
        request_id: str = None,
        token: str = None,
    ):
        # The OSS output directory prefix for sentence-level audio recording, in the format of `oss://<bucket>/<prefix>/`. This field is required when custom OSS recording is enabled. The service automatically generates the recording directory and WAV file names under this prefix. This is not the path to a specific final WAV file, nor is it an HTTPS download URL.
        self.audio_oss_path = audio_oss_path
        # The URL used to receive callback notifications.
        self.callback_url = callback_url
        # Indicates whether to enable the user OSS output for sentence-level audio recording. Valid values:
        # - true: Enabled.
        # - false: Disabled.
        # When this feature is enabled, you must also enable notifications, configure a callback URL, specify a valid OSS directory, and subscribe to the corresponding recording events.
        self.enable_audio_recording = enable_audio_recording
        # Indicates whether notifications are enabled.
        self.enable_notify = enable_notify
        # The event types. If not specified, all event types are selected. Valid values:
        # - agent_start: The agent is ready.
        # - agent_stop: The agent is stopped.
        # - error: A task error occurred.
        self.event_types = event_types
        # The ID of the request.
        self.request_id = request_id
        # The authentication token for callbacks. This token is included in the Authorization header of the callback request.
        self.token = token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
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

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.token is not None:
            result['Token'] = self.token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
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

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Token') is not None:
            self.token = m.get('Token')

        return self

