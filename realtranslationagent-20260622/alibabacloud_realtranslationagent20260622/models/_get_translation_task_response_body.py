# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict

from alibabacloud_realtranslationagent20260622 import models as main_models
from darabonba.model import DaraModel

class GetTranslationTaskResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.GetTranslationTaskResponseBodyData = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The response code.
        self.code = code
        # The business data.
        self.data = data
        # The response message.
        self.message = message
        # The request ID.
        self.request_id = request_id
        # Indicates whether the request is successful.
        self.success = success

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Data') is not None:
            temp_model = main_models.GetTranslationTaskResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class GetTranslationTaskResponseBodyData(DaraModel):
    def __init__(
        self,
        agent_request_id: str = None,
        agent_session_id: str = None,
        agent_trace_id: str = None,
        base_task_id: str = None,
        config: main_models.GetTranslationTaskResponseBodyDataConfig = None,
        cost_credits: float = None,
        cost_time: int = None,
        credits_deducted: bool = None,
        error_message: str = None,
        estimated_cost_credits: float = None,
        estimated_time: int = None,
        extracted_terms: List[main_models.GetTranslationTaskResponseBodyDataExtractedTerms] = None,
        failure_code: str = None,
        file_format: str = None,
        file_name: str = None,
        finished_at: str = None,
        fonts: Dict[str, List[str]] = None,
        full_preview_allowed: bool = None,
        org_id: str = None,
        original_file_name: str = None,
        page_count: int = None,
        progress: int = None,
        status: str = None,
        task_id: str = None,
        task_type: str = None,
        word_count: int = None,
        work_space_id: str = None,
    ):
        # The request ID of the agent platform for document body translation. This value is empty if not obtained. It is different from the RequestId of the current query.
        self.agent_request_id = agent_request_id
        # The session ID of the agent used for document body translation. This value is empty if not obtained.
        self.agent_session_id = agent_session_id
        # The trace ID of the agent platform for document body translation. This value is empty if not obtained.
        self.agent_trace_id = agent_trace_id
        # The ID of the previously submitted translation task. This parameter is passed when a translation task is resubmitted.
        self.base_task_id = base_task_id
        # The translation configuration.
        self.config = config
        # The number of credits consumed by the current task.
        self.cost_credits = cost_credits
        # The time consumed in milliseconds.
        self.cost_time = cost_time
        # Specifies whether the credits for the task have been confirmed and deducted.
        self.credits_deducted = credits_deducted
        # The error message when the task fails.
        self.error_message = error_message
        # The estimated number of credits to be consumed.
        self.estimated_cost_credits = estimated_cost_credits
        # The estimated translation time in **seconds**.
        self.estimated_time = estimated_time
        # The terms used in the current task.
        self.extracted_terms = extracted_terms
        # The failure code. This parameter has a value only when the task is blocked due to no human voice detected. The value is VIDEO_NO_SPEECH.
        self.failure_code = failure_code
        # The parsed file format.
        self.file_format = file_format
        # The file name.
        self.file_name = file_name
        # The task completion time. The value is a 13-digit timestamp.
        self.finished_at = finished_at
        # The languages that support font modification and their corresponding font lists. The key of the map indicates the language. Currently supported languages include English, French, Indonesian, and Japanese.
        self.fonts = fonts
        # Specifies whether a full preview of the translated text is allowed. In scenarios such as free retranslation, a full preview is allowed even if no fees have been deducted.
        self.full_preview_allowed = full_preview_allowed
        # The ID of the organization.
        self.org_id = org_id
        # The source file URL.
        self.original_file_name = original_file_name
        # The page count of the uploaded file.
        self.page_count = page_count
        # The progress percentage.
        self.progress = progress
        # The task status.
        self.status = status
        # The ID of the translation task.
        self.task_id = task_id
        # The task type. Valid values:
        # - DOCUMENT: Document.
        self.task_type = task_type
        # The word count of the uploaded document.
        self.word_count = word_count
        # The ID of the workspace.
        self.work_space_id = work_space_id

    def validate(self):
        if self.config:
            self.config.validate()
        if self.extracted_terms:
            for v1 in self.extracted_terms:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_request_id is not None:
            result['AgentRequestId'] = self.agent_request_id

        if self.agent_session_id is not None:
            result['AgentSessionId'] = self.agent_session_id

        if self.agent_trace_id is not None:
            result['AgentTraceId'] = self.agent_trace_id

        if self.base_task_id is not None:
            result['BaseTaskId'] = self.base_task_id

        if self.config is not None:
            result['Config'] = self.config.to_map()

        if self.cost_credits is not None:
            result['CostCredits'] = self.cost_credits

        if self.cost_time is not None:
            result['CostTime'] = self.cost_time

        if self.credits_deducted is not None:
            result['CreditsDeducted'] = self.credits_deducted

        if self.error_message is not None:
            result['ErrorMessage'] = self.error_message

        if self.estimated_cost_credits is not None:
            result['EstimatedCostCredits'] = self.estimated_cost_credits

        if self.estimated_time is not None:
            result['EstimatedTime'] = self.estimated_time

        result['ExtractedTerms'] = []
        if self.extracted_terms is not None:
            for k1 in self.extracted_terms:
                result['ExtractedTerms'].append(k1.to_map() if k1 else None)

        if self.failure_code is not None:
            result['FailureCode'] = self.failure_code

        if self.file_format is not None:
            result['FileFormat'] = self.file_format

        if self.file_name is not None:
            result['FileName'] = self.file_name

        if self.finished_at is not None:
            result['FinishedAt'] = self.finished_at

        if self.fonts is not None:
            result['Fonts'] = self.fonts

        if self.full_preview_allowed is not None:
            result['FullPreviewAllowed'] = self.full_preview_allowed

        if self.org_id is not None:
            result['OrgId'] = self.org_id

        if self.original_file_name is not None:
            result['OriginalFileName'] = self.original_file_name

        if self.page_count is not None:
            result['PageCount'] = self.page_count

        if self.progress is not None:
            result['Progress'] = self.progress

        if self.status is not None:
            result['Status'] = self.status

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        if self.task_type is not None:
            result['TaskType'] = self.task_type

        if self.word_count is not None:
            result['WordCount'] = self.word_count

        if self.work_space_id is not None:
            result['WorkSpaceId'] = self.work_space_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AgentRequestId') is not None:
            self.agent_request_id = m.get('AgentRequestId')

        if m.get('AgentSessionId') is not None:
            self.agent_session_id = m.get('AgentSessionId')

        if m.get('AgentTraceId') is not None:
            self.agent_trace_id = m.get('AgentTraceId')

        if m.get('BaseTaskId') is not None:
            self.base_task_id = m.get('BaseTaskId')

        if m.get('Config') is not None:
            temp_model = main_models.GetTranslationTaskResponseBodyDataConfig()
            self.config = temp_model.from_map(m.get('Config'))

        if m.get('CostCredits') is not None:
            self.cost_credits = m.get('CostCredits')

        if m.get('CostTime') is not None:
            self.cost_time = m.get('CostTime')

        if m.get('CreditsDeducted') is not None:
            self.credits_deducted = m.get('CreditsDeducted')

        if m.get('ErrorMessage') is not None:
            self.error_message = m.get('ErrorMessage')

        if m.get('EstimatedCostCredits') is not None:
            self.estimated_cost_credits = m.get('EstimatedCostCredits')

        if m.get('EstimatedTime') is not None:
            self.estimated_time = m.get('EstimatedTime')

        self.extracted_terms = []
        if m.get('ExtractedTerms') is not None:
            for k1 in m.get('ExtractedTerms'):
                temp_model = main_models.GetTranslationTaskResponseBodyDataExtractedTerms()
                self.extracted_terms.append(temp_model.from_map(k1))

        if m.get('FailureCode') is not None:
            self.failure_code = m.get('FailureCode')

        if m.get('FileFormat') is not None:
            self.file_format = m.get('FileFormat')

        if m.get('FileName') is not None:
            self.file_name = m.get('FileName')

        if m.get('FinishedAt') is not None:
            self.finished_at = m.get('FinishedAt')

        if m.get('Fonts') is not None:
            self.fonts = m.get('Fonts')

        if m.get('FullPreviewAllowed') is not None:
            self.full_preview_allowed = m.get('FullPreviewAllowed')

        if m.get('OrgId') is not None:
            self.org_id = m.get('OrgId')

        if m.get('OriginalFileName') is not None:
            self.original_file_name = m.get('OriginalFileName')

        if m.get('PageCount') is not None:
            self.page_count = m.get('PageCount')

        if m.get('Progress') is not None:
            self.progress = m.get('Progress')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        if m.get('TaskType') is not None:
            self.task_type = m.get('TaskType')

        if m.get('WordCount') is not None:
            self.word_count = m.get('WordCount')

        if m.get('WorkSpaceId') is not None:
            self.work_space_id = m.get('WorkSpaceId')

        return self

class GetTranslationTaskResponseBodyDataExtractedTerms(DaraModel):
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

class GetTranslationTaskResponseBodyDataConfig(DaraModel):
    def __init__(
        self,
        security_level: str = None,
        source_language: str = None,
        style: str = None,
        target_language: str = None,
        template: str = None,
        video_output: main_models.GetTranslationTaskResponseBodyDataConfigVideoOutput = None,
    ):
        # The confidentiality level. Valid values:
        # - public: Standard confidentiality.
        self.security_level = security_level
        # The source language of the file.
        self.source_language = source_language
        # The translation style. This parameter takes effect only when the translated file is a PPT file. Valid values:
        # - normal: Standard. The original information is fully preserved.
        # - minimal: Concise. The information is more concise and the layout is more visually appealing.
        self.style = style
        # The target language.
        self.target_language = target_language
        # The translation template. Valid values:
        # - common: General.
        self.template = template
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
        if self.security_level is not None:
            result['SecurityLevel'] = self.security_level

        if self.source_language is not None:
            result['SourceLanguage'] = self.source_language

        if self.style is not None:
            result['Style'] = self.style

        if self.target_language is not None:
            result['TargetLanguage'] = self.target_language

        if self.template is not None:
            result['Template'] = self.template

        if self.video_output is not None:
            result['VideoOutput'] = self.video_output.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('SecurityLevel') is not None:
            self.security_level = m.get('SecurityLevel')

        if m.get('SourceLanguage') is not None:
            self.source_language = m.get('SourceLanguage')

        if m.get('Style') is not None:
            self.style = m.get('Style')

        if m.get('TargetLanguage') is not None:
            self.target_language = m.get('TargetLanguage')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('VideoOutput') is not None:
            temp_model = main_models.GetTranslationTaskResponseBodyDataConfigVideoOutput()
            self.video_output = temp_model.from_map(m.get('VideoOutput'))

        return self

class GetTranslationTaskResponseBodyDataConfigVideoOutput(DaraModel):
    def __init__(
        self,
        custom_subtitle_cue_count: int = None,
        custom_subtitle_enabled: bool = None,
        dubbing_enabled: bool = None,
        lip_sync_enabled: bool = None,
        source_subtitle_erased: bool = None,
        subtitle_content: str = None,
        subtitle_enabled: bool = None,
        subtitle_file_enabled: bool = None,
        subtitle_position: str = None,
    ):
        # The number of custom subtitle cues. This parameter is returned only when custom subtitles are enabled.
        self.custom_subtitle_cue_count = custom_subtitle_cue_count
        # Specifies whether custom subtitles are used.
        self.custom_subtitle_enabled = custom_subtitle_enabled
        # Specifies whether to generate dubbing in the target language.
        self.dubbing_enabled = dubbing_enabled
        # Specifies whether lip sync is enabled for the current task.
        self.lip_sync_enabled = lip_sync_enabled
        # Specifies whether to erase the original subtitles in the video.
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
        if self.custom_subtitle_cue_count is not None:
            result['CustomSubtitleCueCount'] = self.custom_subtitle_cue_count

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
        if m.get('CustomSubtitleCueCount') is not None:
            self.custom_subtitle_cue_count = m.get('CustomSubtitleCueCount')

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

