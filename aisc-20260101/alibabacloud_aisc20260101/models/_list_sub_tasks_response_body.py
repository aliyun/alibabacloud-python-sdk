# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_aisc20260101 import models as main_models
from darabonba.model import DaraModel

class ListSubTasksResponseBody(DaraModel):
    def __init__(
        self,
        data: List[main_models.ListSubTasksResponseBodyData] = None,
        page_info: main_models.ListSubTasksResponseBodyPageInfo = None,
        request_id: str = None,
    ):
        # The list of task results.
        self.data = data
        # The pagination information.
        self.page_info = page_info
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.data:
            for v1 in self.data:
                 if v1:
                    v1.validate()
        if self.page_info:
            self.page_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Data'] = []
        if self.data is not None:
            for k1 in self.data:
                result['Data'].append(k1.to_map() if k1 else None)

        if self.page_info is not None:
            result['PageInfo'] = self.page_info.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.data = []
        if m.get('Data') is not None:
            for k1 in m.get('Data'):
                temp_model = main_models.ListSubTasksResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('PageInfo') is not None:
            temp_model = main_models.ListSubTasksResponseBodyPageInfo()
            self.page_info = temp_model.from_map(m.get('PageInfo'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class ListSubTasksResponseBodyPageInfo(DaraModel):
    def __init__(
        self,
        count: str = None,
        current_page: int = None,
        page_size: int = None,
        total_count: int = None,
    ):
        # The number of entries displayed on the current page.
        self.count = count
        # The current page number.
        self.current_page = current_page
        # The page size.
        self.page_size = page_size
        # The total number of records in the query result.
        self.total_count = total_count

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.count is not None:
            result['Count'] = self.count

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Count') is not None:
            self.count = m.get('Count')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListSubTasksResponseBodyData(DaraModel):
    def __init__(
        self,
        agent_name: str = None,
        file_hash: str = None,
        gmt_task_finished: int = None,
        gmt_task_start: int = None,
        id: int = None,
        target: str = None,
        task_result_message: main_models.ListSubTasksResponseBodyDataTaskResultMessage = None,
        task_status: str = None,
    ):
        # The display name of the agent. It is parsed from the application information based on the subtask target. This field is empty if the application record is missing.
        self.agent_name = agent_name
        # The hash value of the uploaded file.
        self.file_hash = file_hash
        # The timestamp in milliseconds when the subtask finishes. This field is empty if the subtask has not finished.
        self.gmt_task_finished = gmt_task_finished
        # The timestamp in milliseconds when the subtask starts. This field is empty if the subtask has not started.
        self.gmt_task_start = gmt_task_start
        # The task ID.
        self.id = id
        # The detection target.
        self.target = target
        # The task result message.
        self.task_result_message = task_result_message
        # The task status.
        self.task_status = task_status

    def validate(self):
        if self.task_result_message:
            self.task_result_message.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_name is not None:
            result['AgentName'] = self.agent_name

        if self.file_hash is not None:
            result['FileHash'] = self.file_hash

        if self.gmt_task_finished is not None:
            result['GmtTaskFinished'] = self.gmt_task_finished

        if self.gmt_task_start is not None:
            result['GmtTaskStart'] = self.gmt_task_start

        if self.id is not None:
            result['Id'] = self.id

        if self.target is not None:
            result['Target'] = self.target

        if self.task_result_message is not None:
            result['TaskResultMessage'] = self.task_result_message.to_map()

        if self.task_status is not None:
            result['TaskStatus'] = self.task_status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AgentName') is not None:
            self.agent_name = m.get('AgentName')

        if m.get('FileHash') is not None:
            self.file_hash = m.get('FileHash')

        if m.get('GmtTaskFinished') is not None:
            self.gmt_task_finished = m.get('GmtTaskFinished')

        if m.get('GmtTaskStart') is not None:
            self.gmt_task_start = m.get('GmtTaskStart')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Target') is not None:
            self.target = m.get('Target')

        if m.get('TaskResultMessage') is not None:
            temp_model = main_models.ListSubTasksResponseBodyDataTaskResultMessage()
            self.task_result_message = temp_model.from_map(m.get('TaskResultMessage'))

        if m.get('TaskStatus') is not None:
            self.task_status = m.get('TaskStatus')

        return self

class ListSubTasksResponseBodyDataTaskResultMessage(DaraModel):
    def __init__(
        self,
        full_check_result: main_models.ListSubTasksResponseBodyDataTaskResultMessageFullCheckResult = None,
        skill_check_result: main_models.ListSubTasksResponseBodyDataTaskResultMessageSkillCheckResult = None,
    ):
        # The check result of the full check task, which provides the status and description for each check item.
        self.full_check_result = full_check_result
        # The Skill check task result.
        self.skill_check_result = skill_check_result

    def validate(self):
        if self.full_check_result:
            self.full_check_result.validate()
        if self.skill_check_result:
            self.skill_check_result.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.full_check_result is not None:
            result['FullCheckResult'] = self.full_check_result.to_map()

        if self.skill_check_result is not None:
            result['SkillCheckResult'] = self.skill_check_result.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FullCheckResult') is not None:
            temp_model = main_models.ListSubTasksResponseBodyDataTaskResultMessageFullCheckResult()
            self.full_check_result = temp_model.from_map(m.get('FullCheckResult'))

        if m.get('SkillCheckResult') is not None:
            temp_model = main_models.ListSubTasksResponseBodyDataTaskResultMessageSkillCheckResult()
            self.skill_check_result = temp_model.from_map(m.get('SkillCheckResult'))

        return self

class ListSubTasksResponseBodyDataTaskResultMessageSkillCheckResult(DaraModel):
    def __init__(
        self,
        en_report_url: str = None,
        en_risk_name: str = None,
        risk_info: List[main_models.ListSubTasksResponseBodyDataTaskResultMessageSkillCheckResultRiskInfo] = None,
        score: int = None,
        zh_report_url: str = None,
    ):
        # The temporary download URL for the English report of the Skill package.
        self.en_report_url = en_report_url
        # The English risk name of the Skill package.
        self.en_risk_name = en_risk_name
        # The file check risk information.
        self.risk_info = risk_info
        # The check score of the Skill package.
        self.score = score
        # The temporary download URL for the Chinese report of the Skill package.
        self.zh_report_url = zh_report_url

    def validate(self):
        if self.risk_info:
            for v1 in self.risk_info:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.en_report_url is not None:
            result['EnReportUrl'] = self.en_report_url

        if self.en_risk_name is not None:
            result['EnRiskName'] = self.en_risk_name

        result['RiskInfo'] = []
        if self.risk_info is not None:
            for k1 in self.risk_info:
                result['RiskInfo'].append(k1.to_map() if k1 else None)

        if self.score is not None:
            result['Score'] = self.score

        if self.zh_report_url is not None:
            result['ZhReportUrl'] = self.zh_report_url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EnReportUrl') is not None:
            self.en_report_url = m.get('EnReportUrl')

        if m.get('EnRiskName') is not None:
            self.en_risk_name = m.get('EnRiskName')

        self.risk_info = []
        if m.get('RiskInfo') is not None:
            for k1 in m.get('RiskInfo'):
                temp_model = main_models.ListSubTasksResponseBodyDataTaskResultMessageSkillCheckResultRiskInfo()
                self.risk_info.append(temp_model.from_map(k1))

        if m.get('Score') is not None:
            self.score = m.get('Score')

        if m.get('ZhReportUrl') is not None:
            self.zh_report_url = m.get('ZhReportUrl')

        return self

class ListSubTasksResponseBodyDataTaskResultMessageSkillCheckResultRiskInfo(DaraModel):
    def __init__(
        self,
        ext: main_models.ListSubTasksResponseBodyDataTaskResultMessageSkillCheckResultRiskInfoExt = None,
        path: str = None,
        result_type: str = None,
    ):
        # The list of file check risks.
        self.ext = ext
        # The file path.
        self.path = path
        # The result type of the check. Valid values:
        # - **0**: No risk.
        # - **1**: Risk detected.
        self.result_type = result_type

    def validate(self):
        if self.ext:
            self.ext.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ext is not None:
            result['Ext'] = self.ext.to_map()

        if self.path is not None:
            result['Path'] = self.path

        if self.result_type is not None:
            result['ResultType'] = self.result_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Ext') is not None:
            temp_model = main_models.ListSubTasksResponseBodyDataTaskResultMessageSkillCheckResultRiskInfoExt()
            self.ext = temp_model.from_map(m.get('Ext'))

        if m.get('Path') is not None:
            self.path = m.get('Path')

        if m.get('ResultType') is not None:
            self.result_type = m.get('ResultType')

        return self

class ListSubTasksResponseBodyDataTaskResultMessageSkillCheckResultRiskInfoExt(DaraModel):
    def __init__(
        self,
        config: main_models.ListSubTasksResponseBodyDataTaskResultMessageSkillCheckResultRiskInfoExtConfig = None,
        guardrail: main_models.ListSubTasksResponseBodyDataTaskResultMessageSkillCheckResultRiskInfoExtGuardrail = None,
        sensitive: main_models.ListSubTasksResponseBodyDataTaskResultMessageSkillCheckResultRiskInfoExtSensitive = None,
        virus: List[main_models.ListSubTasksResponseBodyDataTaskResultMessageSkillCheckResultRiskInfoExtVirus] = None,
    ):
        # The configuration check risk.
        self.config = config
        # The security guardrail detection risk.
        self.guardrail = guardrail
        # The sensitive information risk.
        self.sensitive = sensitive
        # The virus detection risk.
        self.virus = virus

    def validate(self):
        if self.config:
            self.config.validate()
        if self.guardrail:
            self.guardrail.validate()
        if self.sensitive:
            self.sensitive.validate()
        if self.virus:
            for v1 in self.virus:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.config is not None:
            result['Config'] = self.config.to_map()

        if self.guardrail is not None:
            result['Guardrail'] = self.guardrail.to_map()

        if self.sensitive is not None:
            result['Sensitive'] = self.sensitive.to_map()

        result['Virus'] = []
        if self.virus is not None:
            for k1 in self.virus:
                result['Virus'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Config') is not None:
            temp_model = main_models.ListSubTasksResponseBodyDataTaskResultMessageSkillCheckResultRiskInfoExtConfig()
            self.config = temp_model.from_map(m.get('Config'))

        if m.get('Guardrail') is not None:
            temp_model = main_models.ListSubTasksResponseBodyDataTaskResultMessageSkillCheckResultRiskInfoExtGuardrail()
            self.guardrail = temp_model.from_map(m.get('Guardrail'))

        if m.get('Sensitive') is not None:
            temp_model = main_models.ListSubTasksResponseBodyDataTaskResultMessageSkillCheckResultRiskInfoExtSensitive()
            self.sensitive = temp_model.from_map(m.get('Sensitive'))

        self.virus = []
        if m.get('Virus') is not None:
            for k1 in m.get('Virus'):
                temp_model = main_models.ListSubTasksResponseBodyDataTaskResultMessageSkillCheckResultRiskInfoExtVirus()
                self.virus.append(temp_model.from_map(k1))

        return self

class ListSubTasksResponseBodyDataTaskResultMessageSkillCheckResultRiskInfoExtVirus(DaraModel):
    def __init__(
        self,
        ext: str = None,
        score: int = None,
        type: str = None,
    ):
        # The extended information field, which is a reserved parameter.
        self.ext = ext
        # The risk score. The maximum score is 100.
        self.score = score
        # The virus type.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ext is not None:
            result['Ext'] = self.ext

        if self.score is not None:
            result['Score'] = self.score

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Ext') is not None:
            self.ext = m.get('Ext')

        if m.get('Score') is not None:
            self.score = m.get('Score')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class ListSubTasksResponseBodyDataTaskResultMessageSkillCheckResultRiskInfoExtSensitive(DaraModel):
    def __init__(
        self,
        detail: List[main_models.ListSubTasksResponseBodyDataTaskResultMessageSkillCheckResultRiskInfoExtSensitiveDetail] = None,
    ):
        # The list of risk details.
        self.detail = detail

    def validate(self):
        if self.detail:
            for v1 in self.detail:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Detail'] = []
        if self.detail is not None:
            for k1 in self.detail:
                result['Detail'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.detail = []
        if m.get('Detail') is not None:
            for k1 in m.get('Detail'):
                temp_model = main_models.ListSubTasksResponseBodyDataTaskResultMessageSkillCheckResultRiskInfoExtSensitiveDetail()
                self.detail.append(temp_model.from_map(k1))

        return self

class ListSubTasksResponseBodyDataTaskResultMessageSkillCheckResultRiskInfoExtSensitiveDetail(DaraModel):
    def __init__(
        self,
        desc: str = None,
        result: List[str] = None,
    ):
        # The description.
        self.desc = desc
        # The list of sensitive information.
        self.result = result

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.desc is not None:
            result['Desc'] = self.desc

        if self.result is not None:
            result['Result'] = self.result

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Desc') is not None:
            self.desc = m.get('Desc')

        if m.get('Result') is not None:
            self.result = m.get('Result')

        return self

class ListSubTasksResponseBodyDataTaskResultMessageSkillCheckResultRiskInfoExtGuardrail(DaraModel):
    def __init__(
        self,
        detail: List[main_models.ListSubTasksResponseBodyDataTaskResultMessageSkillCheckResultRiskInfoExtGuardrailDetail] = None,
        suggestion: str = None,
    ):
        # The list of risk details.
        self.detail = detail
        # The handling suggestion.
        self.suggestion = suggestion

    def validate(self):
        if self.detail:
            for v1 in self.detail:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Detail'] = []
        if self.detail is not None:
            for k1 in self.detail:
                result['Detail'].append(k1.to_map() if k1 else None)

        if self.suggestion is not None:
            result['Suggestion'] = self.suggestion

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.detail = []
        if m.get('Detail') is not None:
            for k1 in m.get('Detail'):
                temp_model = main_models.ListSubTasksResponseBodyDataTaskResultMessageSkillCheckResultRiskInfoExtGuardrailDetail()
                self.detail.append(temp_model.from_map(k1))

        if m.get('Suggestion') is not None:
            self.suggestion = m.get('Suggestion')

        return self

class ListSubTasksResponseBodyDataTaskResultMessageSkillCheckResultRiskInfoExtGuardrailDetail(DaraModel):
    def __init__(
        self,
        level: str = None,
        result: List[main_models.ListSubTasksResponseBodyDataTaskResultMessageSkillCheckResultRiskInfoExtGuardrailDetailResult] = None,
        suggestion: str = None,
        type: str = None,
    ):
        # The risk level. Valid values:
        # 
        # - **high**: High risk.
        # - **medium**: Medium risk.
        # - **low**: Low risk.
        # - **none**: No risk.
        self.level = level
        # The list of result details.
        self.result = result
        # The handling suggestion.
        self.suggestion = suggestion
        # The risk type.
        self.type = type

    def validate(self):
        if self.result:
            for v1 in self.result:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.level is not None:
            result['Level'] = self.level

        result['Result'] = []
        if self.result is not None:
            for k1 in self.result:
                result['Result'].append(k1.to_map() if k1 else None)

        if self.suggestion is not None:
            result['Suggestion'] = self.suggestion

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Level') is not None:
            self.level = m.get('Level')

        self.result = []
        if m.get('Result') is not None:
            for k1 in m.get('Result'):
                temp_model = main_models.ListSubTasksResponseBodyDataTaskResultMessageSkillCheckResultRiskInfoExtGuardrailDetailResult()
                self.result.append(temp_model.from_map(k1))

        if m.get('Suggestion') is not None:
            self.suggestion = m.get('Suggestion')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class ListSubTasksResponseBodyDataTaskResultMessageSkillCheckResultRiskInfoExtGuardrailDetailResult(DaraModel):
    def __init__(
        self,
        confidence: float = None,
        description: str = None,
        label: str = None,
        level: str = None,
    ):
        # The confidence level. Valid values: 0 to 100.
        self.confidence = confidence
        # The result description.
        self.description = description
        # The label information.
        self.label = label
        # The risk level. Valid values:
        # 
        # - **high**: High risk.
        # - **medium**: Medium risk.
        # - **low**: Low risk.
        # - **none**: No risk.
        self.level = level

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.confidence is not None:
            result['Confidence'] = self.confidence

        if self.description is not None:
            result['Description'] = self.description

        if self.label is not None:
            result['Label'] = self.label

        if self.level is not None:
            result['Level'] = self.level

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Confidence') is not None:
            self.confidence = m.get('Confidence')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Label') is not None:
            self.label = m.get('Label')

        if m.get('Level') is not None:
            self.level = m.get('Level')

        return self

class ListSubTasksResponseBodyDataTaskResultMessageSkillCheckResultRiskInfoExtConfig(DaraModel):
    def __init__(
        self,
        detail: List[main_models.ListSubTasksResponseBodyDataTaskResultMessageSkillCheckResultRiskInfoExtConfigDetail] = None,
    ):
        # The list of risk details.
        self.detail = detail

    def validate(self):
        if self.detail:
            for v1 in self.detail:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Detail'] = []
        if self.detail is not None:
            for k1 in self.detail:
                result['Detail'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.detail = []
        if m.get('Detail') is not None:
            for k1 in m.get('Detail'):
                temp_model = main_models.ListSubTasksResponseBodyDataTaskResultMessageSkillCheckResultRiskInfoExtConfigDetail()
                self.detail.append(temp_model.from_map(k1))

        return self

class ListSubTasksResponseBodyDataTaskResultMessageSkillCheckResultRiskInfoExtConfigDetail(DaraModel):
    def __init__(
        self,
        content: str = None,
        description: str = None,
        item_name: str = None,
        line: str = None,
    ):
        # The matched content.
        self.content = content
        # The description.
        self.description = description
        # The name of the check item.
        self.item_name = item_name
        # The line number of the matched content.
        self.line = line

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content is not None:
            result['Content'] = self.content

        if self.description is not None:
            result['Description'] = self.description

        if self.item_name is not None:
            result['ItemName'] = self.item_name

        if self.line is not None:
            result['Line'] = self.line

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Content') is not None:
            self.content = m.get('Content')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('ItemName') is not None:
            self.item_name = m.get('ItemName')

        if m.get('Line') is not None:
            self.line = m.get('Line')

        return self

class ListSubTasksResponseBodyDataTaskResultMessageFullCheckResult(DaraModel):
    def __init__(
        self,
        asset_scan: main_models.ListSubTasksResponseBodyDataTaskResultMessageFullCheckResultAssetScan = None,
        health_check: main_models.ListSubTasksResponseBodyDataTaskResultMessageFullCheckResultHealthCheck = None,
        mcp_check: main_models.ListSubTasksResponseBodyDataTaskResultMessageFullCheckResultMcpCheck = None,
        memory_check: main_models.ListSubTasksResponseBodyDataTaskResultMessageFullCheckResultMemoryCheck = None,
        session_check: main_models.ListSubTasksResponseBodyDataTaskResultMessageFullCheckResultSessionCheck = None,
        skill_check: main_models.ListSubTasksResponseBodyDataTaskResultMessageFullCheckResultSkillCheck = None,
        vul_scan: main_models.ListSubTasksResponseBodyDataTaskResultMessageFullCheckResultVulScan = None,
    ):
        # The result of the asset scanning check item.
        self.asset_scan = asset_scan
        # The result of the health check item.
        self.health_check = health_check
        # The result of the MCP detection check item. If the detector is not integrated, the result defaults to success.
        self.mcp_check = mcp_check
        # The result of the memory check item. If the detector is not connected, the result defaults to success.
        self.memory_check = memory_check
        # The result of the session check item. If the detector is not connected, the result defaults to success.
        self.session_check = session_check
        # The result of the Skill file check item.
        self.skill_check = skill_check
        # The result of the vulnerability scanning check item.
        self.vul_scan = vul_scan

    def validate(self):
        if self.asset_scan:
            self.asset_scan.validate()
        if self.health_check:
            self.health_check.validate()
        if self.mcp_check:
            self.mcp_check.validate()
        if self.memory_check:
            self.memory_check.validate()
        if self.session_check:
            self.session_check.validate()
        if self.skill_check:
            self.skill_check.validate()
        if self.vul_scan:
            self.vul_scan.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.asset_scan is not None:
            result['AssetScan'] = self.asset_scan.to_map()

        if self.health_check is not None:
            result['HealthCheck'] = self.health_check.to_map()

        if self.mcp_check is not None:
            result['McpCheck'] = self.mcp_check.to_map()

        if self.memory_check is not None:
            result['MemoryCheck'] = self.memory_check.to_map()

        if self.session_check is not None:
            result['SessionCheck'] = self.session_check.to_map()

        if self.skill_check is not None:
            result['SkillCheck'] = self.skill_check.to_map()

        if self.vul_scan is not None:
            result['VulScan'] = self.vul_scan.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AssetScan') is not None:
            temp_model = main_models.ListSubTasksResponseBodyDataTaskResultMessageFullCheckResultAssetScan()
            self.asset_scan = temp_model.from_map(m.get('AssetScan'))

        if m.get('HealthCheck') is not None:
            temp_model = main_models.ListSubTasksResponseBodyDataTaskResultMessageFullCheckResultHealthCheck()
            self.health_check = temp_model.from_map(m.get('HealthCheck'))

        if m.get('McpCheck') is not None:
            temp_model = main_models.ListSubTasksResponseBodyDataTaskResultMessageFullCheckResultMcpCheck()
            self.mcp_check = temp_model.from_map(m.get('McpCheck'))

        if m.get('MemoryCheck') is not None:
            temp_model = main_models.ListSubTasksResponseBodyDataTaskResultMessageFullCheckResultMemoryCheck()
            self.memory_check = temp_model.from_map(m.get('MemoryCheck'))

        if m.get('SessionCheck') is not None:
            temp_model = main_models.ListSubTasksResponseBodyDataTaskResultMessageFullCheckResultSessionCheck()
            self.session_check = temp_model.from_map(m.get('SessionCheck'))

        if m.get('SkillCheck') is not None:
            temp_model = main_models.ListSubTasksResponseBodyDataTaskResultMessageFullCheckResultSkillCheck()
            self.skill_check = temp_model.from_map(m.get('SkillCheck'))

        if m.get('VulScan') is not None:
            temp_model = main_models.ListSubTasksResponseBodyDataTaskResultMessageFullCheckResultVulScan()
            self.vul_scan = temp_model.from_map(m.get('VulScan'))

        return self

class ListSubTasksResponseBodyDataTaskResultMessageFullCheckResultVulScan(DaraModel):
    def __init__(
        self,
        message: str = None,
        percent: int = None,
        status: str = None,
        strategy_id: int = None,
    ):
        # The result description of the check item, such as the cause of failure, the cause of skipping, or the delivered policy ID.
        self.message = message
        # The progress percentage of the check item. Valid values: 0 to 100. This field is not used in the current version.
        self.percent = percent
        # The status of the check item. Valid values: init, running, success, failed, timeout, and skipped.
        self.status = status
        # The policy ID corresponding to the check item. This field is used only by the health check item.
        self.strategy_id = strategy_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.message is not None:
            result['Message'] = self.message

        if self.percent is not None:
            result['Percent'] = self.percent

        if self.status is not None:
            result['Status'] = self.status

        if self.strategy_id is not None:
            result['StrategyId'] = self.strategy_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('Percent') is not None:
            self.percent = m.get('Percent')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('StrategyId') is not None:
            self.strategy_id = m.get('StrategyId')

        return self

class ListSubTasksResponseBodyDataTaskResultMessageFullCheckResultSkillCheck(DaraModel):
    def __init__(
        self,
        message: str = None,
        percent: int = None,
        status: str = None,
        strategy_id: int = None,
    ):
        # The result description of the check item, such as the cause of failure, the cause of skipping, or the delivered policy ID.
        self.message = message
        # The progress percentage of the check item. Valid values: 0 to 100. This field is not used in the current version.
        self.percent = percent
        # The status of the check item. Valid values: init, running, success, failed, timeout, and skipped.
        self.status = status
        # The policy ID corresponding to the check item. This field is used only by the health check item.
        self.strategy_id = strategy_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.message is not None:
            result['Message'] = self.message

        if self.percent is not None:
            result['Percent'] = self.percent

        if self.status is not None:
            result['Status'] = self.status

        if self.strategy_id is not None:
            result['StrategyId'] = self.strategy_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('Percent') is not None:
            self.percent = m.get('Percent')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('StrategyId') is not None:
            self.strategy_id = m.get('StrategyId')

        return self

class ListSubTasksResponseBodyDataTaskResultMessageFullCheckResultSessionCheck(DaraModel):
    def __init__(
        self,
        message: str = None,
        percent: int = None,
        status: str = None,
        strategy_id: int = None,
    ):
        # The result description of the check item, such as the cause of failure, the cause of skipping, or the delivered policy ID.
        self.message = message
        # The progress percentage of the check item. Valid values: 0 to 100. This field is not used in the current version.
        self.percent = percent
        # The status of the check item. Valid values: init, running, success, failed, timeout, and skipped.
        self.status = status
        # The policy ID corresponding to the check item. This field is used only by the health check item.
        self.strategy_id = strategy_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.message is not None:
            result['Message'] = self.message

        if self.percent is not None:
            result['Percent'] = self.percent

        if self.status is not None:
            result['Status'] = self.status

        if self.strategy_id is not None:
            result['StrategyId'] = self.strategy_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('Percent') is not None:
            self.percent = m.get('Percent')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('StrategyId') is not None:
            self.strategy_id = m.get('StrategyId')

        return self

class ListSubTasksResponseBodyDataTaskResultMessageFullCheckResultMemoryCheck(DaraModel):
    def __init__(
        self,
        message: str = None,
        percent: int = None,
        status: str = None,
        strategy_id: int = None,
    ):
        # The result description of the check item, such as the cause of failure, the cause of skipping, or the delivered policy ID.
        self.message = message
        # The progress percentage of the check item. Valid values: 0 to 100. This field is not used in the current version.
        self.percent = percent
        # The status of the check item. Valid values: init, running, success, failed, timeout, and skipped.
        self.status = status
        # The policy ID corresponding to the check item. This field is used only by the health check item.
        self.strategy_id = strategy_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.message is not None:
            result['Message'] = self.message

        if self.percent is not None:
            result['Percent'] = self.percent

        if self.status is not None:
            result['Status'] = self.status

        if self.strategy_id is not None:
            result['StrategyId'] = self.strategy_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('Percent') is not None:
            self.percent = m.get('Percent')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('StrategyId') is not None:
            self.strategy_id = m.get('StrategyId')

        return self

class ListSubTasksResponseBodyDataTaskResultMessageFullCheckResultMcpCheck(DaraModel):
    def __init__(
        self,
        message: str = None,
        percent: int = None,
        status: str = None,
        strategy_id: int = None,
    ):
        # The result description of the check item, such as the cause of failure, the cause of skipping, or the delivered policy ID.
        self.message = message
        # The progress percentage of the check item. Valid values: 0 to 100. This field is not used in the current version.
        self.percent = percent
        # The status of the check item. Valid values: init, running, success, failed, timeout, and skipped.
        self.status = status
        # The policy ID corresponding to the check item. This field is used only by the health check item.
        self.strategy_id = strategy_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.message is not None:
            result['Message'] = self.message

        if self.percent is not None:
            result['Percent'] = self.percent

        if self.status is not None:
            result['Status'] = self.status

        if self.strategy_id is not None:
            result['StrategyId'] = self.strategy_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('Percent') is not None:
            self.percent = m.get('Percent')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('StrategyId') is not None:
            self.strategy_id = m.get('StrategyId')

        return self

class ListSubTasksResponseBodyDataTaskResultMessageFullCheckResultHealthCheck(DaraModel):
    def __init__(
        self,
        message: str = None,
        percent: int = None,
        status: str = None,
        strategy_id: int = None,
    ):
        # The result description of the check item, such as the cause of failure, the cause of skipping, or the delivered policy ID.
        self.message = message
        # The progress percentage of the check item. Valid values: 0 to 100. This field is not used in the current version.
        self.percent = percent
        # The status of the check item. Valid values: init, running, success, failed, timeout, and skipped.
        self.status = status
        # The policy ID corresponding to the check item. This field is used only by the health check item.
        self.strategy_id = strategy_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.message is not None:
            result['Message'] = self.message

        if self.percent is not None:
            result['Percent'] = self.percent

        if self.status is not None:
            result['Status'] = self.status

        if self.strategy_id is not None:
            result['StrategyId'] = self.strategy_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('Percent') is not None:
            self.percent = m.get('Percent')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('StrategyId') is not None:
            self.strategy_id = m.get('StrategyId')

        return self

class ListSubTasksResponseBodyDataTaskResultMessageFullCheckResultAssetScan(DaraModel):
    def __init__(
        self,
        message: str = None,
        percent: int = None,
        status: str = None,
        strategy_id: int = None,
    ):
        # The result description of the check item, such as the cause of failure, the cause of skipping, or the delivered policy ID.
        self.message = message
        # The progress percentage of the check item. Valid values: 0 to 100. This field is not used in the current version.
        self.percent = percent
        # The status of the check item. Valid values: init, running, success, failed, timeout, and skipped.
        self.status = status
        # The policy ID corresponding to the check item. This field is used only by the health check item.
        self.strategy_id = strategy_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.message is not None:
            result['Message'] = self.message

        if self.percent is not None:
            result['Percent'] = self.percent

        if self.status is not None:
            result['Status'] = self.status

        if self.strategy_id is not None:
            result['StrategyId'] = self.strategy_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('Percent') is not None:
            self.percent = m.get('Percent')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('StrategyId') is not None:
            self.strategy_id = m.get('StrategyId')

        return self

