# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Any

from alibabacloud_cloud_siem20241212 import models as main_models
from darabonba.model import DaraModel

class ValidateResponseRuleResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ValidateResponseRuleResponseBodyData = None,
        request_id: str = None,
    ):
        # The simulation statistics and individual results.
        self.data = data
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            temp_model = main_models.ValidateResponseRuleResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class ValidateResponseRuleResponseBodyData(DaraModel):
    def __init__(
        self,
        base_content_hash: str = None,
        captured_at: int = None,
        content_hash: str = None,
        coverage: str = None,
        engine: str = None,
        has_more: bool = None,
        input_normalization_mode: str = None,
        kind: str = None,
        matched_count: int = None,
        not_matched_count: int = None,
        results: List[main_models.ValidateResponseRuleResponseBodyDataResults] = None,
        rule_id: str = None,
        sample_count: int = None,
        samples: List[Any] = None,
        source_state: str = None,
        sources: List[main_models.ValidateResponseRuleResponseBodyDataSources] = None,
        unknown_count: int = None,
    ):
        # The hash of the rule configuration before temporary adjustments. This parameter can be empty when you simulate a new rule.
        self.base_content_hash = base_content_hash
        # The time when the source snapshot is read. The value is a UNIX timestamp in milliseconds.
        self.captured_at = captured_at
        # The hash of the rule configuration used in this simulation.
        self.content_hash = content_hash
        # The simulation coverage.
        # 
        # - **COMPLETE_SELECTED_INPUT**: All selected inputs are covered.
        # - **PARTIAL**: Only some inputs are covered.
        self.coverage = coverage
        # The simulation engine. backend indicates the server-side rule engine.
        self.engine = engine
        # Specifies whether any samples are excluded from the simulation due to quantity limits.
        # 
        # - **true**: Yes.
        # - **false**: No.
        self.has_more = has_more
        # The sample field parsing mode.
        # 
        # - **PRESERVE_EXPLICIT_KEYS**: Retains the original field names.
        # - **LEGACY_JSONPATH**: Parses fields by using JSONPath.
        self.input_normalization_mode = input_normalization_mode
        # The result type. The value is fixed as SIMULATION, which indicates simulation.
        self.kind = kind
        # The number of matched samples.
        self.matched_count = matched_count
        # The number of unmatched samples.
        self.not_matched_count = not_matched_count
        # The individual simulation results. An UNKNOWN record is also returned for sources without available samples.
        self.results = results
        # The ID of the saved rule. This parameter can be empty when you simulate a new rule.
        self.rule_id = rule_id
        # The number of samples involved in the simulation.
        self.sample_count = sample_count
        # The list of normalized samples. This parameter is returned only when ReturnSamples is set to true.
        self.samples = samples
        # The sample source.
        # 
        # - **CALLER_NORMALIZED_INPUT**: Normalized samples passed by the caller.
        # - **CURRENT_STORED_SNAPSHOT**: Current snapshot read by source ID.
        self.source_state = source_state
        # The list of results for retrieving samples by source ID.
        self.sources = sources
        # The number of results that cannot be determined, including sources that failed to provide samples.
        self.unknown_count = unknown_count

    def validate(self):
        if self.results:
            for v1 in self.results:
                 if v1:
                    v1.validate()
        if self.sources:
            for v1 in self.sources:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.base_content_hash is not None:
            result['BaseContentHash'] = self.base_content_hash

        if self.captured_at is not None:
            result['CapturedAt'] = self.captured_at

        if self.content_hash is not None:
            result['ContentHash'] = self.content_hash

        if self.coverage is not None:
            result['Coverage'] = self.coverage

        if self.engine is not None:
            result['Engine'] = self.engine

        if self.has_more is not None:
            result['HasMore'] = self.has_more

        if self.input_normalization_mode is not None:
            result['InputNormalizationMode'] = self.input_normalization_mode

        if self.kind is not None:
            result['Kind'] = self.kind

        if self.matched_count is not None:
            result['MatchedCount'] = self.matched_count

        if self.not_matched_count is not None:
            result['NotMatchedCount'] = self.not_matched_count

        result['Results'] = []
        if self.results is not None:
            for k1 in self.results:
                result['Results'].append(k1.to_map() if k1 else None)

        if self.rule_id is not None:
            result['RuleId'] = self.rule_id

        if self.sample_count is not None:
            result['SampleCount'] = self.sample_count

        if self.samples is not None:
            result['Samples'] = self.samples

        if self.source_state is not None:
            result['SourceState'] = self.source_state

        result['Sources'] = []
        if self.sources is not None:
            for k1 in self.sources:
                result['Sources'].append(k1.to_map() if k1 else None)

        if self.unknown_count is not None:
            result['UnknownCount'] = self.unknown_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BaseContentHash') is not None:
            self.base_content_hash = m.get('BaseContentHash')

        if m.get('CapturedAt') is not None:
            self.captured_at = m.get('CapturedAt')

        if m.get('ContentHash') is not None:
            self.content_hash = m.get('ContentHash')

        if m.get('Coverage') is not None:
            self.coverage = m.get('Coverage')

        if m.get('Engine') is not None:
            self.engine = m.get('Engine')

        if m.get('HasMore') is not None:
            self.has_more = m.get('HasMore')

        if m.get('InputNormalizationMode') is not None:
            self.input_normalization_mode = m.get('InputNormalizationMode')

        if m.get('Kind') is not None:
            self.kind = m.get('Kind')

        if m.get('MatchedCount') is not None:
            self.matched_count = m.get('MatchedCount')

        if m.get('NotMatchedCount') is not None:
            self.not_matched_count = m.get('NotMatchedCount')

        self.results = []
        if m.get('Results') is not None:
            for k1 in m.get('Results'):
                temp_model = main_models.ValidateResponseRuleResponseBodyDataResults()
                self.results.append(temp_model.from_map(k1))

        if m.get('RuleId') is not None:
            self.rule_id = m.get('RuleId')

        if m.get('SampleCount') is not None:
            self.sample_count = m.get('SampleCount')

        if m.get('Samples') is not None:
            self.samples = m.get('Samples')

        if m.get('SourceState') is not None:
            self.source_state = m.get('SourceState')

        self.sources = []
        if m.get('Sources') is not None:
            for k1 in m.get('Sources'):
                temp_model = main_models.ValidateResponseRuleResponseBodyDataSources()
                self.sources.append(temp_model.from_map(k1))

        if m.get('UnknownCount') is not None:
            self.unknown_count = m.get('UnknownCount')

        return self

class ValidateResponseRuleResponseBodyDataSources(DaraModel):
    def __init__(
        self,
        reason_code: str = None,
        record_count: int = None,
        source_id: str = None,
        status: str = None,
    ):
        # The reason code for sample retrieval.
        # 
        # - **PRODUCTION_INPUT_PREPARATION**: Prepares samples in the same way as during rule execution.
        # - **BOUNDED_SAMPLE_LIMIT**: The maximum number of samples is reached.
        # - **SOURCE_UNAVAILABLE**: The source is unavailable.
        self.reason_code = reason_code
        # The number of samples provided by the source.
        self.record_count = record_count
        # The alert ID or event ID.
        self.source_id = source_id
        # The availability status of the sample.
        # 
        # - **AVAILABLE**: Available.
        # - **PARTIAL**: Partially available.
        # - **UNAVAILABLE**: Unavailable.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.reason_code is not None:
            result['ReasonCode'] = self.reason_code

        if self.record_count is not None:
            result['RecordCount'] = self.record_count

        if self.source_id is not None:
            result['SourceId'] = self.source_id

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ReasonCode') is not None:
            self.reason_code = m.get('ReasonCode')

        if m.get('RecordCount') is not None:
            self.record_count = m.get('RecordCount')

        if m.get('SourceId') is not None:
            self.source_id = m.get('SourceId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

class ValidateResponseRuleResponseBodyDataResults(DaraModel):
    def __init__(
        self,
        condition_results: List[main_models.ValidateResponseRuleResponseBodyDataResultsConditionResults] = None,
        eligibility: str = None,
        intended_actions: List[str] = None,
        reason_code: str = None,
        result: str = None,
        sample_index: int = None,
        source_index: int = None,
    ):
        # The evaluation results of each condition.
        self.condition_results = condition_results
        # The evaluation result of the action execution condition.
        # 
        # - **DRAFT_NOT_SAVED**: The rule is not saved.
        # - **RULE_DISABLED**: The rule is disabled.
        # - **WATCH_ONLY**: The rule is in the monitor pattern.
        # - **EXECUTION_NOT_VERIFIED**: Matched, but the action execution is not authenticated.
        # - **CONDITION_NOT_MATCHED**: The condition is not matched.
        # - **CONDITION_UNKNOWN**: It cannot be determined whether the condition is met.
        self.eligibility = eligibility
        # The list of action types configured in the rule. This parameter may also be returned when the rule is not matched.
        self.intended_actions = intended_actions
        # The reason code for the simulation.
        # 
        # - **BACKEND_CONDITION_EVALUATED**: The condition evaluation is completed.
        # - **ACTION_COMPATIBILITY_NOT_EVALUATED**: The action type is missing.
        # - **REGEXP_RUNTIME_NOT_BOUNDED**: The regular expression is not executed during simulation.
        # - **UPDATE_TRIGGER_CONTEXT_UNAVAILABLE**: The event update context is missing.
        # - **MISSING_NORMALIZED_INPUT**: The sample is missing required fields.
        # - **ENGINE_RESULT_UNKNOWN**: The engine cannot determine the result.
        # - **EVALUATION_FAILED**: The evaluation failed.
        # - **SOURCE_UNAVAILABLE**: The source is unavailable.
        self.reason_code = reason_code
        # The simulation result.
        # 
        # - **MATCHED**: Matched.
        # - **NOT_MATCHED**: Not matched.
        # - **UNKNOWN**: Unknown.
        self.result = result
        # The sample index, starting from 0. The value is -1 when the source has no available samples.
        self.sample_index = sample_index
        # The source index in Sources, starting from 0. This parameter is returned only when you simulate by source ID.
        self.source_index = source_index

    def validate(self):
        if self.condition_results:
            for v1 in self.condition_results:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['ConditionResults'] = []
        if self.condition_results is not None:
            for k1 in self.condition_results:
                result['ConditionResults'].append(k1.to_map() if k1 else None)

        if self.eligibility is not None:
            result['Eligibility'] = self.eligibility

        if self.intended_actions is not None:
            result['IntendedActions'] = self.intended_actions

        if self.reason_code is not None:
            result['ReasonCode'] = self.reason_code

        if self.result is not None:
            result['Result'] = self.result

        if self.sample_index is not None:
            result['SampleIndex'] = self.sample_index

        if self.source_index is not None:
            result['SourceIndex'] = self.source_index

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.condition_results = []
        if m.get('ConditionResults') is not None:
            for k1 in m.get('ConditionResults'):
                temp_model = main_models.ValidateResponseRuleResponseBodyDataResultsConditionResults()
                self.condition_results.append(temp_model.from_map(k1))

        if m.get('Eligibility') is not None:
            self.eligibility = m.get('Eligibility')

        if m.get('IntendedActions') is not None:
            self.intended_actions = m.get('IntendedActions')

        if m.get('ReasonCode') is not None:
            self.reason_code = m.get('ReasonCode')

        if m.get('Result') is not None:
            self.result = m.get('Result')

        if m.get('SampleIndex') is not None:
            self.sample_index = m.get('SampleIndex')

        if m.get('SourceIndex') is not None:
            self.source_index = m.get('SourceIndex')

        return self

class ValidateResponseRuleResponseBodyDataResultsConditionResults(DaraModel):
    def __init__(
        self,
        path: str = None,
        reason_code: str = None,
        result: str = None,
    ):
        # The path of the condition in the expression. The array index starts from 0.
        self.path = path
        # The reason code for the condition evaluation.
        # 
        # - **BACKEND_CONDITION_EVALUATED**: The evaluation is completed.
        # - **ENGINE_SHORT_CIRCUIT_OR_INPUT_UNAVAILABLE**: Logic short-circuit or input unavailable.
        # - **CONDITION_EVALUATION_UNAVAILABLE**: The condition cannot be evaluated.
        self.reason_code = reason_code
        # The condition evaluation result.
        # 
        # - **TRUE**: The condition is met.
        # - **FALSE**: The condition is not met.
        # - **NOT_EVALUATED**: Not evaluated.
        # - **UNKNOWN**: Unknown.
        self.result = result

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.path is not None:
            result['Path'] = self.path

        if self.reason_code is not None:
            result['ReasonCode'] = self.reason_code

        if self.result is not None:
            result['Result'] = self.result

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Path') is not None:
            self.path = m.get('Path')

        if m.get('ReasonCode') is not None:
            self.reason_code = m.get('ReasonCode')

        if m.get('Result') is not None:
            self.result = m.get('Result')

        return self

