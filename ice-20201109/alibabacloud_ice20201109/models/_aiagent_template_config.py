# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ice20201109 import models as main_models
from darabonba.model import DaraModel

class AIAgentTemplateConfig(DaraModel):
    def __init__(
        self,
        avatar_chat_3d: main_models.AIAgentTemplateConfigAvatarChat3D = None,
        vision_chat: main_models.AIAgentTemplateConfigVisionChat = None,
        voice_chat: main_models.AIAgentTemplateConfigVoiceChat = None,
    ):
        # The 3D digital human parameters.
        self.avatar_chat_3d = avatar_chat_3d
        # The visual agent parameters.
        self.vision_chat = vision_chat
        # The voice call parameters.
        self.voice_chat = voice_chat

    def validate(self):
        if self.avatar_chat_3d:
            self.avatar_chat_3d.validate()
        if self.vision_chat:
            self.vision_chat.validate()
        if self.voice_chat:
            self.voice_chat.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.avatar_chat_3d is not None:
            result['AvatarChat3D'] = self.avatar_chat_3d.to_map()

        if self.vision_chat is not None:
            result['VisionChat'] = self.vision_chat.to_map()

        if self.voice_chat is not None:
            result['VoiceChat'] = self.voice_chat.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AvatarChat3D') is not None:
            temp_model = main_models.AIAgentTemplateConfigAvatarChat3D()
            self.avatar_chat_3d = temp_model.from_map(m.get('AvatarChat3D'))

        if m.get('VisionChat') is not None:
            temp_model = main_models.AIAgentTemplateConfigVisionChat()
            self.vision_chat = temp_model.from_map(m.get('VisionChat'))

        if m.get('VoiceChat') is not None:
            temp_model = main_models.AIAgentTemplateConfigVoiceChat()
            self.voice_chat = temp_model.from_map(m.get('VoiceChat'))

        return self

class AIAgentTemplateConfigVoiceChat(DaraModel):
    def __init__(
        self,
        asr_hot_words: List[str] = None,
        asr_language_id: str = None,
        asr_max_silence: int = None,
        avatar_url: str = None,
        avatar_url_type: str = None,
        bailian_app_params: str = None,
        char_break: bool = None,
        enable_intelligent_segment: bool = None,
        enable_push_to_talk: bool = None,
        enable_voice_interrupt: bool = None,
        graceful_shutdown: bool = None,
        greeting: str = None,
        interrupt_words: List[str] = None,
        llm_history: List[main_models.AIAgentTemplateConfigVoiceChatLlmHistory] = None,
        llm_history_limit: int = None,
        llm_system_prompt: str = None,
        max_idle_time: int = None,
        use_voiceprint: bool = None,
        user_offline_timeout: int = None,
        user_online_timeout: int = None,
        vad_level: int = None,
        voice_id: str = None,
        voice_id_list: List[str] = None,
        voiceprint_id: str = None,
        volume: int = None,
        wake_up_query: str = None,
        workflow_override_params: str = None,
    ):
        # The ASR hot word list. The hot word list supports a maximum of 128 words.
        self.asr_hot_words = asr_hot_words
        # The ASR language ID.
        # Valid values:
        # - zh_mandarin: Chinese.
        # - en: English.
        # - zh_en: Mixed Chinese and English.
        # - es: Spanish.
        # - jp: Japanese.
        self.asr_language_id = asr_language_id
        # The speech segmentation detection threshold. Silence that exceeds this threshold is treated as a sentence break. Valid values: 200 to 1200. Unit: milliseconds. Default value: 400.
        self.asr_max_silence = asr_max_silence
        # The avatar URL of the agent for voice calls. Default value: none.
        self.avatar_url = avatar_url
        # The type of the avatar URL for the agent. Default value: none.
        self.avatar_url_type = avatar_url_type
        # The parameters for Alibaba Cloud Model Studio Application Center. For the parameter format, refer to [Alibaba Cloud Model Studio Application Center parameters](https://help.aliyun.com/document_detail/2858132.html).
        self.bailian_app_params = bailian_app_params
        # Specifies whether to enable the single-character interruption filtering policy. Default value: `true`.
        self.char_break = char_break
        # Specifies whether to enable intelligent segmentation. After this feature is enabled, sentence breaks in user speech are intelligently merged into a single sentence. Default value: true.
        self.enable_intelligent_segment = enable_intelligent_segment
        # Specifies whether to enable the push-to-talk mode. Default value: false.
        self.enable_push_to_talk = enable_push_to_talk
        # Specifies whether to support voice interruption. Default value: true.
        self.enable_voice_interrupt = enable_voice_interrupt
        # Specifies whether to enable graceful shutdown. Default value: false.
        # 
        # - Graceful shutdown: When the agent is stopped, it finishes broadcasting the current speech before stopping, with a maximum broadcast time of 10 seconds.
        self.graceful_shutdown = graceful_shutdown
        # The greeting message, which takes effect when joining the session. If left empty, the greeting configured in the agent template is used. Maximum length: 128 characters.
        self.greeting = greeting
        # The list of specific words or phrases that trigger conversation interruption.
        self.interrupt_words = interrupt_words
        # The historical conversation context of the LLM or MLLM.
        self.llm_history = llm_history
        # The maximum number of retained rounds for the LLM or MLLM historical conversation context. Default value: 10.
        self.llm_history_limit = llm_history_limit
        # The system prompt for the LLM after the call starts.
        self.llm_system_prompt = llm_system_prompt
        # The maximum waiting time without interaction with the agent. If this timeout is reached, the agent goes offline. Unit: seconds. Default value: 600.
        self.max_idle_time = max_idle_time
        # Specifies whether to enable voiceprint recognition. Default value: false.
        self.use_voiceprint = use_voiceprint
        # The timeout period for the agent to close the task after the user leaves the session. Unit: seconds. Default value: 5.
        self.user_offline_timeout = user_offline_timeout
        # The timeout period for the agent to close the task if the user does not join the session. Unit: seconds. Default value: 60.
        self.user_online_timeout = user_online_timeout
        # The interruption threshold parameter. Valid values: 0 to 11. Default value: 11.
        # 
        # - 0: Disables the VAD feature.
        # - 1 to 10: A higher value indicates that it is more difficult to interrupt.
        # - 11: Significantly different from previous values, featuring lower speech damage in pre-processing and stronger anti-interference capabilities.
        self.vad_level = vad_level
        # The voice ID, which takes effect on the next sentence after modification. If left empty, the voice ID configured in the agent template is used. This parameter applies only to preset TTS. Maximum length: 64 characters. For valid values, refer to [Intelligent speech effect examples](https://help.aliyun.com/document_detail/449563.html).
        self.voice_id = voice_id
        # The list of available voices.
        self.voice_id_list = voice_id_list
        # The unique identity ID for voiceprint recognition. Default value: none.
        self.voiceprint_id = voiceprint_id
        # The volume of the agent\"s speech.
        # 
        # - If left empty: The adaptive volume mode recommended by Alibaba Cloud is used by default.
        # 
        # - If specified: Valid values are 0 to 400. Output volume = Speech output volume in the workflow × volume / 100. Examples:
        # 
        # 1. If volume is set to 0, the output volume is 0.
        #  
        # 2. If volume is set to 100, the output volume is the original volume.
        # 
        # 3. If volume is set to 200, the output volume is twice the original volume.
        self.volume = volume
        # The user instruction before the call starts, which is used for the agent to respond immediately after the call starts.
        self.wake_up_query = wake_up_query
        # The workflow override parameters. Default value: none.
        self.workflow_override_params = workflow_override_params

    def validate(self):
        if self.llm_history:
            for v1 in self.llm_history:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.asr_hot_words is not None:
            result['AsrHotWords'] = self.asr_hot_words

        if self.asr_language_id is not None:
            result['AsrLanguageId'] = self.asr_language_id

        if self.asr_max_silence is not None:
            result['AsrMaxSilence'] = self.asr_max_silence

        if self.avatar_url is not None:
            result['AvatarUrl'] = self.avatar_url

        if self.avatar_url_type is not None:
            result['AvatarUrlType'] = self.avatar_url_type

        if self.bailian_app_params is not None:
            result['BailianAppParams'] = self.bailian_app_params

        if self.char_break is not None:
            result['CharBreak'] = self.char_break

        if self.enable_intelligent_segment is not None:
            result['EnableIntelligentSegment'] = self.enable_intelligent_segment

        if self.enable_push_to_talk is not None:
            result['EnablePushToTalk'] = self.enable_push_to_talk

        if self.enable_voice_interrupt is not None:
            result['EnableVoiceInterrupt'] = self.enable_voice_interrupt

        if self.graceful_shutdown is not None:
            result['GracefulShutdown'] = self.graceful_shutdown

        if self.greeting is not None:
            result['Greeting'] = self.greeting

        if self.interrupt_words is not None:
            result['InterruptWords'] = self.interrupt_words

        result['LlmHistory'] = []
        if self.llm_history is not None:
            for k1 in self.llm_history:
                result['LlmHistory'].append(k1.to_map() if k1 else None)

        if self.llm_history_limit is not None:
            result['LlmHistoryLimit'] = self.llm_history_limit

        if self.llm_system_prompt is not None:
            result['LlmSystemPrompt'] = self.llm_system_prompt

        if self.max_idle_time is not None:
            result['MaxIdleTime'] = self.max_idle_time

        if self.use_voiceprint is not None:
            result['UseVoiceprint'] = self.use_voiceprint

        if self.user_offline_timeout is not None:
            result['UserOfflineTimeout'] = self.user_offline_timeout

        if self.user_online_timeout is not None:
            result['UserOnlineTimeout'] = self.user_online_timeout

        if self.vad_level is not None:
            result['VadLevel'] = self.vad_level

        if self.voice_id is not None:
            result['VoiceId'] = self.voice_id

        if self.voice_id_list is not None:
            result['VoiceIdList'] = self.voice_id_list

        if self.voiceprint_id is not None:
            result['VoiceprintId'] = self.voiceprint_id

        if self.volume is not None:
            result['Volume'] = self.volume

        if self.wake_up_query is not None:
            result['WakeUpQuery'] = self.wake_up_query

        if self.workflow_override_params is not None:
            result['WorkflowOverrideParams'] = self.workflow_override_params

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AsrHotWords') is not None:
            self.asr_hot_words = m.get('AsrHotWords')

        if m.get('AsrLanguageId') is not None:
            self.asr_language_id = m.get('AsrLanguageId')

        if m.get('AsrMaxSilence') is not None:
            self.asr_max_silence = m.get('AsrMaxSilence')

        if m.get('AvatarUrl') is not None:
            self.avatar_url = m.get('AvatarUrl')

        if m.get('AvatarUrlType') is not None:
            self.avatar_url_type = m.get('AvatarUrlType')

        if m.get('BailianAppParams') is not None:
            self.bailian_app_params = m.get('BailianAppParams')

        if m.get('CharBreak') is not None:
            self.char_break = m.get('CharBreak')

        if m.get('EnableIntelligentSegment') is not None:
            self.enable_intelligent_segment = m.get('EnableIntelligentSegment')

        if m.get('EnablePushToTalk') is not None:
            self.enable_push_to_talk = m.get('EnablePushToTalk')

        if m.get('EnableVoiceInterrupt') is not None:
            self.enable_voice_interrupt = m.get('EnableVoiceInterrupt')

        if m.get('GracefulShutdown') is not None:
            self.graceful_shutdown = m.get('GracefulShutdown')

        if m.get('Greeting') is not None:
            self.greeting = m.get('Greeting')

        if m.get('InterruptWords') is not None:
            self.interrupt_words = m.get('InterruptWords')

        self.llm_history = []
        if m.get('LlmHistory') is not None:
            for k1 in m.get('LlmHistory'):
                temp_model = main_models.AIAgentTemplateConfigVoiceChatLlmHistory()
                self.llm_history.append(temp_model.from_map(k1))

        if m.get('LlmHistoryLimit') is not None:
            self.llm_history_limit = m.get('LlmHistoryLimit')

        if m.get('LlmSystemPrompt') is not None:
            self.llm_system_prompt = m.get('LlmSystemPrompt')

        if m.get('MaxIdleTime') is not None:
            self.max_idle_time = m.get('MaxIdleTime')

        if m.get('UseVoiceprint') is not None:
            self.use_voiceprint = m.get('UseVoiceprint')

        if m.get('UserOfflineTimeout') is not None:
            self.user_offline_timeout = m.get('UserOfflineTimeout')

        if m.get('UserOnlineTimeout') is not None:
            self.user_online_timeout = m.get('UserOnlineTimeout')

        if m.get('VadLevel') is not None:
            self.vad_level = m.get('VadLevel')

        if m.get('VoiceId') is not None:
            self.voice_id = m.get('VoiceId')

        if m.get('VoiceIdList') is not None:
            self.voice_id_list = m.get('VoiceIdList')

        if m.get('VoiceprintId') is not None:
            self.voiceprint_id = m.get('VoiceprintId')

        if m.get('Volume') is not None:
            self.volume = m.get('Volume')

        if m.get('WakeUpQuery') is not None:
            self.wake_up_query = m.get('WakeUpQuery')

        if m.get('WorkflowOverrideParams') is not None:
            self.workflow_override_params = m.get('WorkflowOverrideParams')

        return self

class AIAgentTemplateConfigVoiceChatLlmHistory(DaraModel):
    def __init__(
        self,
        content: str = None,
        role: str = None,
    ):
        # The actual text of the conversation content, which records the specific expression or response of the role in the conversation.
        self.content = content
        # The role of the conversation participant. Valid values:
        # 
        # - user: The user.
        # 
        # - assistant: The assistant.
        # 
        # - system: The system.
        # 
        # - function: The function.
        # 
        # - plugin: The plug-in.
        # 
        # - tool: The tool.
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

class AIAgentTemplateConfigVisionChat(DaraModel):
    def __init__(
        self,
        asr_hot_words: List[str] = None,
        asr_language_id: str = None,
        asr_max_silence: int = None,
        bailian_app_params: str = None,
        char_break: bool = None,
        enable_intelligent_segment: bool = None,
        enable_push_to_talk: bool = None,
        enable_voice_interrupt: bool = None,
        graceful_shutdown: bool = None,
        greeting: str = None,
        interrupt_words: List[str] = None,
        llm_history: List[main_models.AIAgentTemplateConfigVisionChatLlmHistory] = None,
        llm_history_limit: int = None,
        llm_system_prompt: str = None,
        max_idle_time: int = None,
        use_voiceprint: bool = None,
        user_offline_timeout: int = None,
        user_online_timeout: int = None,
        vad_level: int = None,
        voice_id: str = None,
        voice_id_list: List[str] = None,
        voiceprint_id: str = None,
        volume: int = None,
        wake_up_query: str = None,
        workflow_override_params: str = None,
    ):
        # The ASR hot word list. The hot word list supports a maximum of 128 words.
        self.asr_hot_words = asr_hot_words
        # The ASR language ID.
        # Valid values:
        # - zh_mandarin: Chinese.
        # - en: English.
        # - zh_en: Mixed Chinese and English.
        # - es: Spanish.
        # - jp: Japanese.
        self.asr_language_id = asr_language_id
        # The speech segmentation detection threshold. Silence that exceeds this threshold is treated as a sentence break. Valid values: 200 to 1200. Unit: milliseconds. Default value: 400.
        self.asr_max_silence = asr_max_silence
        # The parameters for Alibaba Cloud Model Studio Application Center. For the parameter format, refer to [Alibaba Cloud Model Studio Application Center parameters](https://help.aliyun.com/document_detail/2858132.html).
        self.bailian_app_params = bailian_app_params
        # Specifies whether to enable the single-character interruption filtering policy. Default value: `true`.
        self.char_break = char_break
        # Specifies whether to enable intelligent segmentation. After this feature is enabled, sentence breaks in user speech are intelligently merged into a single sentence. Default value: true.
        self.enable_intelligent_segment = enable_intelligent_segment
        # Specifies whether to enable the push-to-talk mode. Default value: false.
        self.enable_push_to_talk = enable_push_to_talk
        # Specifies whether to support voice interruption. Default value: true.
        self.enable_voice_interrupt = enable_voice_interrupt
        # Specifies whether to enable graceful shutdown. Default value: false.
        # 
        # Graceful shutdown: When the agent is stopped, it finishes broadcasting the current speech before stopping, with a maximum broadcast time of 10 seconds.
        self.graceful_shutdown = graceful_shutdown
        # The greeting message, which takes effect when joining the session. If left empty, the greeting configured in the agent template is used. Maximum length: 128 characters.
        self.greeting = greeting
        # The list of specific words or phrases that trigger conversation interruption.
        self.interrupt_words = interrupt_words
        # The maximum number of retained rounds for the LLM or MLLM historical conversation context. Default value: 10.
        self.llm_history = llm_history
        # The maximum number of retained rounds for the LLM or MLLM historical conversation context. Default value: 10.
        self.llm_history_limit = llm_history_limit
        # The system prompt for the LLM after the call starts.
        self.llm_system_prompt = llm_system_prompt
        # The maximum waiting time without interaction with the agent. If this timeout is reached, the agent goes offline. Unit: seconds. Default value: 600.
        self.max_idle_time = max_idle_time
        # Specifies whether to enable voiceprint recognition. Default value: false.
        self.use_voiceprint = use_voiceprint
        # The timeout period for the agent to close the task after the user leaves the session. Unit: seconds. Default value: 5.
        self.user_offline_timeout = user_offline_timeout
        # The timeout period for the agent to close the task if the user does not join the session. Unit: seconds. Default value: 60.
        self.user_online_timeout = user_online_timeout
        # The interruption threshold parameter. Valid values: 0 to 11. Default value: 11.
        # 
        # - 0: Disables the VAD feature.
        # - 1 to 10: A higher value indicates that it is more difficult to interrupt.
        # - 11: Significantly different from previous values, featuring lower speech damage in pre-processing and stronger anti-interference capabilities.
        self.vad_level = vad_level
        # The voice ID, which takes effect on the next sentence after modification. If left empty, the voice ID configured in the agent template is used. This parameter applies only to preset TTS. Maximum length: 64 characters. For valid values, refer to [Intelligent speech effect examples](https://help.aliyun.com/document_detail/449563.html).
        self.voice_id = voice_id
        # The list of available voices.
        self.voice_id_list = voice_id_list
        # The unique identity ID for voiceprint recognition. Default value: none.
        self.voiceprint_id = voiceprint_id
        # The volume of the agent\"s speech.
        # 
        # If left empty: The adaptive volume mode recommended by Alibaba Cloud is used by default.
        # 
        # If specified: Valid values are 0 to 400. Output volume = Speech output volume in the workflow × volume / 100. Examples:
        # 
        # If volume is set to 0, the output volume is 0.
        # 
        # If volume is set to 100, the output volume is the original volume.
        # 
        # If volume is set to 200, the output volume is twice the original volume.
        self.volume = volume
        # The user instruction before the call starts, which is used for the agent to respond immediately after the call starts.
        self.wake_up_query = wake_up_query
        # The workflow override parameters. Default value: none.
        self.workflow_override_params = workflow_override_params

    def validate(self):
        if self.llm_history:
            for v1 in self.llm_history:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.asr_hot_words is not None:
            result['AsrHotWords'] = self.asr_hot_words

        if self.asr_language_id is not None:
            result['AsrLanguageId'] = self.asr_language_id

        if self.asr_max_silence is not None:
            result['AsrMaxSilence'] = self.asr_max_silence

        if self.bailian_app_params is not None:
            result['BailianAppParams'] = self.bailian_app_params

        if self.char_break is not None:
            result['CharBreak'] = self.char_break

        if self.enable_intelligent_segment is not None:
            result['EnableIntelligentSegment'] = self.enable_intelligent_segment

        if self.enable_push_to_talk is not None:
            result['EnablePushToTalk'] = self.enable_push_to_talk

        if self.enable_voice_interrupt is not None:
            result['EnableVoiceInterrupt'] = self.enable_voice_interrupt

        if self.graceful_shutdown is not None:
            result['GracefulShutdown'] = self.graceful_shutdown

        if self.greeting is not None:
            result['Greeting'] = self.greeting

        if self.interrupt_words is not None:
            result['InterruptWords'] = self.interrupt_words

        result['LlmHistory'] = []
        if self.llm_history is not None:
            for k1 in self.llm_history:
                result['LlmHistory'].append(k1.to_map() if k1 else None)

        if self.llm_history_limit is not None:
            result['LlmHistoryLimit'] = self.llm_history_limit

        if self.llm_system_prompt is not None:
            result['LlmSystemPrompt'] = self.llm_system_prompt

        if self.max_idle_time is not None:
            result['MaxIdleTime'] = self.max_idle_time

        if self.use_voiceprint is not None:
            result['UseVoiceprint'] = self.use_voiceprint

        if self.user_offline_timeout is not None:
            result['UserOfflineTimeout'] = self.user_offline_timeout

        if self.user_online_timeout is not None:
            result['UserOnlineTimeout'] = self.user_online_timeout

        if self.vad_level is not None:
            result['VadLevel'] = self.vad_level

        if self.voice_id is not None:
            result['VoiceId'] = self.voice_id

        if self.voice_id_list is not None:
            result['VoiceIdList'] = self.voice_id_list

        if self.voiceprint_id is not None:
            result['VoiceprintId'] = self.voiceprint_id

        if self.volume is not None:
            result['Volume'] = self.volume

        if self.wake_up_query is not None:
            result['WakeUpQuery'] = self.wake_up_query

        if self.workflow_override_params is not None:
            result['WorkflowOverrideParams'] = self.workflow_override_params

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AsrHotWords') is not None:
            self.asr_hot_words = m.get('AsrHotWords')

        if m.get('AsrLanguageId') is not None:
            self.asr_language_id = m.get('AsrLanguageId')

        if m.get('AsrMaxSilence') is not None:
            self.asr_max_silence = m.get('AsrMaxSilence')

        if m.get('BailianAppParams') is not None:
            self.bailian_app_params = m.get('BailianAppParams')

        if m.get('CharBreak') is not None:
            self.char_break = m.get('CharBreak')

        if m.get('EnableIntelligentSegment') is not None:
            self.enable_intelligent_segment = m.get('EnableIntelligentSegment')

        if m.get('EnablePushToTalk') is not None:
            self.enable_push_to_talk = m.get('EnablePushToTalk')

        if m.get('EnableVoiceInterrupt') is not None:
            self.enable_voice_interrupt = m.get('EnableVoiceInterrupt')

        if m.get('GracefulShutdown') is not None:
            self.graceful_shutdown = m.get('GracefulShutdown')

        if m.get('Greeting') is not None:
            self.greeting = m.get('Greeting')

        if m.get('InterruptWords') is not None:
            self.interrupt_words = m.get('InterruptWords')

        self.llm_history = []
        if m.get('LlmHistory') is not None:
            for k1 in m.get('LlmHistory'):
                temp_model = main_models.AIAgentTemplateConfigVisionChatLlmHistory()
                self.llm_history.append(temp_model.from_map(k1))

        if m.get('LlmHistoryLimit') is not None:
            self.llm_history_limit = m.get('LlmHistoryLimit')

        if m.get('LlmSystemPrompt') is not None:
            self.llm_system_prompt = m.get('LlmSystemPrompt')

        if m.get('MaxIdleTime') is not None:
            self.max_idle_time = m.get('MaxIdleTime')

        if m.get('UseVoiceprint') is not None:
            self.use_voiceprint = m.get('UseVoiceprint')

        if m.get('UserOfflineTimeout') is not None:
            self.user_offline_timeout = m.get('UserOfflineTimeout')

        if m.get('UserOnlineTimeout') is not None:
            self.user_online_timeout = m.get('UserOnlineTimeout')

        if m.get('VadLevel') is not None:
            self.vad_level = m.get('VadLevel')

        if m.get('VoiceId') is not None:
            self.voice_id = m.get('VoiceId')

        if m.get('VoiceIdList') is not None:
            self.voice_id_list = m.get('VoiceIdList')

        if m.get('VoiceprintId') is not None:
            self.voiceprint_id = m.get('VoiceprintId')

        if m.get('Volume') is not None:
            self.volume = m.get('Volume')

        if m.get('WakeUpQuery') is not None:
            self.wake_up_query = m.get('WakeUpQuery')

        if m.get('WorkflowOverrideParams') is not None:
            self.workflow_override_params = m.get('WorkflowOverrideParams')

        return self

class AIAgentTemplateConfigVisionChatLlmHistory(DaraModel):
    def __init__(
        self,
        content: str = None,
        role: str = None,
    ):
        # The actual text of the conversation content, which records the specific expression or response of the role in the conversation.
        self.content = content
        # The role of the conversation participant. Valid values:
        # 
        # - user: User.
        # 
        # - assistant: Assistant.
        # 
        # - system: System.
        # 
        # - function: Function.
        # 
        # - plugin: Plug-in.
        # 
        # - tool: Tool.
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

class AIAgentTemplateConfigAvatarChat3D(DaraModel):
    def __init__(
        self,
        asr_hot_words: List[str] = None,
        asr_language_id: str = None,
        asr_max_silence: int = None,
        avatar_id: str = None,
        bailian_app_params: str = None,
        char_break: bool = None,
        enable_intelligent_segment: bool = None,
        enable_push_to_talk: bool = None,
        enable_voice_interrupt: bool = None,
        graceful_shutdown: bool = None,
        greeting: str = None,
        interrupt_words: List[str] = None,
        llm_history: List[main_models.AIAgentTemplateConfigAvatarChat3DLlmHistory] = None,
        llm_history_limit: int = None,
        llm_system_prompt: str = None,
        max_idle_time: int = None,
        use_voiceprint: bool = None,
        user_offline_timeout: int = None,
        user_online_timeout: int = None,
        vad_level: int = None,
        voice_id: str = None,
        voice_id_list: List[str] = None,
        voiceprint_id: str = None,
        volume: int = None,
        wake_up_query: str = None,
        workflow_override_params: str = None,
    ):
        # The ASR hot word list. The hot word list supports a maximum of 128 words.
        self.asr_hot_words = asr_hot_words
        # The ASR language ID.
        # Valid values:
        # - zh_mandarin: Chinese.
        # - en: English.
        # - zh_en: Mixed Chinese and English.
        # - es: Spanish.
        # - jp: Japanese.
        self.asr_language_id = asr_language_id
        # The speech segmentation detection threshold. Silence that exceeds this threshold is treated as a sentence break. Valid values: 200 to 1200. Unit: milliseconds. Default value: 400.
        self.asr_max_silence = asr_max_silence
        # The ID of the digital human model.
        self.avatar_id = avatar_id
        # The parameters for Alibaba Cloud Model Studio Application Center. For the parameter format, refer to [Alibaba Cloud Model Studio Application Center parameters](https://help.aliyun.com/document_detail/2858132.html).
        self.bailian_app_params = bailian_app_params
        # Specifies whether to enable the single-character interruption filtering policy. Default value: `true`.
        self.char_break = char_break
        # Specifies whether to enable intelligent segmentation. After this feature is enabled, sentence breaks in user speech are intelligently merged into a single sentence. Default value: true.
        self.enable_intelligent_segment = enable_intelligent_segment
        # Specifies whether to enable the push-to-talk mode. Default value: false.
        self.enable_push_to_talk = enable_push_to_talk
        # Specifies whether to support voice interruption. Default value: true.
        self.enable_voice_interrupt = enable_voice_interrupt
        # Specifies whether to enable graceful shutdown. Default value: false.
        # 
        # - Graceful shutdown: When the agent is stopped, it finishes broadcasting the current speech before stopping, with a maximum broadcast time of 10 seconds.
        self.graceful_shutdown = graceful_shutdown
        # The greeting message, which takes effect when joining the session. If left empty, the greeting configured in the agent template is used. Maximum length: 128 characters.
        self.greeting = greeting
        # The list of specific words or phrases that trigger conversation interruption.
        self.interrupt_words = interrupt_words
        # The maximum number of retained rounds for the LLM or MLLM historical conversation context. Default value: 10.
        self.llm_history = llm_history
        # The maximum number of retained rounds for the LLM or MLLM historical conversation context. Default value: 10.
        self.llm_history_limit = llm_history_limit
        # The system prompt for the LLM after the call starts.
        self.llm_system_prompt = llm_system_prompt
        # The maximum waiting time without interaction with the agent. If this timeout is reached, the agent goes offline. Unit: seconds. Default value: 600.
        self.max_idle_time = max_idle_time
        # Specifies whether to enable voiceprint recognition. Default value: false.
        self.use_voiceprint = use_voiceprint
        # The timeout period for the agent to close the task after the user leaves the session. Unit: seconds. Default value: 5.
        self.user_offline_timeout = user_offline_timeout
        # The timeout period for the agent to close the task if the user does not join the session. Unit: seconds. Default value: 60.
        self.user_online_timeout = user_online_timeout
        # The interruption threshold parameter. Valid values: 0 to 11. Default value: 11.
        # 
        # - 0: Disables the VAD feature.
        # - 1 to 10: A higher value indicates that it is more difficult to interrupt.
        # - 11: Significantly different from previous values, featuring lower speech damage in pre-processing and stronger anti-interference capabilities.
        self.vad_level = vad_level
        # The voice ID, which takes effect on the next sentence after modification. If left empty, the voice ID configured in the agent template is used. This parameter applies only to preset TTS. Maximum length: 64 characters. For valid values, refer to [Intelligent speech effect examples](https://help.aliyun.com/document_detail/449563.html).
        self.voice_id = voice_id
        # The list of available voices.
        self.voice_id_list = voice_id_list
        # The unique identity ID for voiceprint recognition. Default value: none.
        self.voiceprint_id = voiceprint_id
        # The volume of the agent\"s speech.
        # 
        # - If left empty: The adaptive volume mode recommended by Alibaba Cloud is used by default.
        # 
        # - If specified: Valid values are 0 to 400. Output volume = Speech output volume in the workflow × volume / 100. Examples:
        # 
        # 1. If volume is set to 0, the output volume is 0.
        #  
        # 2. If volume is set to 100, the output volume is the original volume.
        # 
        # 3. If volume is set to 200, the output volume is twice the original volume.
        self.volume = volume
        # The user instruction before the call starts, which is used for the agent to respond immediately after the call starts.
        self.wake_up_query = wake_up_query
        # The workflow override parameters. Default value: none.
        self.workflow_override_params = workflow_override_params

    def validate(self):
        if self.llm_history:
            for v1 in self.llm_history:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.asr_hot_words is not None:
            result['AsrHotWords'] = self.asr_hot_words

        if self.asr_language_id is not None:
            result['AsrLanguageId'] = self.asr_language_id

        if self.asr_max_silence is not None:
            result['AsrMaxSilence'] = self.asr_max_silence

        if self.avatar_id is not None:
            result['AvatarId'] = self.avatar_id

        if self.bailian_app_params is not None:
            result['BailianAppParams'] = self.bailian_app_params

        if self.char_break is not None:
            result['CharBreak'] = self.char_break

        if self.enable_intelligent_segment is not None:
            result['EnableIntelligentSegment'] = self.enable_intelligent_segment

        if self.enable_push_to_talk is not None:
            result['EnablePushToTalk'] = self.enable_push_to_talk

        if self.enable_voice_interrupt is not None:
            result['EnableVoiceInterrupt'] = self.enable_voice_interrupt

        if self.graceful_shutdown is not None:
            result['GracefulShutdown'] = self.graceful_shutdown

        if self.greeting is not None:
            result['Greeting'] = self.greeting

        if self.interrupt_words is not None:
            result['InterruptWords'] = self.interrupt_words

        result['LlmHistory'] = []
        if self.llm_history is not None:
            for k1 in self.llm_history:
                result['LlmHistory'].append(k1.to_map() if k1 else None)

        if self.llm_history_limit is not None:
            result['LlmHistoryLimit'] = self.llm_history_limit

        if self.llm_system_prompt is not None:
            result['LlmSystemPrompt'] = self.llm_system_prompt

        if self.max_idle_time is not None:
            result['MaxIdleTime'] = self.max_idle_time

        if self.use_voiceprint is not None:
            result['UseVoiceprint'] = self.use_voiceprint

        if self.user_offline_timeout is not None:
            result['UserOfflineTimeout'] = self.user_offline_timeout

        if self.user_online_timeout is not None:
            result['UserOnlineTimeout'] = self.user_online_timeout

        if self.vad_level is not None:
            result['VadLevel'] = self.vad_level

        if self.voice_id is not None:
            result['VoiceId'] = self.voice_id

        if self.voice_id_list is not None:
            result['VoiceIdList'] = self.voice_id_list

        if self.voiceprint_id is not None:
            result['VoiceprintId'] = self.voiceprint_id

        if self.volume is not None:
            result['Volume'] = self.volume

        if self.wake_up_query is not None:
            result['WakeUpQuery'] = self.wake_up_query

        if self.workflow_override_params is not None:
            result['WorkflowOverrideParams'] = self.workflow_override_params

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AsrHotWords') is not None:
            self.asr_hot_words = m.get('AsrHotWords')

        if m.get('AsrLanguageId') is not None:
            self.asr_language_id = m.get('AsrLanguageId')

        if m.get('AsrMaxSilence') is not None:
            self.asr_max_silence = m.get('AsrMaxSilence')

        if m.get('AvatarId') is not None:
            self.avatar_id = m.get('AvatarId')

        if m.get('BailianAppParams') is not None:
            self.bailian_app_params = m.get('BailianAppParams')

        if m.get('CharBreak') is not None:
            self.char_break = m.get('CharBreak')

        if m.get('EnableIntelligentSegment') is not None:
            self.enable_intelligent_segment = m.get('EnableIntelligentSegment')

        if m.get('EnablePushToTalk') is not None:
            self.enable_push_to_talk = m.get('EnablePushToTalk')

        if m.get('EnableVoiceInterrupt') is not None:
            self.enable_voice_interrupt = m.get('EnableVoiceInterrupt')

        if m.get('GracefulShutdown') is not None:
            self.graceful_shutdown = m.get('GracefulShutdown')

        if m.get('Greeting') is not None:
            self.greeting = m.get('Greeting')

        if m.get('InterruptWords') is not None:
            self.interrupt_words = m.get('InterruptWords')

        self.llm_history = []
        if m.get('LlmHistory') is not None:
            for k1 in m.get('LlmHistory'):
                temp_model = main_models.AIAgentTemplateConfigAvatarChat3DLlmHistory()
                self.llm_history.append(temp_model.from_map(k1))

        if m.get('LlmHistoryLimit') is not None:
            self.llm_history_limit = m.get('LlmHistoryLimit')

        if m.get('LlmSystemPrompt') is not None:
            self.llm_system_prompt = m.get('LlmSystemPrompt')

        if m.get('MaxIdleTime') is not None:
            self.max_idle_time = m.get('MaxIdleTime')

        if m.get('UseVoiceprint') is not None:
            self.use_voiceprint = m.get('UseVoiceprint')

        if m.get('UserOfflineTimeout') is not None:
            self.user_offline_timeout = m.get('UserOfflineTimeout')

        if m.get('UserOnlineTimeout') is not None:
            self.user_online_timeout = m.get('UserOnlineTimeout')

        if m.get('VadLevel') is not None:
            self.vad_level = m.get('VadLevel')

        if m.get('VoiceId') is not None:
            self.voice_id = m.get('VoiceId')

        if m.get('VoiceIdList') is not None:
            self.voice_id_list = m.get('VoiceIdList')

        if m.get('VoiceprintId') is not None:
            self.voiceprint_id = m.get('VoiceprintId')

        if m.get('Volume') is not None:
            self.volume = m.get('Volume')

        if m.get('WakeUpQuery') is not None:
            self.wake_up_query = m.get('WakeUpQuery')

        if m.get('WorkflowOverrideParams') is not None:
            self.workflow_override_params = m.get('WorkflowOverrideParams')

        return self

class AIAgentTemplateConfigAvatarChat3DLlmHistory(DaraModel):
    def __init__(
        self,
        content: str = None,
        role: str = None,
    ):
        # The actual text of the conversation content, which records the specific expression or response of the role in the conversation.
        self.content = content
        # The role of the conversation participant. Valid values:
        # 
        # - user: User.
        # 
        # - assistant: Assistant.
        # 
        # - system: System.
        # 
        # - function: Function.
        # 
        # - plugin: Plug-in.
        # 
        # - tool: Tool.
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

