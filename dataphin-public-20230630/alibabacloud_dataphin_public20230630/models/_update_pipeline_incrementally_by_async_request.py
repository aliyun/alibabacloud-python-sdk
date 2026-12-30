# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class UpdatePipelineIncrementallyByAsyncRequest(DaraModel):
    def __init__(
        self,
        context: main_models.UpdatePipelineIncrementallyByAsyncRequestContext = None,
        op_tenant_id: int = None,
        op_user_id: str = None,
        update_command: main_models.UpdatePipelineIncrementallyByAsyncRequestUpdateCommand = None,
    ):
        # The request context information.
        # 
        # This parameter is required.
        self.context = context
        # The tenant ID.
        # 
        # This parameter is required.
        self.op_tenant_id = op_tenant_id
        # The ID of the user who performs the operation.
        self.op_user_id = op_user_id
        # Specifies the existing task and the content to be updated. Provide at least one actual change. Configurations that are not passed retain their original values.
        # 
        # This parameter is required.
        self.update_command = update_command

    def validate(self):
        if self.context:
            self.context.validate()
        if self.update_command:
            self.update_command.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.context is not None:
            result['Context'] = self.context.to_map()

        if self.op_tenant_id is not None:
            result['OpTenantId'] = self.op_tenant_id

        if self.op_user_id is not None:
            result['OpUserId'] = self.op_user_id

        if self.update_command is not None:
            result['UpdateCommand'] = self.update_command.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Context') is not None:
            temp_model = main_models.UpdatePipelineIncrementallyByAsyncRequestContext()
            self.context = temp_model.from_map(m.get('Context'))

        if m.get('OpTenantId') is not None:
            self.op_tenant_id = m.get('OpTenantId')

        if m.get('OpUserId') is not None:
            self.op_user_id = m.get('OpUserId')

        if m.get('UpdateCommand') is not None:
            temp_model = main_models.UpdatePipelineIncrementallyByAsyncRequestUpdateCommand()
            self.update_command = temp_model.from_map(m.get('UpdateCommand'))

        return self

class UpdatePipelineIncrementallyByAsyncRequestUpdateCommand(DaraModel):
    def __init__(
        self,
        comment: str = None,
        mode: str = None,
        node_info: main_models.UpdatePipelineIncrementallyByAsyncRequestUpdateCommandNodeInfo = None,
        pipeline_config: main_models.UpdatePipelineIncrementallyByAsyncRequestUpdateCommandPipelineConfig = None,
        pipeline_json: str = None,
        pipeline_type: int = None,
        schedule_config: str = None,
        settings: str = None,
        submit: bool = None,
    ):
        # The description for this submission. Fill in this parameter when you submit the task.
        self.comment = comment
        # The current configuration mode of the task. PIPELINE indicates graph mode, and JSON indicates script mode. This parameter is used only for verification. You cannot switch modes.
        self.mode = mode
        # Used to locate the task and modify basic information. You must and can only specify one of PipelineId, FileId, and NodeId. You can specify NodeName and Directory at the same time. The Java parameter model is com.alibaba.dataphin.pipeline.common.facade.openapi.model.OANodeIncrementallyInfo.
        # 
        # This parameter is required.
        self.node_info = node_info
        # The complete configuration in graph mode. If this parameter is not passed or both steps and hops are empty, the original graph is retained. As long as steps or hops are provided, the entire graph is replaced. Provide all the steps and hops to be retained at the same time. The Java model is com.alibaba.dataphin.pipeline.common.facade.openapi.model.OAPipelineConfig.
        self.pipeline_config = pipeline_config
        # Applicable only to integration pipelines in script mode. For workflows, use PipelineConfig. The complete JSON script string in script mode. It must contain the steps and order.hops arrays. After it is passed, the original script is replaced. You cannot pass a non-empty PipelineConfig at the same time.
        self.pipeline_json = pipeline_json
        # Used only to verify the task type. The value must be the same as that of the original task. If this parameter is not passed, the original type is used. A value of 0 indicates offline integration. Values of 14, 15, and 16 indicate offline, real-time, and online workflows, respectively.
        self.pipeline_type = pipeline_type
        # The JSON object string for scheduling configuration, where internal key names use lower camel case. For Java, refer to com.alibaba.dataphin.pipeline.common.facade.openapi.model.OAScheduleConfig. Use incrementalBuilder() to set only the items to be changed, and then call build().toJsonString(). The regular builder() may bring in default values. Nested objects are merged by key, arrays are replaced as a whole, and null does not clear the original values. Omit this parameter when scheduling does not need to be modified. An empty object or an object containing only null will cause an error. You can modify only cronExpression within the same cycle. When switching cycles, you must specify both scheduleIntervalType and the matching cronExpression. For field combinations, see the operation description.
        self.schedule_config = schedule_config
        # The JSON object string for runtime settings. For Java, refer to com.alibaba.dataphin.pipeline.common.facade.openapi.model.OAPipelineSetting. speed.concurrent is the concurrency. requiredResource.cpus and requiredResource.memoryInMb are the number of CPU cores and the memory size in MB, respectively. errorLimit.record is the threshold for the number of error records. sqlTimeout and noFlowTimeout are the SQL timeout and no-flow timeout in minutes, respectively. timeZone is the runtime zone. Objects are recursively merged by key, arrays are replaced as a whole, and null is ignored. Serialize only the keys to be modified, because the complete model may bring in default values.
        self.settings = settings
        # Specifies whether to submit the task. If this parameter is omitted or set to false, configuration changes only save the draft, and pure directory changes only move the task. If this parameter is set to true, the system verifies and submits the draft first, and then performs the directory move in this request. For dual-environment projects, you must still publish the task separately.
        self.submit = submit

    def validate(self):
        if self.node_info:
            self.node_info.validate()
        if self.pipeline_config:
            self.pipeline_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.comment is not None:
            result['Comment'] = self.comment

        if self.mode is not None:
            result['Mode'] = self.mode

        if self.node_info is not None:
            result['NodeInfo'] = self.node_info.to_map()

        if self.pipeline_config is not None:
            result['PipelineConfig'] = self.pipeline_config.to_map()

        if self.pipeline_json is not None:
            result['PipelineJson'] = self.pipeline_json

        if self.pipeline_type is not None:
            result['PipelineType'] = self.pipeline_type

        if self.schedule_config is not None:
            result['ScheduleConfig'] = self.schedule_config

        if self.settings is not None:
            result['Settings'] = self.settings

        if self.submit is not None:
            result['Submit'] = self.submit

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Comment') is not None:
            self.comment = m.get('Comment')

        if m.get('Mode') is not None:
            self.mode = m.get('Mode')

        if m.get('NodeInfo') is not None:
            temp_model = main_models.UpdatePipelineIncrementallyByAsyncRequestUpdateCommandNodeInfo()
            self.node_info = temp_model.from_map(m.get('NodeInfo'))

        if m.get('PipelineConfig') is not None:
            temp_model = main_models.UpdatePipelineIncrementallyByAsyncRequestUpdateCommandPipelineConfig()
            self.pipeline_config = temp_model.from_map(m.get('PipelineConfig'))

        if m.get('PipelineJson') is not None:
            self.pipeline_json = m.get('PipelineJson')

        if m.get('PipelineType') is not None:
            self.pipeline_type = m.get('PipelineType')

        if m.get('ScheduleConfig') is not None:
            self.schedule_config = m.get('ScheduleConfig')

        if m.get('Settings') is not None:
            self.settings = m.get('Settings')

        if m.get('Submit') is not None:
            self.submit = m.get('Submit')

        return self

class UpdatePipelineIncrementallyByAsyncRequestUpdateCommandPipelineConfig(DaraModel):
    def __init__(
        self,
        hops: List[main_models.UpdatePipelineIncrementallyByAsyncRequestUpdateCommandPipelineConfigHops] = None,
        steps: List[main_models.UpdatePipelineIncrementallyByAsyncRequestUpdateCommandPipelineConfigSteps] = None,
    ):
        # The complete list of directed hops. For the structure, refer to com.alibaba.dataphin.pipeline.common.facade.openapi.model.OAHopConfig. Pass an empty array when there are no hops. Each hop must reference two different steps in the current Steps. Hops in the same direction cannot be duplicated.
        self.hops = hops
        # The complete list of steps, which must contain at least one step. Provide StepName, StepType, Key, and PluginConfig for each item. For Java, refer to com.alibaba.dataphin.pipeline.common.facade.openapi.model.OAStepConfig. Call the pluginConfig(OABasePluginConfig) method of its constructor to generate the last three items from the same configuration object.
        self.steps = steps

    def validate(self):
        if self.hops:
            for v1 in self.hops:
                 if v1:
                    v1.validate()
        if self.steps:
            for v1 in self.steps:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Hops'] = []
        if self.hops is not None:
            for k1 in self.hops:
                result['Hops'].append(k1.to_map() if k1 else None)

        result['Steps'] = []
        if self.steps is not None:
            for k1 in self.steps:
                result['Steps'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.hops = []
        if m.get('Hops') is not None:
            for k1 in m.get('Hops'):
                temp_model = main_models.UpdatePipelineIncrementallyByAsyncRequestUpdateCommandPipelineConfigHops()
                self.hops.append(temp_model.from_map(k1))

        self.steps = []
        if m.get('Steps') is not None:
            for k1 in m.get('Steps'):
                temp_model = main_models.UpdatePipelineIncrementallyByAsyncRequestUpdateCommandPipelineConfigSteps()
                self.steps.append(temp_model.from_map(k1))

        return self

class UpdatePipelineIncrementallyByAsyncRequestUpdateCommandPipelineConfigSteps(DaraModel):
    def __init__(
        self,
        is_distribute: bool = None,
        key: str = None,
        plugin_config: str = None,
        step_name: str = None,
        step_type: str = None,
    ):
        # The data distribution method when there are multiple downstream nodes. A value of true indicates round-robin distribution, and false indicates sending all data to each downstream node. For example, if 100 data records are distributed to two downstream nodes, the former receives 50 records each, and the latter receives 100 records each. Default value: true. This parameter can be omitted for workflows.
        self.is_distribute = is_distribute
        # The plugin identifier of the component or operator, which is obtained from com.alibaba.dataphin.pipeline.common.facade.openapi.model.plugin.OABasePluginConfig#stepKey(). For example, fill in mysqlinput for MySQL input and input for StepType. Fill in chinese_conversion for traditional and simplified Chinese conversion and text for StepType.
        self.key = key
        # The complete configuration corresponding to Key, in the format of a JSON object string. For Java, refer to the specific subclass of com.alibaba.dataphin.pipeline.common.facade.openapi.model.plugin.OABasePluginConfig, and call toJsonString() after filling in the configuration. For MySQL input, use com.alibaba.dataphin.pipeline.common.facade.openapi.model.plugin.input.OAMysqlInputConfig, and fill in fields such as dsId, tables, and column based on the actual data source. For workflow operators, refer to the corresponding subclass of com.alibaba.dataphin.pipeline.common.facade.openapi.model.plugin.unstructured.BaseOAUnstructuredNeuronConfig.
        self.plugin_config = plugin_config
        # The name of the step, which must be unique in the current task regardless of case. The Source and Target of hops both reference the name here.
        self.step_name = step_name
        # The type of the step, which is obtained from com.alibaba.dataphin.pipeline.common.facade.openapi.model.plugin.OABasePluginConfig#stepType(). input indicates input, output indicates output, transform indicates transformation, and process indicates flow control. For workflows, fill in the operator type, such as text for text and image for images. For optional types, refer to com.alibaba.dataphin.pipeline.common.facade.openapi.model.OAStepConfig.OAStepType.
        self.step_type = step_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.is_distribute is not None:
            result['IsDistribute'] = self.is_distribute

        if self.key is not None:
            result['Key'] = self.key

        if self.plugin_config is not None:
            result['PluginConfig'] = self.plugin_config

        if self.step_name is not None:
            result['StepName'] = self.step_name

        if self.step_type is not None:
            result['StepType'] = self.step_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('IsDistribute') is not None:
            self.is_distribute = m.get('IsDistribute')

        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('PluginConfig') is not None:
            self.plugin_config = m.get('PluginConfig')

        if m.get('StepName') is not None:
            self.step_name = m.get('StepName')

        if m.get('StepType') is not None:
            self.step_type = m.get('StepType')

        return self

class UpdatePipelineIncrementallyByAsyncRequestUpdateCommandPipelineConfigHops(DaraModel):
    def __init__(
        self,
        send_to: bool = None,
        source: str = None,
        target: str = None,
    ):
        # Used only for conditional distribution components. Fill in true for the hop taken when the condition is met, and false for the hop taken when the condition is not met. This parameter can be omitted for workflows.
        self.send_to = send_to
        # The start point of the hop. Fill in the StepName of the upstream step.
        self.source = source
        # The end point of the hop. Fill in the StepName of the downstream step.
        self.target = target

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.send_to is not None:
            result['SendTo'] = self.send_to

        if self.source is not None:
            result['Source'] = self.source

        if self.target is not None:
            result['Target'] = self.target

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('SendTo') is not None:
            self.send_to = m.get('SendTo')

        if m.get('Source') is not None:
            self.source = m.get('Source')

        if m.get('Target') is not None:
            self.target = m.get('Target')

        return self

class UpdatePipelineIncrementallyByAsyncRequestUpdateCommandNodeInfo(DaraModel):
    def __init__(
        self,
        directory: str = None,
        file_id: int = None,
        node_id: str = None,
        node_name: str = None,
        pipeline_id: int = None,
    ):
        # The existing directory path to which the task is to be moved, such as /orders. If this parameter is not passed, the original directory is retained. You cannot pass an empty string. When you only move the task, specify one task identifier and Directory in NodeInfo. You can rename the task, modify the configuration, or submit the task at the same time. The system saves or submits the changes first, and then moves the task after success. If the move fails, the saved or submitted changes are not rolled back.
        self.directory = directory
        # The file ID corresponding to the task. This parameter is mutually exclusive with the other two task identifiers. Pass only one of the three.
        self.file_id = file_id
        # The scheduling node ID corresponding to the task. This parameter is mutually exclusive with the other two task identifiers. Pass only one of the three.
        self.node_id = node_id
        # The new name of the task. Omit this parameter if you do not change the name. You cannot pass an empty string.
        self.node_name = node_name
        # The pipeline ID of the task. This parameter is mutually exclusive with the other two task identifiers. Pass only one of the three.
        self.pipeline_id = pipeline_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.directory is not None:
            result['Directory'] = self.directory

        if self.file_id is not None:
            result['FileId'] = self.file_id

        if self.node_id is not None:
            result['NodeId'] = self.node_id

        if self.node_name is not None:
            result['NodeName'] = self.node_name

        if self.pipeline_id is not None:
            result['PipelineId'] = self.pipeline_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Directory') is not None:
            self.directory = m.get('Directory')

        if m.get('FileId') is not None:
            self.file_id = m.get('FileId')

        if m.get('NodeId') is not None:
            self.node_id = m.get('NodeId')

        if m.get('NodeName') is not None:
            self.node_name = m.get('NodeName')

        if m.get('PipelineId') is not None:
            self.pipeline_id = m.get('PipelineId')

        return self

class UpdatePipelineIncrementallyByAsyncRequestContext(DaraModel):
    def __init__(
        self,
        env: str = None,
        project_id: int = None,
    ):
        # The current operation environment. Valid values: DEV for the development environment, and PROD for the production environment.
        # 
        # This parameter is required.
        self.env = env
        # The ID of the project to which the task to be operated belongs. Workflows only support BASIC projects.
        # 
        # This parameter is required.
        self.project_id = project_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.env is not None:
            result['Env'] = self.env

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Env') is not None:
            self.env = m.get('Env')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        return self

