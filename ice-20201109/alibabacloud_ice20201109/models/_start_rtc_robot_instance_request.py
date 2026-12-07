# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_ice20201109 import models as main_models
from darabonba.model import DaraModel

class StartRtcRobotInstanceRequest(DaraModel):
    def __init__(
        self,
        auth_token: str = None,
        channel_id: str = None,
        config: main_models.StartRtcRobotInstanceRequestConfig = None,
        robot_id: str = None,
        user_data: str = None,
        user_id: str = None,
    ):
        # The RTC access token, which you must generate by using the RTC AppKey.
        # 
        # This parameter is required.
        self.auth_token = auth_token
        # The RTC channel ID.
        # 
        # This parameter is required.
        self.channel_id = channel_id
        # The advanced call configurations. If specified, these configurations override the default configurations set when the AI agent was created. Otherwise, the default configurations are used.
        self.config = config
        # The AI agent ID.
        # 
        # This parameter is required.
        self.robot_id = robot_id
        # The custom user information.
        self.user_data = user_data
        # The ID of the AI agent in the channel.
        # 
        # This parameter is required.
        self.user_id = user_id

    def validate(self):
        if self.config:
            self.config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auth_token is not None:
            result['AuthToken'] = self.auth_token

        if self.channel_id is not None:
            result['ChannelId'] = self.channel_id

        if self.config is not None:
            result['Config'] = self.config.to_map()

        if self.robot_id is not None:
            result['RobotId'] = self.robot_id

        if self.user_data is not None:
            result['UserData'] = self.user_data

        if self.user_id is not None:
            result['UserId'] = self.user_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AuthToken') is not None:
            self.auth_token = m.get('AuthToken')

        if m.get('ChannelId') is not None:
            self.channel_id = m.get('ChannelId')

        if m.get('Config') is not None:
            temp_model = main_models.StartRtcRobotInstanceRequestConfig()
            self.config = temp_model.from_map(m.get('Config'))

        if m.get('RobotId') is not None:
            self.robot_id = m.get('RobotId')

        if m.get('UserData') is not None:
            self.user_data = m.get('UserData')

        if m.get('UserId') is not None:
            self.user_id = m.get('UserId')

        return self

class StartRtcRobotInstanceRequestConfig(DaraModel):
    def __init__(
        self,
        asr_max_silence: int = None,
        enable_voice_interrupt: bool = None,
        greeting: str = None,
        use_voiceprint: bool = None,
        user_offline_timeout: int = None,
        user_online_timeout: int = None,
        voice_id: str = None,
        voiceprint_id: str = None,
        volume: int = None,
    ):
        # The maximum silence threshold at the end of an Automatic Speech Recognition (ASR) sentence, in milliseconds. When the user stops speaking and the silence duration reaches this threshold, the speech recognition service determines that the current sentence has ended. A smaller value enables faster responses, while a larger value helps preserve pauses within a sentence. This is not the timeout for hanging up due to user unresponsiveness. The default value for standard engines is `400`. The actual behavior may vary based on the specific ASR model and sentence segmentation strategy.
        self.asr_max_silence = asr_max_silence
        # Specifies whether voice interruption is allowed.
        self.enable_voice_interrupt = enable_voice_interrupt
        # The greeting message, which is the first sentence the AI agent proactively speaks after the user joins the call.
        self.greeting = greeting
        # Specifies whether to enable voiceprint recognition and primary speaker identification to help distinguish the primary speaker from other speakers and reduce interference from non-primary speakers. Valid values:
        # - true: Enabled.
        # - false: Disabled.
        # Default value: false. The effectiveness depends on the voiceprint registration status and the recognition results of the engine. This parameter does not act as an authentication switch.
        self.use_voiceprint = use_voiceprint
        # The tolerance duration after a remote user leaves the call, in seconds. If the user does not reconnect within this duration, the agent instance automatically stops. This parameter can be used to tolerate brief disconnections. The default value for standard engines is `5`.
        self.user_offline_timeout = user_offline_timeout
        # The timeout duration for waiting for the remote user to be ready after the agent successfully joins the call, in seconds. If the user does not become ready within this duration, the instance automatically stops. The default value for standard engines is `60`. This applies only to the initial wait for the user to be ready and does not represent the maximum duration of the entire call.
        self.user_online_timeout = user_online_timeout
        # The voice ID.
        self.voice_id = voice_id
        # The voiceprint profile identifier, used to locate voiceprint storage within the same account and support subsequent read or update operations. This parameter is typically used with `UseVoiceprint=true`. It is not a text-to-speech (TTS) voice ID or voiceprint vector content. There is no fixed default ID. Use a stable business identifier that does not contain sensitive plaintext information.
        self.voiceprint_id = voiceprint_id
        # The audio volume parameter for the audio published by the agent to the RTC channel. This parameter adjusts the volume of the agent\"s voice heard by remote users. It does not control the microphone capture volume or the device system volume. The default value for the RTC transmission node is `100`, but the actual value depends on the workflow configuration. Use `100` as the recommended example value. Do not interpret `0` as the default value.
        self.volume = volume

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.asr_max_silence is not None:
            result['AsrMaxSilence'] = self.asr_max_silence

        if self.enable_voice_interrupt is not None:
            result['EnableVoiceInterrupt'] = self.enable_voice_interrupt

        if self.greeting is not None:
            result['Greeting'] = self.greeting

        if self.use_voiceprint is not None:
            result['UseVoiceprint'] = self.use_voiceprint

        if self.user_offline_timeout is not None:
            result['UserOfflineTimeout'] = self.user_offline_timeout

        if self.user_online_timeout is not None:
            result['UserOnlineTimeout'] = self.user_online_timeout

        if self.voice_id is not None:
            result['VoiceId'] = self.voice_id

        if self.voiceprint_id is not None:
            result['VoiceprintId'] = self.voiceprint_id

        if self.volume is not None:
            result['Volume'] = self.volume

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AsrMaxSilence') is not None:
            self.asr_max_silence = m.get('AsrMaxSilence')

        if m.get('EnableVoiceInterrupt') is not None:
            self.enable_voice_interrupt = m.get('EnableVoiceInterrupt')

        if m.get('Greeting') is not None:
            self.greeting = m.get('Greeting')

        if m.get('UseVoiceprint') is not None:
            self.use_voiceprint = m.get('UseVoiceprint')

        if m.get('UserOfflineTimeout') is not None:
            self.user_offline_timeout = m.get('UserOfflineTimeout')

        if m.get('UserOnlineTimeout') is not None:
            self.user_online_timeout = m.get('UserOnlineTimeout')

        if m.get('VoiceId') is not None:
            self.voice_id = m.get('VoiceId')

        if m.get('VoiceprintId') is not None:
            self.voiceprint_id = m.get('VoiceprintId')

        if m.get('Volume') is not None:
            self.volume = m.get('Volume')

        return self

