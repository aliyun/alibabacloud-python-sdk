# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Any

from alibabacloud_cloud_siem20241212 import models as main_models
from darabonba.model import DaraModel

class ListResponseRuleExecutionLogsResponseBody(DaraModel):
    def __init__(
        self,
        max_results: int = None,
        next_token: str = None,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        response_rule_execution_logs: List[main_models.ListResponseRuleExecutionLogsResponseBodyResponseRuleExecutionLogs] = None,
        summary: main_models.ListResponseRuleExecutionLogsResponseBodySummary = None,
        total_count: int = None,
    ):
        # A compatibility field. The number of entries per page is subject to PageSize.
        self.max_results = max_results
        # A compatibility field. Use PageNumber to turn pages.
        self.next_token = next_token
        # The current page number, starting from 1.
        self.page_number = page_number
        # The maximum number of entries returned per page.
        self.page_size = page_size
        # The request ID.
        self.request_id = request_id
        # The execution logs on the current page.
        self.response_rule_execution_logs = response_rule_execution_logs
        # The statistics of all entries that meet the query conditions, including all pages.
        self.summary = summary
        # The total number of entries that meet the query conditions.
        self.total_count = total_count

    def validate(self):
        if self.response_rule_execution_logs:
            for v1 in self.response_rule_execution_logs:
                 if v1:
                    v1.validate()
        if self.summary:
            self.summary.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        result['ResponseRuleExecutionLogs'] = []
        if self.response_rule_execution_logs is not None:
            for k1 in self.response_rule_execution_logs:
                result['ResponseRuleExecutionLogs'].append(k1.to_map() if k1 else None)

        if self.summary is not None:
            result['Summary'] = self.summary.to_map()

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        self.response_rule_execution_logs = []
        if m.get('ResponseRuleExecutionLogs') is not None:
            for k1 in m.get('ResponseRuleExecutionLogs'):
                temp_model = main_models.ListResponseRuleExecutionLogsResponseBodyResponseRuleExecutionLogs()
                self.response_rule_execution_logs.append(temp_model.from_map(k1))

        if m.get('Summary') is not None:
            temp_model = main_models.ListResponseRuleExecutionLogsResponseBodySummary()
            self.summary = temp_model.from_map(m.get('Summary'))

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListResponseRuleExecutionLogsResponseBodySummary(DaraModel):
    def __init__(
        self,
        execute_count: int = None,
        matched: int = None,
        not_matched: int = None,
        total: int = None,
        watch_count: int = None,
    ):
        # The number of evaluations in the formal execution mode, including mismatched records.
        self.execute_count = execute_count
        # The number of matches.
        self.matched = matched
        # The number of mismatches, excluding records with evaluation errors or unknown results.
        self.not_matched = not_matched
        # The total number of evaluations.
        self.total = total
        # The number of evaluations in the monitor pattern.
        self.watch_count = watch_count

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.execute_count is not None:
            result['ExecuteCount'] = self.execute_count

        if self.matched is not None:
            result['Matched'] = self.matched

        if self.not_matched is not None:
            result['NotMatched'] = self.not_matched

        if self.total is not None:
            result['Total'] = self.total

        if self.watch_count is not None:
            result['WatchCount'] = self.watch_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ExecuteCount') is not None:
            self.execute_count = m.get('ExecuteCount')

        if m.get('Matched') is not None:
            self.matched = m.get('Matched')

        if m.get('NotMatched') is not None:
            self.not_matched = m.get('NotMatched')

        if m.get('Total') is not None:
            self.total = m.get('Total')

        if m.get('WatchCount') is not None:
            self.watch_count = m.get('WatchCount')

        return self

class ListResponseRuleExecutionLogsResponseBodyResponseRuleExecutionLogs(DaraModel):
    def __init__(
        self,
        condition_coverage: str = None,
        condition_results: List[main_models.ListResponseRuleExecutionLogsResponseBodyResponseRuleExecutionLogsConditionResults] = None,
        create_time: int = None,
        evaluation_id: str = None,
        execution_mode: str = None,
        intended_action_details: List[Any] = None,
        intended_actions: List[str] = None,
        match_result: str = None,
        reason_code: str = None,
        response_rule_id: int = None,
        source_id: str = None,
        trigger_type: str = None,
    ):
        # The completeness of condition details. Valid values:
        # 
        # - **COMPLETE**: Complete.
        # - **PARTIAL**: Only some conditions are recorded.
        # - **UNAVAILABLE**: No details are available.
        self.condition_coverage = condition_coverage
        # The evaluation results of each condition.
        self.condition_results = condition_results
        # The time when the log was generated. The value is a UNIX timestamp in milliseconds.
        self.create_time = create_time
        # The unique identifier of a single evaluation.
        self.evaluation_id = evaluation_id
        # The execution mode during evaluation. Valid values:
        # 
        # - **EXECUTE**: Formal execution.
        # - **WATCH**: Records only the evaluation results without executing actions.
        self.execution_mode = execution_mode
        # The summary of action configurations planned to be executed when matched. A maximum of 10 items are included. This list is empty when not matched.
        self.intended_action_details = intended_action_details
        # The list of action types planned to be executed when matched. This list is empty when not matched.
        self.intended_actions = intended_actions
        # The match result. Valid values:
        # 
        # - **MATCHED**: Matched.
        # - **NOT_MATCHED**: Not matched.
        # - **UNKNOWN**: Unknown.
        # - **ERROR**: Evaluation error.
        self.match_result = match_result
        # The evaluation reason code. Valid values:
        # 
        # - **CONDITION_TRUE**: The condition is met.
        # - **CONDITION_FALSE**: The condition is not met.
        # - **DEDUP_SUPPRESSED**: Blocked due to deduplication and counted as not matched.
        # - **EVALUATION_FAILED**: The evaluation failed.
        # - **MISSING_TRIGGER_CONTEXT**: The trigger context is missing.
        # - **UNKNOWN**: The reason is unknown.
        self.reason_code = reason_code
        # The ID of the automatic response rule.
        self.response_rule_id = response_rule_id
        # The alert ID or event ID.
        self.source_id = source_id
        # The trigger type. Valid values:
        # 
        # - **alert**: An alert occurred.
        # - **event**: An event occurred.
        # - **event_update**: An event was updated.
        self.trigger_type = trigger_type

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
        if self.condition_coverage is not None:
            result['ConditionCoverage'] = self.condition_coverage

        result['ConditionResults'] = []
        if self.condition_results is not None:
            for k1 in self.condition_results:
                result['ConditionResults'].append(k1.to_map() if k1 else None)

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.evaluation_id is not None:
            result['EvaluationId'] = self.evaluation_id

        if self.execution_mode is not None:
            result['ExecutionMode'] = self.execution_mode

        if self.intended_action_details is not None:
            result['IntendedActionDetails'] = self.intended_action_details

        if self.intended_actions is not None:
            result['IntendedActions'] = self.intended_actions

        if self.match_result is not None:
            result['MatchResult'] = self.match_result

        if self.reason_code is not None:
            result['ReasonCode'] = self.reason_code

        if self.response_rule_id is not None:
            result['ResponseRuleId'] = self.response_rule_id

        if self.source_id is not None:
            result['SourceId'] = self.source_id

        if self.trigger_type is not None:
            result['TriggerType'] = self.trigger_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ConditionCoverage') is not None:
            self.condition_coverage = m.get('ConditionCoverage')

        self.condition_results = []
        if m.get('ConditionResults') is not None:
            for k1 in m.get('ConditionResults'):
                temp_model = main_models.ListResponseRuleExecutionLogsResponseBodyResponseRuleExecutionLogsConditionResults()
                self.condition_results.append(temp_model.from_map(k1))

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('EvaluationId') is not None:
            self.evaluation_id = m.get('EvaluationId')

        if m.get('ExecutionMode') is not None:
            self.execution_mode = m.get('ExecutionMode')

        if m.get('IntendedActionDetails') is not None:
            self.intended_action_details = m.get('IntendedActionDetails')

        if m.get('IntendedActions') is not None:
            self.intended_actions = m.get('IntendedActions')

        if m.get('MatchResult') is not None:
            self.match_result = m.get('MatchResult')

        if m.get('ReasonCode') is not None:
            self.reason_code = m.get('ReasonCode')

        if m.get('ResponseRuleId') is not None:
            self.response_rule_id = m.get('ResponseRuleId')

        if m.get('SourceId') is not None:
            self.source_id = m.get('SourceId')

        if m.get('TriggerType') is not None:
            self.trigger_type = m.get('TriggerType')

        return self

class ListResponseRuleExecutionLogsResponseBodyResponseRuleExecutionLogsConditionResults(DaraModel):
    def __init__(
        self,
        actual: Any = None,
        expected: Any = None,
        input_index: int = None,
        item_id: int = None,
        key: str = None,
        operator: str = None,
        redacted: bool = None,
        result: str = None,
        truncated: bool = None,
        value_stage: str = None,
    ):
        # The actual value recorded during evaluation. For the value stage, see ValueStage.
        self.actual = actual
        # The expected value set by the rule.
        self.expected = expected
        # The index of the input record, starting from 0.
        self.input_index = input_index
        # The ID of the condition item.
        self.item_id = item_id
        # The name of the field referenced by the condition.
        self.key = key
        # The comparison operator. "equals" indicates equality.
        self.operator = operator
        # Specifies whether the condition details are desensitized. Valid values:
        # 
        # - **true**: Sensitive content is masked.
        # - **false**: Sensitive content is not masked.
        self.redacted = redacted
        # The condition evaluation result. Valid values:
        # 
        # - **TRUE**: The condition is met.
        # - **FALSE**: The condition is not met.
        # - **NOT_EVALUATED**: Not evaluated.
        # - **UNKNOWN**: Unknown.
        # - **ERROR**: Evaluation error.
        self.result = result
        # Specifies whether the condition details are truncated. Valid values:
        # 
        # - **true**: Truncated.
        # - **false**: Not truncated.
        self.truncated = truncated
        # The value stage. Valid values:
        # 
        # - **NORMALIZED_INPUT**: The normalized input value.
        # - **ENGINE_OPERAND**: The actual value compared by the engine.
        # - **NOT_EVALUATED**: The condition was not evaluated.
        self.value_stage = value_stage

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.actual is not None:
            result['Actual'] = self.actual

        if self.expected is not None:
            result['Expected'] = self.expected

        if self.input_index is not None:
            result['InputIndex'] = self.input_index

        if self.item_id is not None:
            result['ItemId'] = self.item_id

        if self.key is not None:
            result['Key'] = self.key

        if self.operator is not None:
            result['Operator'] = self.operator

        if self.redacted is not None:
            result['Redacted'] = self.redacted

        if self.result is not None:
            result['Result'] = self.result

        if self.truncated is not None:
            result['Truncated'] = self.truncated

        if self.value_stage is not None:
            result['ValueStage'] = self.value_stage

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Actual') is not None:
            self.actual = m.get('Actual')

        if m.get('Expected') is not None:
            self.expected = m.get('Expected')

        if m.get('InputIndex') is not None:
            self.input_index = m.get('InputIndex')

        if m.get('ItemId') is not None:
            self.item_id = m.get('ItemId')

        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Operator') is not None:
            self.operator = m.get('Operator')

        if m.get('Redacted') is not None:
            self.redacted = m.get('Redacted')

        if m.get('Result') is not None:
            self.result = m.get('Result')

        if m.get('Truncated') is not None:
            self.truncated = m.get('Truncated')

        if m.get('ValueStage') is not None:
            self.value_stage = m.get('ValueStage')

        return self

