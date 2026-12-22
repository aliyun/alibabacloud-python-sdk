# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class CreateAtomicIndexRequest(DaraModel):
    def __init__(
        self,
        command: main_models.CreateAtomicIndexRequestCommand = None,
        op_tenant_id: int = None,
        op_user_id: str = None,
        project_id: int = None,
    ):
        # 必填，以 JSON 对象传入。以下示例使用事件事实表。示例 {"Name":"pay_amount","DisplayName":"支付金额","BizEntityId":202,"DataType":"DOUBLE","Logics":[{"ModelId":301,"Expression":"SUM(amount)","IsAccSum":true}]}。示例中的 ID、名称和表达式请替换为实际值。
        # 
        # This parameter is required.
        self.command = command
        # 必填，操作所在的租户 ID。项目、业务板块及引用的模型必须属于该租户。后续查询和提交使用同一租户。
        # 
        # This parameter is required.
        self.op_tenant_id = op_tenant_id
        # 选填，实际操作用户的 ID 字符串。操作后查询异步结果时，须保持操作用户一致。
        self.op_user_id = op_user_id
        # 必填，传目标项目的正整数 ID。基础模式操作生产环境，标准模式操作开发环境，无需另传 Env。
        # 
        # This parameter is required.
        self.project_id = project_id

    def validate(self):
        if self.command:
            self.command.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.command is not None:
            result['Command'] = self.command.to_map()

        if self.op_tenant_id is not None:
            result['OpTenantId'] = self.op_tenant_id

        if self.op_user_id is not None:
            result['OpUserId'] = self.op_user_id

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Command') is not None:
            temp_model = main_models.CreateAtomicIndexRequestCommand()
            self.command = temp_model.from_map(m.get('Command'))

        if m.get('OpTenantId') is not None:
            self.op_tenant_id = m.get('OpTenantId')

        if m.get('OpUserId') is not None:
            self.op_user_id = m.get('OpUserId')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        return self

class CreateAtomicIndexRequestCommand(DaraModel):
    def __init__(
        self,
        biz_entity_id: int = None,
        data_type: str = None,
        description: str = None,
        display_name: str = None,
        logics: List[main_models.CreateAtomicIndexRequestCommandLogics] = None,
        metric_definition: str = None,
        name: str = None,
    ):
        # 必填，传当前业务板块中已上线的业务对象或业务活动 ID。选择业务对象时使用维度表，选择业务活动时使用事实表。
        # 
        # This parameter is required.
        self.biz_entity_id = biz_entity_id
        # 必填，指标结果的数据类型，例如 BIGINT 或 DOUBLE。须与计算结果和项目引擎相符。
        # 
        # This parameter is required.
        self.data_type = data_type
        # 选填，填写业务含义。
        self.description = description
        # 必填，非空中文名，用于在产品界面展示和按名称检索。
        # 
        # This parameter is required.
        self.display_name = display_name
        # 必填，传非空数组。每个时效只配置一次。每项都须指定 IsAccSum，包括 false。
        # 
        # This parameter is required.
        self.logics = logics
        # 选填，指标的业务口径说明，如“按订单实付金额统计，扣除退款”。不用于执行计算。
        self.metric_definition = metric_definition
        # 必填，传完整英文名。请使用符合命名规范的唯一英文名，后续表达式引用时使用英文名。
        # 
        # This parameter is required.
        self.name = name

    def validate(self):
        if self.logics:
            for v1 in self.logics:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_entity_id is not None:
            result['BizEntityId'] = self.biz_entity_id

        if self.data_type is not None:
            result['DataType'] = self.data_type

        if self.description is not None:
            result['Description'] = self.description

        if self.display_name is not None:
            result['DisplayName'] = self.display_name

        result['Logics'] = []
        if self.logics is not None:
            for k1 in self.logics:
                result['Logics'].append(k1.to_map() if k1 else None)

        if self.metric_definition is not None:
            result['MetricDefinition'] = self.metric_definition

        if self.name is not None:
            result['Name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizEntityId') is not None:
            self.biz_entity_id = m.get('BizEntityId')

        if m.get('DataType') is not None:
            self.data_type = m.get('DataType')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('DisplayName') is not None:
            self.display_name = m.get('DisplayName')

        self.logics = []
        if m.get('Logics') is not None:
            for k1 in m.get('Logics'):
                temp_model = main_models.CreateAtomicIndexRequestCommandLogics()
                self.logics.append(temp_model.from_map(k1))

        if m.get('MetricDefinition') is not None:
            self.metric_definition = m.get('MetricDefinition')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        return self

class CreateAtomicIndexRequestCommandLogics(DaraModel):
    def __init__(
        self,
        expression: str = None,
        is_acc_sum: bool = None,
        model_id: int = None,
        time_column_id: int = None,
        time_format: str = None,
    ):
        # 必填，传基于本项来源字段的计算表达式，如 SUM(amount)。不要传完整 SELECT 语句。
        # 
        # This parameter is required.
        self.expression = expression
        # 每条计算逻辑必填，传布尔值 true 或 false，表示结果能否累加。不可用省略代替 false。
        # 
        # This parameter is required.
        self.is_acc_sum = is_acc_sum
        # 必填，业务对象选择其已关联的维度表，业务活动选择其已关联的事实表。传有查看权限的已提交逻辑表 ID。每种时效配置一条逻辑，不支持流式表。
        # 
        # This parameter is required.
        self.model_id = model_id
        # 事件事实表可省略。流程事实表必填，传该表已提交的事件时间字段 ID。维度表和快照事实表必填，传统计周期标识字段 ID，并填写 TimeFormat。
        self.time_column_id = time_column_id
        # 维度表和快照事实表必填，写与 TimeColumnId 中数据一致的时间格式，如 yyyyMMdd。事件、流程事实表可省略。
        self.time_format = time_format

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.expression is not None:
            result['Expression'] = self.expression

        if self.is_acc_sum is not None:
            result['IsAccSum'] = self.is_acc_sum

        if self.model_id is not None:
            result['ModelId'] = self.model_id

        if self.time_column_id is not None:
            result['TimeColumnId'] = self.time_column_id

        if self.time_format is not None:
            result['TimeFormat'] = self.time_format

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Expression') is not None:
            self.expression = m.get('Expression')

        if m.get('IsAccSum') is not None:
            self.is_acc_sum = m.get('IsAccSum')

        if m.get('ModelId') is not None:
            self.model_id = m.get('ModelId')

        if m.get('TimeColumnId') is not None:
            self.time_column_id = m.get('TimeColumnId')

        if m.get('TimeFormat') is not None:
            self.time_format = m.get('TimeFormat')

        return self

