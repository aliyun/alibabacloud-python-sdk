# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_realtranslationagent20260622 import models as main_models
from darabonba.model import DaraModel

class SubmitTranslationTaskRequest(DaraModel):
    def __init__(
        self,
        apikey: str = None,
        base_task_id: str = None,
        config: main_models.SubmitTranslationTaskRequestConfig = None,
        custom_terms: List[main_models.SubmitTranslationTaskRequestCustomTerms] = None,
        task_id: str = None,
        use_new_commercial_flow: bool = None,
    ):
        # The API key that represents the identity of member accounts. You can obtain the API key from the Machine Translation console.
        self.apikey = apikey
        # The ID of a previously submitted translation task. Pass this parameter when you resubmit a translation task.
        # - You must specify either this parameter or TaskId.
        self.base_task_id = base_task_id
        # The translation configuration.
        # 
        # This parameter is required.
        self.config = config
        # The custom terms.
        # >Notice: Custom terms are for reference only. The actual translation results may vary. The final output shall prevail.</notice>
        self.custom_terms = custom_terms
        # The translation task ID.
        # - The task ID obtained from the UploadTranslationFile operation.
        # - You must specify either this parameter or BaseTaskId.
        self.task_id = task_id
        # Specifies whether to use the new commercial billing. If you set this parameter to true, members without bound seats are allowed to submit translations, and billing occurs when the download link for the translated text is obtained for the first time. If you set this parameter to false or do not pass this parameter, the legacy billing method is used.
        self.use_new_commercial_flow = use_new_commercial_flow

    def validate(self):
        if self.config:
            self.config.validate()
        if self.custom_terms:
            for v1 in self.custom_terms:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.apikey is not None:
            result['APIKey'] = self.apikey

        if self.base_task_id is not None:
            result['BaseTaskId'] = self.base_task_id

        if self.config is not None:
            result['Config'] = self.config.to_map()

        result['CustomTerms'] = []
        if self.custom_terms is not None:
            for k1 in self.custom_terms:
                result['CustomTerms'].append(k1.to_map() if k1 else None)

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        if self.use_new_commercial_flow is not None:
            result['UseNewCommercialFlow'] = self.use_new_commercial_flow

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('APIKey') is not None:
            self.apikey = m.get('APIKey')

        if m.get('BaseTaskId') is not None:
            self.base_task_id = m.get('BaseTaskId')

        if m.get('Config') is not None:
            temp_model = main_models.SubmitTranslationTaskRequestConfig()
            self.config = temp_model.from_map(m.get('Config'))

        self.custom_terms = []
        if m.get('CustomTerms') is not None:
            for k1 in m.get('CustomTerms'):
                temp_model = main_models.SubmitTranslationTaskRequestCustomTerms()
                self.custom_terms.append(temp_model.from_map(k1))

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        if m.get('UseNewCommercialFlow') is not None:
            self.use_new_commercial_flow = m.get('UseNewCommercialFlow')

        return self

class SubmitTranslationTaskRequestCustomTerms(DaraModel):
    def __init__(
        self,
        source_term: str = None,
        target_term: str = None,
    ):
        # The source term.
        self.source_term = source_term
        # The target term.
        self.target_term = target_term

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.source_term is not None:
            result['SourceTerm'] = self.source_term

        if self.target_term is not None:
            result['TargetTerm'] = self.target_term

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('SourceTerm') is not None:
            self.source_term = m.get('SourceTerm')

        if m.get('TargetTerm') is not None:
            self.target_term = m.get('TargetTerm')

        return self

class SubmitTranslationTaskRequestConfig(DaraModel):
    def __init__(
        self,
        agent: str = None,
        agent_id: str = None,
        font: str = None,
        source_language: str = None,
        style: str = None,
        target_language: str = None,
        video_output: main_models.SubmitTranslationTaskRequestConfigVideoOutput = None,
    ):
        # The agent ID explicitly passed to the Agent Console platform.
        self.agent = agent
        # The agent ID explicitly passed to the Agent Console platform.
        self.agent_id = agent_id
        # The font.
        # - For a new task, obtain the font from the UploadTranslationFile operation.
        # - For a historical task that is resubmitted for translation, obtain the font from the GetTranslationTask operation.
        self.font = font
        # The source language of the file.
        # 
        # This parameter is required.
        self.source_language = source_language
        # The translation style. This parameter takes effect only when the file to be translated is a PPT file.
        self.style = style
        # The target language.
        # 
        # This parameter is required.
        self.target_language = target_language
        # The video subtitle and dubbing options. This parameter takes effect only for video tasks.
        self.video_output = video_output

    def validate(self):
        if self.video_output:
            self.video_output.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent is not None:
            result['Agent'] = self.agent

        if self.agent_id is not None:
            result['AgentId'] = self.agent_id

        if self.font is not None:
            result['Font'] = self.font

        if self.source_language is not None:
            result['SourceLanguage'] = self.source_language

        if self.style is not None:
            result['Style'] = self.style

        if self.target_language is not None:
            result['TargetLanguage'] = self.target_language

        if self.video_output is not None:
            result['VideoOutput'] = self.video_output.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Agent') is not None:
            self.agent = m.get('Agent')

        if m.get('AgentId') is not None:
            self.agent_id = m.get('AgentId')

        if m.get('Font') is not None:
            self.font = m.get('Font')

        if m.get('SourceLanguage') is not None:
            self.source_language = m.get('SourceLanguage')

        if m.get('Style') is not None:
            self.style = m.get('Style')

        if m.get('TargetLanguage') is not None:
            self.target_language = m.get('TargetLanguage')

        if m.get('VideoOutput') is not None:
            temp_model = main_models.SubmitTranslationTaskRequestConfigVideoOutput()
            self.video_output = temp_model.from_map(m.get('VideoOutput'))

        return self

class SubmitTranslationTaskRequestConfigVideoOutput(DaraModel):
    def __init__(
        self,
        custom_subtitle_enabled: bool = None,
        dubbing_enabled: bool = None,
        lip_sync_enabled: bool = None,
        source_subtitle_erased: bool = None,
        subtitle_content: str = None,
        subtitle_enabled: bool = None,
        subtitle_file_enabled: bool = None,
        subtitle_position: str = None,
    ):
        # Specifies whether to use custom subtitles.
        self.custom_subtitle_enabled = custom_subtitle_enabled
        # Specifies whether to generate dubbing for the translated text.
        self.dubbing_enabled = dubbing_enabled
        # Specifies whether to enable lip sync.
        self.lip_sync_enabled = lip_sync_enabled
        # Specifies whether to erase the subtitles in the original video.
        self.source_subtitle_erased = source_subtitle_erased
        # Specifies whether to display only the translated text or bilingual subtitles.
        self.subtitle_content = subtitle_content
        # Specifies whether to display subtitles on the screen.
        self.subtitle_enabled = subtitle_enabled
        # Specifies whether to deliver additional SRT and ASS subtitle files.
        self.subtitle_file_enabled = subtitle_file_enabled
        # The position of the subtitles.
        self.subtitle_position = subtitle_position

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.custom_subtitle_enabled is not None:
            result['CustomSubtitleEnabled'] = self.custom_subtitle_enabled

        if self.dubbing_enabled is not None:
            result['DubbingEnabled'] = self.dubbing_enabled

        if self.lip_sync_enabled is not None:
            result['LipSyncEnabled'] = self.lip_sync_enabled

        if self.source_subtitle_erased is not None:
            result['SourceSubtitleErased'] = self.source_subtitle_erased

        if self.subtitle_content is not None:
            result['SubtitleContent'] = self.subtitle_content

        if self.subtitle_enabled is not None:
            result['SubtitleEnabled'] = self.subtitle_enabled

        if self.subtitle_file_enabled is not None:
            result['SubtitleFileEnabled'] = self.subtitle_file_enabled

        if self.subtitle_position is not None:
            result['SubtitlePosition'] = self.subtitle_position

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CustomSubtitleEnabled') is not None:
            self.custom_subtitle_enabled = m.get('CustomSubtitleEnabled')

        if m.get('DubbingEnabled') is not None:
            self.dubbing_enabled = m.get('DubbingEnabled')

        if m.get('LipSyncEnabled') is not None:
            self.lip_sync_enabled = m.get('LipSyncEnabled')

        if m.get('SourceSubtitleErased') is not None:
            self.source_subtitle_erased = m.get('SourceSubtitleErased')

        if m.get('SubtitleContent') is not None:
            self.subtitle_content = m.get('SubtitleContent')

        if m.get('SubtitleEnabled') is not None:
            self.subtitle_enabled = m.get('SubtitleEnabled')

        if m.get('SubtitleFileEnabled') is not None:
            self.subtitle_file_enabled = m.get('SubtitleFileEnabled')

        if m.get('SubtitlePosition') is not None:
            self.subtitle_position = m.get('SubtitlePosition')

        return self

