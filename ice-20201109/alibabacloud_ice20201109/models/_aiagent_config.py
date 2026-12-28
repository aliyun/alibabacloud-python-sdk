# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ice20201109 import models as main_models
from darabonba.model import DaraModel

class AIAgentConfig(DaraModel):
    def __init__(
        self,
        ambient_sound_config: main_models.AIAgentConfigAmbientSoundConfig = None,
        asr_config: main_models.AIAgentConfigAsrConfig = None,
        auto_speech_config: main_models.AIAgentConfigAutoSpeechConfig = None,
        avatar_config: main_models.AIAgentConfigAvatarConfig = None,
        avatar_url: str = None,
        avatar_url_type: str = None,
        back_channeling_config: List[main_models.AIAgentConfigBackChannelingConfig] = None,
        back_channeling_configs: List[main_models.AIAgentConfigBackChannelingConfigs] = None,
        enable_intelligent_segment: bool = None,
        enable_push_to_talk: bool = None,
        experimental_config: str = None,
        graceful_shutdown: bool = None,
        greeting: str = None,
        interrupt_config: main_models.AIAgentConfigInterruptConfig = None,
        llm_config: main_models.AIAgentConfigLlmConfig = None,
        max_idle_time: int = None,
        transfer_call_config: main_models.AIAgentConfigTransferCallConfig = None,
        tts_config: main_models.AIAgentConfigTtsConfig = None,
        turn_detection_config: main_models.AIAgentConfigTurnDetectionConfig = None,
        user_offline_timeout: int = None,
        user_online_timeout: int = None,
        vcr_config: main_models.AIAgentConfigVcrConfig = None,
        voiceprint_config: main_models.AIAgentConfigVoiceprintConfig = None,
        volume: int = None,
        wake_up_query: str = None,
        workflow_override_params: str = None,
    ):
        # The ambient sound configuration for calls.
        self.ambient_sound_config = ambient_sound_config
        # The automatic speech recognition (ASR) configuration.
        self.asr_config = asr_config
        # The automatic speech configuration module for the agent, including LLM wait prompts and user idle inquiries.
        self.auto_speech_config = auto_speech_config
        # The digital human configuration. This configuration takes effect only when the workflow contains a digital human node.
        self.avatar_config = avatar_config
        # The avatar URL of the agent for voice calls. Default value: none.
        self.avatar_url = avatar_url
        # The type of the agent avatar URL. Default value: none.
        self.avatar_url_type = avatar_url_type
        # **[Deprecated]** Use BackChannelingConfigs instead.
        self.back_channeling_config = back_channeling_config
        # The backchanneling feature configuration module. When enabled, the system randomly broadcasts short backchanneling phrases at specific trigger points.
        self.back_channeling_configs = back_channeling_configs
        # Specifies whether to enable intelligent segmentation. When enabled, the segmented sentences spoken by the user are intelligently merged into a single sentence. Default value: true.
        self.enable_intelligent_segment = enable_intelligent_segment
        # Specifies whether to enable the push-to-talk mode. Default value: false.
        self.enable_push_to_talk = enable_push_to_talk
        # The experimental feature parameters. Contact technical support for assistance.
        self.experimental_config = experimental_config
        # Specifies whether to enable graceful shutdown. Default value: false.
        # Graceful shutdown: When the agent is stopped, it finishes speaking the current sentence before stopping. The maximum speaking time is 10 seconds.
        self.graceful_shutdown = graceful_shutdown
        # The greeting message. Changes take effect in the next session. Default value: none.
        self.greeting = greeting
        # The voice interruption policy configuration.
        self.interrupt_config = interrupt_config
        # The large language model (LLM) configuration.
        self.llm_config = llm_config
        # The maximum idle time without interaction with the agent. The agent goes offline when this time expires. Unit: seconds. Default value: 600.
        self.max_idle_time = max_idle_time
        # The RTC call transfer configuration. When you call ForwardAIAgentCall to transfer an RTC call (CallMode=0) to a regular phone number, this configuration specifies the route and caller number. Transfer is available only if CallerNumber is configured. If CallerNumber is not configured, calling the transfer API returns a 400 error. This configuration is read only once when the instance starts. Modifications during a call do not take effect. This configuration does not apply to inbound or outbound call transfers. Use InboundCallConfig and OutboundCallConfig for inbound and outbound calls.
        self.transfer_call_config = transfer_call_config
        # The speech synthesis configuration.
        self.tts_config = tts_config
        # The conversation turn detection configuration.
        self.turn_detection_config = turn_detection_config
        # The timeout period for the agent to close the task after the user leaves the session. Unit: seconds. Default value: 5.
        self.user_offline_timeout = user_offline_timeout
        # The timeout period for the agent to close the task if the user does not join the session. Unit: seconds. Default value: 60.
        self.user_online_timeout = user_online_timeout
        # The video content recognition configuration. It supports callbacks to the client for content recognized by algorithms in the video.
        self.vcr_config = vcr_config
        # The voiceprint configuration.
        self.voiceprint_config = voiceprint_config
        # The volume of the agent\"s voice.
        # - If left empty: The adaptive volume mode recommended by Alibaba Cloud is used by default.
        # - If specified: The valid range is 0 to 400. The output volume equals the voice output volume in the workflow multiplied by volume/100. Examples:
        # 1. If volume is set to 0, the output volume is 0.
        # 2. If volume is set to 100, the output volume is the original volume.
        # 3. If volume is set to 200, the output volume is twice the original volume.
        self.volume = volume
        # The instruction from the user before the call starts. The agent responds to this instruction immediately after the call starts.
        self.wake_up_query = wake_up_query
        # The workflow override parameters. Default value: none.
        self.workflow_override_params = workflow_override_params

    def validate(self):
        if self.ambient_sound_config:
            self.ambient_sound_config.validate()
        if self.asr_config:
            self.asr_config.validate()
        if self.auto_speech_config:
            self.auto_speech_config.validate()
        if self.avatar_config:
            self.avatar_config.validate()
        if self.back_channeling_config:
            for v1 in self.back_channeling_config:
                 if v1:
                    v1.validate()
        if self.back_channeling_configs:
            for v1 in self.back_channeling_configs:
                 if v1:
                    v1.validate()
        if self.interrupt_config:
            self.interrupt_config.validate()
        if self.llm_config:
            self.llm_config.validate()
        if self.transfer_call_config:
            self.transfer_call_config.validate()
        if self.tts_config:
            self.tts_config.validate()
        if self.turn_detection_config:
            self.turn_detection_config.validate()
        if self.vcr_config:
            self.vcr_config.validate()
        if self.voiceprint_config:
            self.voiceprint_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ambient_sound_config is not None:
            result['AmbientSoundConfig'] = self.ambient_sound_config.to_map()

        if self.asr_config is not None:
            result['AsrConfig'] = self.asr_config.to_map()

        if self.auto_speech_config is not None:
            result['AutoSpeechConfig'] = self.auto_speech_config.to_map()

        if self.avatar_config is not None:
            result['AvatarConfig'] = self.avatar_config.to_map()

        if self.avatar_url is not None:
            result['AvatarUrl'] = self.avatar_url

        if self.avatar_url_type is not None:
            result['AvatarUrlType'] = self.avatar_url_type

        result['BackChannelingConfig'] = []
        if self.back_channeling_config is not None:
            for k1 in self.back_channeling_config:
                result['BackChannelingConfig'].append(k1.to_map() if k1 else None)

        result['BackChannelingConfigs'] = []
        if self.back_channeling_configs is not None:
            for k1 in self.back_channeling_configs:
                result['BackChannelingConfigs'].append(k1.to_map() if k1 else None)

        if self.enable_intelligent_segment is not None:
            result['EnableIntelligentSegment'] = self.enable_intelligent_segment

        if self.enable_push_to_talk is not None:
            result['EnablePushToTalk'] = self.enable_push_to_talk

        if self.experimental_config is not None:
            result['ExperimentalConfig'] = self.experimental_config

        if self.graceful_shutdown is not None:
            result['GracefulShutdown'] = self.graceful_shutdown

        if self.greeting is not None:
            result['Greeting'] = self.greeting

        if self.interrupt_config is not None:
            result['InterruptConfig'] = self.interrupt_config.to_map()

        if self.llm_config is not None:
            result['LlmConfig'] = self.llm_config.to_map()

        if self.max_idle_time is not None:
            result['MaxIdleTime'] = self.max_idle_time

        if self.transfer_call_config is not None:
            result['TransferCallConfig'] = self.transfer_call_config.to_map()

        if self.tts_config is not None:
            result['TtsConfig'] = self.tts_config.to_map()

        if self.turn_detection_config is not None:
            result['TurnDetectionConfig'] = self.turn_detection_config.to_map()

        if self.user_offline_timeout is not None:
            result['UserOfflineTimeout'] = self.user_offline_timeout

        if self.user_online_timeout is not None:
            result['UserOnlineTimeout'] = self.user_online_timeout

        if self.vcr_config is not None:
            result['VcrConfig'] = self.vcr_config.to_map()

        if self.voiceprint_config is not None:
            result['VoiceprintConfig'] = self.voiceprint_config.to_map()

        if self.volume is not None:
            result['Volume'] = self.volume

        if self.wake_up_query is not None:
            result['WakeUpQuery'] = self.wake_up_query

        if self.workflow_override_params is not None:
            result['WorkflowOverrideParams'] = self.workflow_override_params

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AmbientSoundConfig') is not None:
            temp_model = main_models.AIAgentConfigAmbientSoundConfig()
            self.ambient_sound_config = temp_model.from_map(m.get('AmbientSoundConfig'))

        if m.get('AsrConfig') is not None:
            temp_model = main_models.AIAgentConfigAsrConfig()
            self.asr_config = temp_model.from_map(m.get('AsrConfig'))

        if m.get('AutoSpeechConfig') is not None:
            temp_model = main_models.AIAgentConfigAutoSpeechConfig()
            self.auto_speech_config = temp_model.from_map(m.get('AutoSpeechConfig'))

        if m.get('AvatarConfig') is not None:
            temp_model = main_models.AIAgentConfigAvatarConfig()
            self.avatar_config = temp_model.from_map(m.get('AvatarConfig'))

        if m.get('AvatarUrl') is not None:
            self.avatar_url = m.get('AvatarUrl')

        if m.get('AvatarUrlType') is not None:
            self.avatar_url_type = m.get('AvatarUrlType')

        self.back_channeling_config = []
        if m.get('BackChannelingConfig') is not None:
            for k1 in m.get('BackChannelingConfig'):
                temp_model = main_models.AIAgentConfigBackChannelingConfig()
                self.back_channeling_config.append(temp_model.from_map(k1))

        self.back_channeling_configs = []
        if m.get('BackChannelingConfigs') is not None:
            for k1 in m.get('BackChannelingConfigs'):
                temp_model = main_models.AIAgentConfigBackChannelingConfigs()
                self.back_channeling_configs.append(temp_model.from_map(k1))

        if m.get('EnableIntelligentSegment') is not None:
            self.enable_intelligent_segment = m.get('EnableIntelligentSegment')

        if m.get('EnablePushToTalk') is not None:
            self.enable_push_to_talk = m.get('EnablePushToTalk')

        if m.get('ExperimentalConfig') is not None:
            self.experimental_config = m.get('ExperimentalConfig')

        if m.get('GracefulShutdown') is not None:
            self.graceful_shutdown = m.get('GracefulShutdown')

        if m.get('Greeting') is not None:
            self.greeting = m.get('Greeting')

        if m.get('InterruptConfig') is not None:
            temp_model = main_models.AIAgentConfigInterruptConfig()
            self.interrupt_config = temp_model.from_map(m.get('InterruptConfig'))

        if m.get('LlmConfig') is not None:
            temp_model = main_models.AIAgentConfigLlmConfig()
            self.llm_config = temp_model.from_map(m.get('LlmConfig'))

        if m.get('MaxIdleTime') is not None:
            self.max_idle_time = m.get('MaxIdleTime')

        if m.get('TransferCallConfig') is not None:
            temp_model = main_models.AIAgentConfigTransferCallConfig()
            self.transfer_call_config = temp_model.from_map(m.get('TransferCallConfig'))

        if m.get('TtsConfig') is not None:
            temp_model = main_models.AIAgentConfigTtsConfig()
            self.tts_config = temp_model.from_map(m.get('TtsConfig'))

        if m.get('TurnDetectionConfig') is not None:
            temp_model = main_models.AIAgentConfigTurnDetectionConfig()
            self.turn_detection_config = temp_model.from_map(m.get('TurnDetectionConfig'))

        if m.get('UserOfflineTimeout') is not None:
            self.user_offline_timeout = m.get('UserOfflineTimeout')

        if m.get('UserOnlineTimeout') is not None:
            self.user_online_timeout = m.get('UserOnlineTimeout')

        if m.get('VcrConfig') is not None:
            temp_model = main_models.AIAgentConfigVcrConfig()
            self.vcr_config = temp_model.from_map(m.get('VcrConfig'))

        if m.get('VoiceprintConfig') is not None:
            temp_model = main_models.AIAgentConfigVoiceprintConfig()
            self.voiceprint_config = temp_model.from_map(m.get('VoiceprintConfig'))

        if m.get('Volume') is not None:
            self.volume = m.get('Volume')

        if m.get('WakeUpQuery') is not None:
            self.wake_up_query = m.get('WakeUpQuery')

        if m.get('WorkflowOverrideParams') is not None:
            self.workflow_override_params = m.get('WorkflowOverrideParams')

        return self

class AIAgentConfigVoiceprintConfig(DaraModel):
    def __init__(
        self,
        registration_mode: str = None,
        use_voiceprint: bool = None,
        voiceprint_id: str = None,
    ):
        # The voiceprint registration mode. Default value: Explicit. Valid values:
        #   | Value | Description |
        #   |-------|-------------|
        #   | Explicit | Explicit registration mode. The user must upload audio through the voiceprint registration API in advance to complete the registration. |
        #   | Implicit | Implicit registration mode. The user\"s voice is automatically collected during the conversation to generate voiceprint features. |
        self.registration_mode = registration_mode
        # Specifies whether to use voiceprint recognition. Default value: false. When voiceprint recognition is enabled, a valid voiceprint ID must be passed.
        self.use_voiceprint = use_voiceprint
        # The unique identity ID for voiceprint recognition. Default value: empty. The passed voiceprint ID must have been registered through the voiceprint registration API. For the API documentation, refer to [Register voiceprint](https://help.aliyun.com/document_detail/2964738.html).
        self.voiceprint_id = voiceprint_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.registration_mode is not None:
            result['RegistrationMode'] = self.registration_mode

        if self.use_voiceprint is not None:
            result['UseVoiceprint'] = self.use_voiceprint

        if self.voiceprint_id is not None:
            result['VoiceprintId'] = self.voiceprint_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RegistrationMode') is not None:
            self.registration_mode = m.get('RegistrationMode')

        if m.get('UseVoiceprint') is not None:
            self.use_voiceprint = m.get('UseVoiceprint')

        if m.get('VoiceprintId') is not None:
            self.voiceprint_id = m.get('VoiceprintId')

        return self

class AIAgentConfigVcrConfig(DaraModel):
    def __init__(
        self,
        equipment: main_models.AIAgentConfigVcrConfigEquipment = None,
        head_motion: main_models.AIAgentConfigVcrConfigHeadMotion = None,
        invalid_frame_motion: main_models.AIAgentConfigVcrConfigInvalidFrameMotion = None,
        look_away: main_models.AIAgentConfigVcrConfigLookAway = None,
        people_count: main_models.AIAgentConfigVcrConfigPeopleCount = None,
        still_frame_motion: main_models.AIAgentConfigVcrConfigStillFrameMotion = None,
    ):
        # The device recognition configuration.
        self.equipment = equipment
        # The head motion recognition configuration.
        self.head_motion = head_motion
        # The parameter settings for invalid frame detection.
        self.invalid_frame_motion = invalid_frame_motion
        # The look-away detection configuration.
        self.look_away = look_away
        # The people counting feature configuration.
        self.people_count = people_count
        # The still frame detection configuration.
        self.still_frame_motion = still_frame_motion

    def validate(self):
        if self.equipment:
            self.equipment.validate()
        if self.head_motion:
            self.head_motion.validate()
        if self.invalid_frame_motion:
            self.invalid_frame_motion.validate()
        if self.look_away:
            self.look_away.validate()
        if self.people_count:
            self.people_count.validate()
        if self.still_frame_motion:
            self.still_frame_motion.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.equipment is not None:
            result['Equipment'] = self.equipment.to_map()

        if self.head_motion is not None:
            result['HeadMotion'] = self.head_motion.to_map()

        if self.invalid_frame_motion is not None:
            result['InvalidFrameMotion'] = self.invalid_frame_motion.to_map()

        if self.look_away is not None:
            result['LookAway'] = self.look_away.to_map()

        if self.people_count is not None:
            result['PeopleCount'] = self.people_count.to_map()

        if self.still_frame_motion is not None:
            result['StillFrameMotion'] = self.still_frame_motion.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Equipment') is not None:
            temp_model = main_models.AIAgentConfigVcrConfigEquipment()
            self.equipment = temp_model.from_map(m.get('Equipment'))

        if m.get('HeadMotion') is not None:
            temp_model = main_models.AIAgentConfigVcrConfigHeadMotion()
            self.head_motion = temp_model.from_map(m.get('HeadMotion'))

        if m.get('InvalidFrameMotion') is not None:
            temp_model = main_models.AIAgentConfigVcrConfigInvalidFrameMotion()
            self.invalid_frame_motion = temp_model.from_map(m.get('InvalidFrameMotion'))

        if m.get('LookAway') is not None:
            temp_model = main_models.AIAgentConfigVcrConfigLookAway()
            self.look_away = temp_model.from_map(m.get('LookAway'))

        if m.get('PeopleCount') is not None:
            temp_model = main_models.AIAgentConfigVcrConfigPeopleCount()
            self.people_count = temp_model.from_map(m.get('PeopleCount'))

        if m.get('StillFrameMotion') is not None:
            temp_model = main_models.AIAgentConfigVcrConfigStillFrameMotion()
            self.still_frame_motion = temp_model.from_map(m.get('StillFrameMotion'))

        return self

class AIAgentConfigVcrConfigStillFrameMotion(DaraModel):
    def __init__(
        self,
        callback_delay: int = None,
        enabled: bool = None,
    ):
        # The delay for still frame detection notifications. If set, the notification is triggered after a still frame persists for the specified duration. Unit: milliseconds. Default value: null. If left empty, the console configuration is used during the call. Valid values: 200 to 5000.
        self.callback_delay = callback_delay
        # Specifies whether to enable still frame detection. Default value: false.
        self.enabled = enabled

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.callback_delay is not None:
            result['CallbackDelay'] = self.callback_delay

        if self.enabled is not None:
            result['Enabled'] = self.enabled

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CallbackDelay') is not None:
            self.callback_delay = m.get('CallbackDelay')

        if m.get('Enabled') is not None:
            self.enabled = m.get('Enabled')

        return self

class AIAgentConfigVcrConfigPeopleCount(DaraModel):
    def __init__(
        self,
        enabled: bool = None,
    ):
        # Specifies whether to enable the feature. Default value: false.
        self.enabled = enabled

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enabled is not None:
            result['Enabled'] = self.enabled

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Enabled') is not None:
            self.enabled = m.get('Enabled')

        return self

class AIAgentConfigVcrConfigLookAway(DaraModel):
    def __init__(
        self,
        enabled: bool = None,
    ):
        # Specifies whether to enable look-away detection. Default value: false.
        self.enabled = enabled

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enabled is not None:
            result['Enabled'] = self.enabled

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Enabled') is not None:
            self.enabled = m.get('Enabled')

        return self

class AIAgentConfigVcrConfigInvalidFrameMotion(DaraModel):
    def __init__(
        self,
        callback_delay: int = None,
        enabled: bool = None,
    ):
        # The delay for invalid frame detection notifications. If set, the notification is triggered after an invalid frame persists for the specified duration. Unit: milliseconds. Default value: null. If left empty, the console configuration is used during the call. Valid values: 200 to 5000.
        self.callback_delay = callback_delay
        # Specifies whether to enable invalid frame detection.
        self.enabled = enabled

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.callback_delay is not None:
            result['CallbackDelay'] = self.callback_delay

        if self.enabled is not None:
            result['Enabled'] = self.enabled

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CallbackDelay') is not None:
            self.callback_delay = m.get('CallbackDelay')

        if m.get('Enabled') is not None:
            self.enabled = m.get('Enabled')

        return self

class AIAgentConfigVcrConfigHeadMotion(DaraModel):
    def __init__(
        self,
        enabled: bool = None,
    ):
        # Specifies whether to enable head motion recognition. Default value: false.
        self.enabled = enabled

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enabled is not None:
            result['Enabled'] = self.enabled

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Enabled') is not None:
            self.enabled = m.get('Enabled')

        return self

class AIAgentConfigVcrConfigEquipment(DaraModel):
    def __init__(
        self,
        enabled: bool = None,
    ):
        # Specifies whether to enable prohibited device detection. Default value: false.
        self.enabled = enabled

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enabled is not None:
            result['Enabled'] = self.enabled

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Enabled') is not None:
            self.enabled = m.get('Enabled')

        return self

class AIAgentConfigTurnDetectionConfig(DaraModel):
    def __init__(
        self,
        eagerness: str = None,
        mode: str = None,
        semantic_wait_duration: int = None,
        turn_end_words: List[str] = None,
    ):
        # The eagerness level. This parameter takes effect only in Semantic mode. It controls the speed at which the AI starts responding after detecting a pause. Valid values:
        # - "Low": Patient waiting. The maximum waiting time is 6 seconds, which reduces the risk of being interrupted.
        # - "Medium": Balanced waiting. The maximum waiting time is 4 seconds, which is suitable for most scenarios.
        # - "High": Fast response. The maximum waiting time is 2 seconds, which improves speed but may increase the risk of false cuts.
        # Default value: empty.
        self.eagerness = eagerness
        # The turn detection mode. Valid values:
        # - Normal (default): Normal mode. AI is not used to determine semantics.
        # - Semantic: Semantic mode. AI is used to determine whether the user has finished speaking based on the context semantics.
        self.mode = mode
        # The pause determination time in AI mode. Unit: milliseconds. Default value: -1. Valid values:
        # - -1: AI automatically determines the appropriate waiting time.
        # - 0 to 10000: A custom waiting time. Set this value to 0 to 1500 milliseconds.
        # > This parameter is invalid in normal mode.
        self.semantic_wait_duration = semantic_wait_duration
        # The list of keywords used to determine the end of a user\"s turn.
        self.turn_end_words = turn_end_words

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.eagerness is not None:
            result['Eagerness'] = self.eagerness

        if self.mode is not None:
            result['Mode'] = self.mode

        if self.semantic_wait_duration is not None:
            result['SemanticWaitDuration'] = self.semantic_wait_duration

        if self.turn_end_words is not None:
            result['TurnEndWords'] = self.turn_end_words

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Eagerness') is not None:
            self.eagerness = m.get('Eagerness')

        if m.get('Mode') is not None:
            self.mode = m.get('Mode')

        if m.get('SemanticWaitDuration') is not None:
            self.semantic_wait_duration = m.get('SemanticWaitDuration')

        if m.get('TurnEndWords') is not None:
            self.turn_end_words = m.get('TurnEndWords')

        return self

class AIAgentConfigTtsConfig(DaraModel):
    def __init__(
        self,
        emotion: str = None,
        hot_fix: str = None,
        instruction: str = None,
        language_id: str = None,
        model_id: str = None,
        pronunciation_rules: List[main_models.AIAgentConfigTtsConfigPronunciationRules] = None,
        speech_rate: float = None,
        voice_id: str = None,
        voice_id_list: List[str] = None,
    ):
        # The emotion. Currently, only minimax is supported. minimax supports the following 7 emotions:
        # - happy: Happy
        # - sad: Sad
        # - angry: Angry
        # - fearful: Fearful
        # - disgusted: Disgusted
        # - surprised: Surprised
        # - calm: Neutral
        self.emotion = emotion
        # The TTS pronunciation correction and text replacement.
        self.hot_fix = hot_fix
        # The TTS natural language instruction control.
        self.instruction = instruction
        # The language ID. Currently, only minimax is supported. Default value: empty. This parameter enhances the recognition capability for specified minor languages and dialects. Setting this parameter can improve the voice performance in specified minor language or dialect scenarios. If the minor language type is not clear, you can set this parameter to "auto", and the model will automatically determine the minor language type. Valid values:
        # <details>
        # <summary>Supported languages</summary>
        # - Chinese: Chinese
        # - Chinese,Yue: Cantonese
        # - English: English
        # - Arabic: Arabic
        # - Russian: Russian
        # - Spanish: Spanish
        # - French: French
        # - Portuguese: Portuguese
        # - German: German
        # - Turkish: Turkish
        # - Dutch: Dutch
        # - Ukrainian: Ukrainian
        # - Vietnamese: Vietnamese
        # - Indonesian: Indonesian
        # - Japanese: Japanese
        # - Italian: Italian
        # - Korean: Korean
        # - Thai: Thai
        # - Polish: Polish
        # - Romanian: Romanian
        # - Greek: Greek
        # - Czech: Czech
        # - Finnish: Finnish
        # - Hindi: Hindi
        # - auto: Automatic detection
        # </details>
        self.language_id = language_id
        # The model ID. Currently, only minimax is supported. Valid values:
        # speech-01-turbo and speech-02-turbo.
        self.model_id = model_id
        # The TTS pronunciation rules. The array length cannot exceed 20. The rules are executed in sequence.
        self.pronunciation_rules = pronunciation_rules
        # The speech rate. This parameter is supported on all platforms.
        # For cosyvoice, the default value is 1.0, and the valid range is 0.5 to 2.0.
        # For minimax, the default value is 1.0, and the valid range is 0.5 to 2.0.
        self.speech_rate = speech_rate
        # The voice ID. Changes take effect in the next sentence. If not specified, the voice ID configured in the agent template is used. This parameter applies only to preset TTS. The input length cannot exceed 64 characters. For valid values, refer to [Intelligent speech effect examples](https://help.aliyun.com/document_detail/449563.html).
        self.voice_id = voice_id
        # The list of available voices.
        self.voice_id_list = voice_id_list

    def validate(self):
        if self.pronunciation_rules:
            for v1 in self.pronunciation_rules:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.emotion is not None:
            result['Emotion'] = self.emotion

        if self.hot_fix is not None:
            result['HotFix'] = self.hot_fix

        if self.instruction is not None:
            result['Instruction'] = self.instruction

        if self.language_id is not None:
            result['LanguageId'] = self.language_id

        if self.model_id is not None:
            result['ModelId'] = self.model_id

        result['PronunciationRules'] = []
        if self.pronunciation_rules is not None:
            for k1 in self.pronunciation_rules:
                result['PronunciationRules'].append(k1.to_map() if k1 else None)

        if self.speech_rate is not None:
            result['SpeechRate'] = self.speech_rate

        if self.voice_id is not None:
            result['VoiceId'] = self.voice_id

        if self.voice_id_list is not None:
            result['VoiceIdList'] = self.voice_id_list

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Emotion') is not None:
            self.emotion = m.get('Emotion')

        if m.get('HotFix') is not None:
            self.hot_fix = m.get('HotFix')

        if m.get('Instruction') is not None:
            self.instruction = m.get('Instruction')

        if m.get('LanguageId') is not None:
            self.language_id = m.get('LanguageId')

        if m.get('ModelId') is not None:
            self.model_id = m.get('ModelId')

        self.pronunciation_rules = []
        if m.get('PronunciationRules') is not None:
            for k1 in m.get('PronunciationRules'):
                temp_model = main_models.AIAgentConfigTtsConfigPronunciationRules()
                self.pronunciation_rules.append(temp_model.from_map(k1))

        if m.get('SpeechRate') is not None:
            self.speech_rate = m.get('SpeechRate')

        if m.get('VoiceId') is not None:
            self.voice_id = m.get('VoiceId')

        if m.get('VoiceIdList') is not None:
            self.voice_id_list = m.get('VoiceIdList')

        return self

class AIAgentConfigTtsConfigPronunciationRules(DaraModel):
    def __init__(
        self,
        pronunciation: str = None,
        type: str = None,
        word: str = None,
    ):
        # The target pronunciation. The length must be less than 10 characters. The pronunciation must consist of Chinese characters and cannot contain spaces.
        self.pronunciation = pronunciation
        # The specific pronunciation rule type. Valid values:
        # - replacement: Directly replaces the word with the pronunciation.
        self.type = type
        # The word to be replaced. The length must be less than 10 characters. The word must consist of Chinese characters and cannot contain spaces.
        self.word = word

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.pronunciation is not None:
            result['Pronunciation'] = self.pronunciation

        if self.type is not None:
            result['Type'] = self.type

        if self.word is not None:
            result['Word'] = self.word

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Pronunciation') is not None:
            self.pronunciation = m.get('Pronunciation')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('Word') is not None:
            self.word = m.get('Word')

        return self

class AIAgentConfigTransferCallConfig(DaraModel):
    def __init__(
        self,
        called_number: str = None,
        caller_number: str = None,
        forward_transcription_enabled: bool = None,
        sip_domain: str = None,
        type: int = None,
    ):
        # The default transfer number. This is a backup number. You must still explicitly specify the called number when initiating a call transfer.
        self.called_number = called_number
        # The caller number used for call transfers. Configuring this field enables the RTC call transfer capability. If this field is not configured, the behavior remains unchanged.
        self.caller_number = caller_number
        # Specifies whether to perform real-time speech recognition for both parties (the RTC user and the transferred phone user) after the transfer is connected. If enabled, the recognition results are pushed to the client as subtitles through the RTC message channel and written to the call record. Valid values:
        # * true (default): Enabled.
        # * false: Disabled. Subtitles and call records are not generated during the transfer.
        self.forward_transcription_enabled = forward_transcription_enabled
        # The custom SIP egress gateway address. This parameter is required only when Type is set to 1.
        self.sip_domain = sip_domain
        # Valid values:
        # * 0 (default): Alibaba Cloud communication route.
        # * 1: Custom SIP route.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.called_number is not None:
            result['CalledNumber'] = self.called_number

        if self.caller_number is not None:
            result['CallerNumber'] = self.caller_number

        if self.forward_transcription_enabled is not None:
            result['ForwardTranscriptionEnabled'] = self.forward_transcription_enabled

        if self.sip_domain is not None:
            result['SipDomain'] = self.sip_domain

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CalledNumber') is not None:
            self.called_number = m.get('CalledNumber')

        if m.get('CallerNumber') is not None:
            self.caller_number = m.get('CallerNumber')

        if m.get('ForwardTranscriptionEnabled') is not None:
            self.forward_transcription_enabled = m.get('ForwardTranscriptionEnabled')

        if m.get('SipDomain') is not None:
            self.sip_domain = m.get('SipDomain')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class AIAgentConfigLlmConfig(DaraModel):
    def __init__(
        self,
        bailian_app_params: str = None,
        function_map: List[main_models.AIAgentConfigLlmConfigFunctionMap] = None,
        history_sync_with_tts: bool = None,
        llm_complete_reply: bool = None,
        llm_history: List[main_models.AIAgentConfigLlmConfigLlmHistory] = None,
        llm_history_limit: int = None,
        llm_system_prompt: str = None,
        open_aiextra_query: str = None,
        output_max_delay: int = None,
        output_min_length: int = None,
    ):
        # The parameters for Alibaba Cloud Model Studio. The type is a JSON string. For the parameter format, refer to:
        # [Alibaba Cloud Model Studio parameters](https://help.aliyun.com/document_detail/2858132.html)
        self.bailian_app_params = bailian_app_params
        # The function mapping list, which is used to map agent capabilities to LLM functions. Currently, only function calling with user-defined OpenAI-compatible LLMs is supported.
        self.function_map = function_map
        # Specifies whether the message history of the large model is consistent with the TTS playback content. Default value: false. When enabled, the saved large model messages are consistent with the TTS playback content.
        # > In the message history of the large model, when the user interrupts the agent, the next message sent to the large model will insert the <ims_agent_interrupted> tag at the interruption position. Example:
        # ```
        # [
        #   {"role": "user", "content": "Tell me a story."},
        #   {"role": "assistant", "content": "Okay, let me tell you a story about Romance of the Three Kingdoms. Do<ims_agent_interrupted> you want to listen?"},
        #   {"role": "user", "content": "Tell me another one."}
        # ]
        # ```
        self.history_sync_with_tts = history_sync_with_tts
        # Specifies whether to send the complete LLM result to the client after the LLM finishes generating the complete reply. This switch does not affect the streaming generation of subtitles.
        self.llm_complete_reply = llm_complete_reply
        # The historical conversation context of the LLM or multimodal LLM.
        self.llm_history = llm_history
        # The maximum number of retained turns for the historical conversation context of the LLM or multimodal LLM. Default value: 10.
        self.llm_history_limit = llm_history_limit
        # The system prompt for the LLM after the call starts.
        self.llm_system_prompt = llm_system_prompt
        # The additional query parameters for the OpenAI-compatible LLM. The parameters must use the key=value format. Multiple parameters are connected by an ampersand (&). All values must be of the string type.
        self.open_aiextra_query = open_aiextra_query
        # The maximum delay time for text output in milliseconds. If this time is exceeded, the cached text is forcibly output. Valid values: 1000 to 10000. A value of 0 or empty indicates no limit. Default value: empty.
        self.output_max_delay = output_max_delay
        # The minimum length of text output in characters. Text shorter than this length is cached and waiting for concatenation. Valid values: 0 to 100. A value of 0 or empty indicates no limit. Default value: empty.
        self.output_min_length = output_min_length

    def validate(self):
        if self.function_map:
            for v1 in self.function_map:
                 if v1:
                    v1.validate()
        if self.llm_history:
            for v1 in self.llm_history:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bailian_app_params is not None:
            result['BailianAppParams'] = self.bailian_app_params

        result['FunctionMap'] = []
        if self.function_map is not None:
            for k1 in self.function_map:
                result['FunctionMap'].append(k1.to_map() if k1 else None)

        if self.history_sync_with_tts is not None:
            result['HistorySyncWithTTS'] = self.history_sync_with_tts

        if self.llm_complete_reply is not None:
            result['LlmCompleteReply'] = self.llm_complete_reply

        result['LlmHistory'] = []
        if self.llm_history is not None:
            for k1 in self.llm_history:
                result['LlmHistory'].append(k1.to_map() if k1 else None)

        if self.llm_history_limit is not None:
            result['LlmHistoryLimit'] = self.llm_history_limit

        if self.llm_system_prompt is not None:
            result['LlmSystemPrompt'] = self.llm_system_prompt

        if self.open_aiextra_query is not None:
            result['OpenAIExtraQuery'] = self.open_aiextra_query

        if self.output_max_delay is not None:
            result['OutputMaxDelay'] = self.output_max_delay

        if self.output_min_length is not None:
            result['OutputMinLength'] = self.output_min_length

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BailianAppParams') is not None:
            self.bailian_app_params = m.get('BailianAppParams')

        self.function_map = []
        if m.get('FunctionMap') is not None:
            for k1 in m.get('FunctionMap'):
                temp_model = main_models.AIAgentConfigLlmConfigFunctionMap()
                self.function_map.append(temp_model.from_map(k1))

        if m.get('HistorySyncWithTTS') is not None:
            self.history_sync_with_tts = m.get('HistorySyncWithTTS')

        if m.get('LlmCompleteReply') is not None:
            self.llm_complete_reply = m.get('LlmCompleteReply')

        self.llm_history = []
        if m.get('LlmHistory') is not None:
            for k1 in m.get('LlmHistory'):
                temp_model = main_models.AIAgentConfigLlmConfigLlmHistory()
                self.llm_history.append(temp_model.from_map(k1))

        if m.get('LlmHistoryLimit') is not None:
            self.llm_history_limit = m.get('LlmHistoryLimit')

        if m.get('LlmSystemPrompt') is not None:
            self.llm_system_prompt = m.get('LlmSystemPrompt')

        if m.get('OpenAIExtraQuery') is not None:
            self.open_aiextra_query = m.get('OpenAIExtraQuery')

        if m.get('OutputMaxDelay') is not None:
            self.output_max_delay = m.get('OutputMaxDelay')

        if m.get('OutputMinLength') is not None:
            self.output_min_length = m.get('OutputMinLength')

        return self

class AIAgentConfigLlmConfigLlmHistory(DaraModel):
    def __init__(
        self,
        content: str = None,
        role: str = None,
    ):
        # The actual text content of the conversation, which records the specific expression or response of the role in the conversation.
        self.content = content
        # The role of the conversation participant. Valid values:
        # - user: User
        # - assistant: Assistant
        # - system: System
        # - function: Function
        # - plugin: Plugin
        # - tool: Tool
        self.role = role

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content is not None:
            result['Content'] = self.content

        if self.role is not None:
            result['Role'] = self.role

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Content') is not None:
            self.content = m.get('Content')

        if m.get('Role') is not None:
            self.role = m.get('Role')

        return self

class AIAgentConfigLlmConfigFunctionMap(DaraModel):
    def __init__(
        self,
        function: str = None,
        match_function: str = None,
    ):
        # The name of the built-in feature provided by the Alibaba Cloud agent system. Currently, only hangup is supported.
        self.function = function
        # The name of the LLM function that corresponds to this feature. This name is customized by the user and is used to call the corresponding feature in the LLM. For the user-defined LLM protocol, refer to [LLM standard API](https://help.aliyun.com/document_detail/2839094.html).
        self.match_function = match_function

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.function is not None:
            result['Function'] = self.function

        if self.match_function is not None:
            result['MatchFunction'] = self.match_function

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Function') is not None:
            self.function = m.get('Function')

        if m.get('MatchFunction') is not None:
            self.match_function = m.get('MatchFunction')

        return self

class AIAgentConfigInterruptConfig(DaraModel):
    def __init__(
        self,
        enable_voice_interrupt: bool = None,
        interrupt_words: List[str] = None,
        keep_interrupt_words_for_llm: bool = None,
        no_interrupt_mode: str = None,
    ):
        # Specifies whether to support voice interruption. Default value: true.
        self.enable_voice_interrupt = enable_voice_interrupt
        # The list of specific words or phrases that trigger conversation interruption.
        self.interrupt_words = interrupt_words
        # Specifies whether to retain the interruption words and send them to the LLM. Default value: false.
        # > Example: The interruption word is "wait". "Wait, how is the weather today" becomes "how is the weather today" after the interruption word is discarded and sent to the LLM.
        self.keep_interrupt_words_for_llm = keep_interrupt_words_for_llm
        # The ASR processing policy in <No Interrupting> mode. Valid values:
        # - cache: Caches the ASR text. After the current turn ends, the cached ASR text is processed together in the next turn.
        # - discard: Directly discards the ASR text.
        # Default value: cache.
        self.no_interrupt_mode = no_interrupt_mode

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enable_voice_interrupt is not None:
            result['EnableVoiceInterrupt'] = self.enable_voice_interrupt

        if self.interrupt_words is not None:
            result['InterruptWords'] = self.interrupt_words

        if self.keep_interrupt_words_for_llm is not None:
            result['KeepInterruptWordsForLLM'] = self.keep_interrupt_words_for_llm

        if self.no_interrupt_mode is not None:
            result['NoInterruptMode'] = self.no_interrupt_mode

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EnableVoiceInterrupt') is not None:
            self.enable_voice_interrupt = m.get('EnableVoiceInterrupt')

        if m.get('InterruptWords') is not None:
            self.interrupt_words = m.get('InterruptWords')

        if m.get('KeepInterruptWordsForLLM') is not None:
            self.keep_interrupt_words_for_llm = m.get('KeepInterruptWordsForLLM')

        if m.get('NoInterruptMode') is not None:
            self.no_interrupt_mode = m.get('NoInterruptMode')

        return self

class AIAgentConfigBackChannelingConfigs(DaraModel):
    def __init__(
        self,
        enabled: bool = None,
        probability: float = None,
        trigger_stage: str = None,
        words: List[main_models.AIAgentConfigBackChannelingConfigsWords] = None,
    ):
        # Specifies whether to enable the backchanneling feature. This parameter is required. Valid values: true and false.
        self.enabled = enabled
        # The trigger probability of the feature. Valid values: 0.0 to 1.0. This parameter is required.
        self.probability = probability
        # The trigger point for backchanneling. Valid values:
        # - pause_detected: A short pause in speech is detected.
        self.trigger_stage = trigger_stage
        # The collection of backchanneling phrases. A maximum of 10 phrases are supported. Each phrase can be up to 20 characters in length. The sum of probabilities must be 1.0.
        self.words = words

    def validate(self):
        if self.words:
            for v1 in self.words:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enabled is not None:
            result['Enabled'] = self.enabled

        if self.probability is not None:
            result['Probability'] = self.probability

        if self.trigger_stage is not None:
            result['TriggerStage'] = self.trigger_stage

        result['Words'] = []
        if self.words is not None:
            for k1 in self.words:
                result['Words'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Enabled') is not None:
            self.enabled = m.get('Enabled')

        if m.get('Probability') is not None:
            self.probability = m.get('Probability')

        if m.get('TriggerStage') is not None:
            self.trigger_stage = m.get('TriggerStage')

        self.words = []
        if m.get('Words') is not None:
            for k1 in m.get('Words'):
                temp_model = main_models.AIAgentConfigBackChannelingConfigsWords()
                self.words.append(temp_model.from_map(k1))

        return self

class AIAgentConfigBackChannelingConfigsWords(DaraModel):
    def __init__(
        self,
        probability: float = None,
        text: str = None,
    ):
        # The trigger probability of the phrase. Valid values: 0.0 to 1.0. This parameter is required.
        self.probability = probability
        # The text of the phrase. Maximum length: 20 characters. Multiple languages are supported. This parameter is required.
        self.text = text

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.probability is not None:
            result['Probability'] = self.probability

        if self.text is not None:
            result['Text'] = self.text

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Probability') is not None:
            self.probability = m.get('Probability')

        if m.get('Text') is not None:
            self.text = m.get('Text')

        return self

class AIAgentConfigBackChannelingConfig(DaraModel):
    def __init__(
        self,
        enabled: bool = None,
        probability: float = None,
        trigger_stage: str = None,
        words: List[main_models.AIAgentConfigBackChannelingConfigWords] = None,
    ):
        # Specifies whether to enable the backchanneling feature. This parameter is required. Valid values: true and false.
        self.enabled = enabled
        # The trigger probability of the feature. Valid values: 0.0 to 1.0. This parameter is required.
        self.probability = probability
        # The trigger point for backchanneling. Valid values:
        # - pause_detected: A short pause in speech is detected.
        self.trigger_stage = trigger_stage
        # The collection of backchanneling phrases. A maximum of 10 phrases are supported. Each phrase can be up to 20 characters in length. The sum of probabilities must be 1.0.
        self.words = words

    def validate(self):
        if self.words:
            for v1 in self.words:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enabled is not None:
            result['Enabled'] = self.enabled

        if self.probability is not None:
            result['Probability'] = self.probability

        if self.trigger_stage is not None:
            result['TriggerStage'] = self.trigger_stage

        result['Words'] = []
        if self.words is not None:
            for k1 in self.words:
                result['Words'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Enabled') is not None:
            self.enabled = m.get('Enabled')

        if m.get('Probability') is not None:
            self.probability = m.get('Probability')

        if m.get('TriggerStage') is not None:
            self.trigger_stage = m.get('TriggerStage')

        self.words = []
        if m.get('Words') is not None:
            for k1 in m.get('Words'):
                temp_model = main_models.AIAgentConfigBackChannelingConfigWords()
                self.words.append(temp_model.from_map(k1))

        return self

class AIAgentConfigBackChannelingConfigWords(DaraModel):
    def __init__(
        self,
        probability: float = None,
        text: str = None,
    ):
        # The trigger probability of the phrase. Valid values: 0.0 to 1.0. This parameter is required.
        self.probability = probability
        # The text of the phrase. Maximum length: 20 characters. Multiple languages are supported. This parameter is required.
        self.text = text

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.probability is not None:
            result['Probability'] = self.probability

        if self.text is not None:
            result['Text'] = self.text

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Probability') is not None:
            self.probability = m.get('Probability')

        if m.get('Text') is not None:
            self.text = m.get('Text')

        return self

class AIAgentConfigAvatarConfig(DaraModel):
    def __init__(
        self,
        avatar_id: str = None,
        resolution: str = None,
        template_id: str = None,
    ):
        # The model ID of the digital human.
        self.avatar_id = avatar_id
        # The resolution of the digital human video stream. The value must be strictly in lowercase and must be passed together with AvatarId. Valid values:
        # * 360p
        # * 480p
        # * 720p
        # * 1080p
        self.resolution = resolution
        # The digital human template ID, which is used to specify the template used when the digital human starts. The template is provided by the digital human service provider, and the validity of the value is also checked by the service provider.
        self.template_id = template_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.avatar_id is not None:
            result['AvatarId'] = self.avatar_id

        if self.resolution is not None:
            result['Resolution'] = self.resolution

        if self.template_id is not None:
            result['TemplateId'] = self.template_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AvatarId') is not None:
            self.avatar_id = m.get('AvatarId')

        if m.get('Resolution') is not None:
            self.resolution = m.get('Resolution')

        if m.get('TemplateId') is not None:
            self.template_id = m.get('TemplateId')

        return self

class AIAgentConfigAutoSpeechConfig(DaraModel):
    def __init__(
        self,
        llm_pending: main_models.AIAgentConfigAutoSpeechConfigLlmPending = None,
        user_idle: main_models.AIAgentConfigAutoSpeechConfigUserIdle = None,
    ):
        # The broadcast configuration for LLM response delays.
        self.llm_pending = llm_pending
        # The inquiry broadcast configuration for prolonged user silence.
        self.user_idle = user_idle

    def validate(self):
        if self.llm_pending:
            self.llm_pending.validate()
        if self.user_idle:
            self.user_idle.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.llm_pending is not None:
            result['LlmPending'] = self.llm_pending.to_map()

        if self.user_idle is not None:
            result['UserIdle'] = self.user_idle.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('LlmPending') is not None:
            temp_model = main_models.AIAgentConfigAutoSpeechConfigLlmPending()
            self.llm_pending = temp_model.from_map(m.get('LlmPending'))

        if m.get('UserIdle') is not None:
            temp_model = main_models.AIAgentConfigAutoSpeechConfigUserIdle()
            self.user_idle = temp_model.from_map(m.get('UserIdle'))

        return self

class AIAgentConfigAutoSpeechConfigUserIdle(DaraModel):
    def __init__(
        self,
        hangup_end_word: str = None,
        max_repeats: int = None,
        messages: List[main_models.AIAgentConfigAutoSpeechConfigUserIdleMessages] = None,
        wait_time: int = None,
    ):
        # The hang-up closing remark. This remark is broadcast before the call is disconnected due to prolonged user unresponsiveness. Maximum length: 200 characters.
        self.hangup_end_word = hangup_end_word
        # The maximum number of inquiries. Valid values: 0 to 10. This parameter is required. If the limit is exceeded, no more inquiries are triggered and the call is terminated.
        self.max_repeats = max_repeats
        # The collection of inquiry prompts. A maximum of 10 prompts are supported. Each prompt can be up to 100 characters in length. The sum of probabilities must be 100%.
        self.messages = messages
        # The silence duration threshold. Unit: milliseconds. This parameter is required. An inquiry is triggered when the silence exceeds this duration. Valid values: 5000 to 600000.
        self.wait_time = wait_time

    def validate(self):
        if self.messages:
            for v1 in self.messages:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.hangup_end_word is not None:
            result['HangupEndWord'] = self.hangup_end_word

        if self.max_repeats is not None:
            result['MaxRepeats'] = self.max_repeats

        result['Messages'] = []
        if self.messages is not None:
            for k1 in self.messages:
                result['Messages'].append(k1.to_map() if k1 else None)

        if self.wait_time is not None:
            result['WaitTime'] = self.wait_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('HangupEndWord') is not None:
            self.hangup_end_word = m.get('HangupEndWord')

        if m.get('MaxRepeats') is not None:
            self.max_repeats = m.get('MaxRepeats')

        self.messages = []
        if m.get('Messages') is not None:
            for k1 in m.get('Messages'):
                temp_model = main_models.AIAgentConfigAutoSpeechConfigUserIdleMessages()
                self.messages.append(temp_model.from_map(k1))

        if m.get('WaitTime') is not None:
            self.wait_time = m.get('WaitTime')

        return self

class AIAgentConfigAutoSpeechConfigUserIdleMessages(DaraModel):
    def __init__(
        self,
        probability: float = None,
        text: str = None,
    ):
        # The selection probability of the prompt. Valid values: 0 to 1, which corresponds to 0% to 100%.
        self.probability = probability
        # The text of the inquiry prompt. Maximum length: 100 characters.
        self.text = text

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.probability is not None:
            result['Probability'] = self.probability

        if self.text is not None:
            result['Text'] = self.text

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Probability') is not None:
            self.probability = m.get('Probability')

        if m.get('Text') is not None:
            self.text = m.get('Text')

        return self

class AIAgentConfigAutoSpeechConfigLlmPending(DaraModel):
    def __init__(
        self,
        messages: List[main_models.AIAgentConfigAutoSpeechConfigLlmPendingMessages] = None,
        mode: str = None,
        wait_time: int = None,
    ):
        # The collection of inquiry prompts. A maximum of 10 prompts are supported. Each prompt can be up to 100 characters in length. The sum of probabilities must be 100%.
        self.messages = messages
        # The mode for selecting the soothing message (LlmPending.Messages) to broadcast while waiting for the agent to reply. Valid values:
        # ai_select (default): The AI selects the most appropriate message from Messages based on the current conversation. This mode does not check whether the sum of Probability values equals 1, but WaitTime must not be less than 800 milliseconds.
        # probability: A message is randomly selected based on the Probability weight of each message. The sum of all Probability values must equal 1.0.
        self.mode = mode
        # The wait time threshold for LLM responses. A broadcast prompt is triggered when the wait time exceeds this threshold. This parameter is required. Unit: milliseconds. Valid values: 500 to 10000. Set this value based on the actual usage of the LLM.
        self.wait_time = wait_time

    def validate(self):
        if self.messages:
            for v1 in self.messages:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Messages'] = []
        if self.messages is not None:
            for k1 in self.messages:
                result['Messages'].append(k1.to_map() if k1 else None)

        if self.mode is not None:
            result['Mode'] = self.mode

        if self.wait_time is not None:
            result['WaitTime'] = self.wait_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.messages = []
        if m.get('Messages') is not None:
            for k1 in m.get('Messages'):
                temp_model = main_models.AIAgentConfigAutoSpeechConfigLlmPendingMessages()
                self.messages.append(temp_model.from_map(k1))

        if m.get('Mode') is not None:
            self.mode = m.get('Mode')

        if m.get('WaitTime') is not None:
            self.wait_time = m.get('WaitTime')

        return self

class AIAgentConfigAutoSpeechConfigLlmPendingMessages(DaraModel):
    def __init__(
        self,
        probability: float = None,
        text: str = None,
    ):
        # The selection probability of the prompt. Valid values: 0 to 1, which corresponds to 0% to 100%.
        self.probability = probability
        # The text of the inquiry prompt. Maximum length: 100 characters.
        self.text = text

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.probability is not None:
            result['Probability'] = self.probability

        if self.text is not None:
            result['Text'] = self.text

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Probability') is not None:
            self.probability = m.get('Probability')

        if m.get('Text') is not None:
            self.text = m.get('Text')

        return self

class AIAgentConfigAsrConfig(DaraModel):
    def __init__(
        self,
        asr_context: str = None,
        asr_dynamic_context: str = None,
        asr_hot_words: List[str] = None,
        asr_language_id: str = None,
        asr_max_silence: int = None,
        asr_vocabulary: str = None,
        custom_params: str = None,
        vad_duration: int = None,
        vad_level: int = None,
        vad_model: str = None,
    ):
        # The ASR context enhancement.
        self.asr_context = asr_context
        # The content source for automatically updating the ASR contextual content when the instance starts. Supported models include Qwen-Audio-ASR-Streaming 3.0 and 3.1. The actual model support is determined by the DPI engine. The value is determined when the instance starts, and updating the agent does not change the running instances. The value is case-sensitive and uses the English period as the separator. Valid values:
        # * "": Performs a shutdown of automatic dynamic updates and retains only the original fixed contextual logic.      
        # * "user": Uses the final recognized content of the user from the previous turn as the dynamic contextual source.      
        # * "LLM": Uses the model reply content from the previous turn as the dynamic contextual source.        
        # * "user.LLM": Uses both the recognized content of the user and the model reply content from the previous turn as the dynamic contextual source.
        self.asr_dynamic_context = asr_dynamic_context
        # The ASR hot word list. The list supports a maximum of 128 hot words.
        self.asr_hot_words = asr_hot_words
        # The ASR language ID. Valid values:
        # - zh_mandarin: Chinese.
        # - en: English.
        # - zh_en: Mixed Chinese and English.
        # - es: Spanish.
        # - jp: Japanese.
        self.asr_language_id = asr_language_id
        # The silence duration threshold for speech segmentation. Silence exceeding this threshold is considered a sentence break. Valid values: 200 to 1200. Unit: milliseconds. Default value: 400.
        self.asr_max_silence = asr_max_silence
        # The instance-level real-time hot words and their weights for ASR.
        self.asr_vocabulary = asr_vocabulary
        # The pass-through parameters for the proprietary ASR integration.
        self.custom_params = custom_params
        # The minimum duration threshold for voice activity detection, which is used to control the interruption sensitivity. A value of 0 disables this feature. Valid values: 200 to 2000. Unit: milliseconds. Common values: 200 to 500, which correspond to 1 to 4 words. Default value: empty. This feature does not take effect when the value is empty.
        self.vad_duration = vad_duration
        # The interruption threshold parameter. Valid values: 0 to 11. Default value: 11.
        # - 0: Disables the voice activity detection (VAD) feature.
        # - 1 to 10: A higher value indicates that it is more difficult to interrupt the agent.
        # - 11: Significantly different from previous values, providing lower voice damage in pre-processing and stronger anti-interference capabilities.
        self.vad_level = vad_level
        # The near-field or far-field VAD model for speech recognition. If not specified, the default value far_field_meeting_16k is used. The value is case-sensitive and must not contain leading or trailing spaces. Valid values:
        # * near_meeting_16k
        # * far_field_meeting_16k
        self.vad_model = vad_model

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.asr_context is not None:
            result['AsrContext'] = self.asr_context

        if self.asr_dynamic_context is not None:
            result['AsrDynamicContext'] = self.asr_dynamic_context

        if self.asr_hot_words is not None:
            result['AsrHotWords'] = self.asr_hot_words

        if self.asr_language_id is not None:
            result['AsrLanguageId'] = self.asr_language_id

        if self.asr_max_silence is not None:
            result['AsrMaxSilence'] = self.asr_max_silence

        if self.asr_vocabulary is not None:
            result['AsrVocabulary'] = self.asr_vocabulary

        if self.custom_params is not None:
            result['CustomParams'] = self.custom_params

        if self.vad_duration is not None:
            result['VadDuration'] = self.vad_duration

        if self.vad_level is not None:
            result['VadLevel'] = self.vad_level

        if self.vad_model is not None:
            result['VadModel'] = self.vad_model

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AsrContext') is not None:
            self.asr_context = m.get('AsrContext')

        if m.get('AsrDynamicContext') is not None:
            self.asr_dynamic_context = m.get('AsrDynamicContext')

        if m.get('AsrHotWords') is not None:
            self.asr_hot_words = m.get('AsrHotWords')

        if m.get('AsrLanguageId') is not None:
            self.asr_language_id = m.get('AsrLanguageId')

        if m.get('AsrMaxSilence') is not None:
            self.asr_max_silence = m.get('AsrMaxSilence')

        if m.get('AsrVocabulary') is not None:
            self.asr_vocabulary = m.get('AsrVocabulary')

        if m.get('CustomParams') is not None:
            self.custom_params = m.get('CustomParams')

        if m.get('VadDuration') is not None:
            self.vad_duration = m.get('VadDuration')

        if m.get('VadLevel') is not None:
            self.vad_level = m.get('VadLevel')

        if m.get('VadModel') is not None:
            self.vad_model = m.get('VadModel')

        return self



class AIAgentConfigAmbientSoundConfig(DaraModel):
    def __init__(
        self,
        resource_id: str = None,
        volume: int = None,
    ):
        # The ID of the ambient sound resource. You can obtain this ID from the advanced settings of the agent configuration in the console.
        self.resource_id = resource_id
        # The volume of the background sound during the call. Valid values: 0 to 100. A value of 0 indicates that the background sound is disabled.
        self.volume = volume

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.resource_id is not None:
            result['ResourceId'] = self.resource_id

        if self.volume is not None:
            result['Volume'] = self.volume

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ResourceId') is not None:
            self.resource_id = m.get('ResourceId')

        if m.get('Volume') is not None:
            self.volume = m.get('Volume')

        return self

