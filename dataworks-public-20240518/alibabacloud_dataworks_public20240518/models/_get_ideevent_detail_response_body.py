# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataworks_public20240518 import models as main_models
from darabonba.model import DaraModel

class GetIDEEventDetailResponseBody(DaraModel):
    def __init__(
        self,
        event_detail: main_models.GetIDEEventDetailResponseBodyEventDetail = None,
        request_id: str = None,
    ):
        # The data snapshot when the extension point event is triggered.
        # 
        # The valid fields in the data snapshot vary based on the message event type. For more information, refer to the field descriptions of each message event.
        self.event_detail = event_detail
        # The unique identifier of the request. This ID is used for troubleshooting.
        self.request_id = request_id

    def validate(self):
        if self.event_detail:
            self.event_detail.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.event_detail is not None:
            result['EventDetail'] = self.event_detail.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EventDetail') is not None:
            temp_model = main_models.GetIDEEventDetailResponseBodyEventDetail()
            self.event_detail = temp_model.from_map(m.get('EventDetail'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetIDEEventDetailResponseBodyEventDetail(DaraModel):
    def __init__(
        self,
        committed_file: main_models.GetIDEEventDetailResponseBodyEventDetailCommittedFile = None,
        deleted_file: main_models.GetIDEEventDetailResponseBodyEventDetailDeletedFile = None,
        file_execution_command: main_models.GetIDEEventDetailResponseBodyEventDetailFileExecutionCommand = None,
        table_model: main_models.GetIDEEventDetailResponseBodyEventDetailTableModel = None,
    ):
        # The snapshot when a file is committed and deployed.
        # 
        # This field is valid only when the Message type is IDE_FILE_SUBMIT_BEFORE or IDE_FILE_DEPLOY_BEFORE.
        self.committed_file = committed_file
        # The snapshot information when a file is deleted. This field is valid when the Message type is IDE_FILE_DELETE_BEFORE.
        self.deleted_file = deleted_file
        # The snapshot when the file code is executed. This field is valid when the Message type is IDE_FILE_EXECUTE_BEFORE.
        self.file_execution_command = file_execution_command
        # The snapshot when a table is committed and deployed. This field is valid when the Message type is IDE_TABLE_SUBMIT_BEFORE or IDE_TABLE_DEPLOY_BEFORE.
        self.table_model = table_model

    def validate(self):
        if self.committed_file:
            self.committed_file.validate()
        if self.deleted_file:
            self.deleted_file.validate()
        if self.file_execution_command:
            self.file_execution_command.validate()
        if self.table_model:
            self.table_model.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.committed_file is not None:
            result['CommittedFile'] = self.committed_file.to_map()

        if self.deleted_file is not None:
            result['DeletedFile'] = self.deleted_file.to_map()

        if self.file_execution_command is not None:
            result['FileExecutionCommand'] = self.file_execution_command.to_map()

        if self.table_model is not None:
            result['TableModel'] = self.table_model.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CommittedFile') is not None:
            temp_model = main_models.GetIDEEventDetailResponseBodyEventDetailCommittedFile()
            self.committed_file = temp_model.from_map(m.get('CommittedFile'))

        if m.get('DeletedFile') is not None:
            temp_model = main_models.GetIDEEventDetailResponseBodyEventDetailDeletedFile()
            self.deleted_file = temp_model.from_map(m.get('DeletedFile'))

        if m.get('FileExecutionCommand') is not None:
            temp_model = main_models.GetIDEEventDetailResponseBodyEventDetailFileExecutionCommand()
            self.file_execution_command = temp_model.from_map(m.get('FileExecutionCommand'))

        if m.get('TableModel') is not None:
            temp_model = main_models.GetIDEEventDetailResponseBodyEventDetailTableModel()
            self.table_model = temp_model.from_map(m.get('TableModel'))

        return self

class GetIDEEventDetailResponseBodyEventDetailTableModel(DaraModel):
    def __init__(
        self,
        columns: List[main_models.GetIDEEventDetailResponseBodyEventDetailTableModelColumns] = None,
        comment: str = None,
        data_source_name: str = None,
        env: str = None,
        life_cycle: int = None,
        location: str = None,
        table_name: str = None,
    ):
        # The field information.
        self.columns = columns
        # The comment of the table.
        self.comment = comment
        # The unique identifier of the data source to which the table belongs.
        self.data_source_name = data_source_name
        # The environment to which the table belongs. Valid values:
        # - DEV: Development environment
        # - PROD: Production environment
        self.env = env
        # The lifecycle of the table. Unit: days.
        self.life_cycle = life_cycle
        # The location information of the external table.
        self.location = location
        # The name of the table.
        self.table_name = table_name

    def validate(self):
        if self.columns:
            for v1 in self.columns:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Columns'] = []
        if self.columns is not None:
            for k1 in self.columns:
                result['Columns'].append(k1.to_map() if k1 else None)

        if self.comment is not None:
            result['Comment'] = self.comment

        if self.data_source_name is not None:
            result['DataSourceName'] = self.data_source_name

        if self.env is not None:
            result['Env'] = self.env

        if self.life_cycle is not None:
            result['LifeCycle'] = self.life_cycle

        if self.location is not None:
            result['Location'] = self.location

        if self.table_name is not None:
            result['TableName'] = self.table_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.columns = []
        if m.get('Columns') is not None:
            for k1 in m.get('Columns'):
                temp_model = main_models.GetIDEEventDetailResponseBodyEventDetailTableModelColumns()
                self.columns.append(temp_model.from_map(k1))

        if m.get('Comment') is not None:
            self.comment = m.get('Comment')

        if m.get('DataSourceName') is not None:
            self.data_source_name = m.get('DataSourceName')

        if m.get('Env') is not None:
            self.env = m.get('Env')

        if m.get('LifeCycle') is not None:
            self.life_cycle = m.get('LifeCycle')

        if m.get('Location') is not None:
            self.location = m.get('Location')

        if m.get('TableName') is not None:
            self.table_name = m.get('TableName')

        return self

class GetIDEEventDetailResponseBodyEventDetailTableModelColumns(DaraModel):
    def __init__(
        self,
        column_name: str = None,
        column_type: str = None,
        comment: str = None,
        is_partition_column: bool = None,
    ):
        # The name of the field.
        self.column_name = column_name
        # The type of the field.
        self.column_type = column_type
        # The comment of the field.
        self.comment = comment
        # Specifies whether the field is a partition field. Valid values:
        # - true: The field is a partition field.
        # - false: The field is not a partition field.
        self.is_partition_column = is_partition_column

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.column_name is not None:
            result['ColumnName'] = self.column_name

        if self.column_type is not None:
            result['ColumnType'] = self.column_type

        if self.comment is not None:
            result['Comment'] = self.comment

        if self.is_partition_column is not None:
            result['IsPartitionColumn'] = self.is_partition_column

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ColumnName') is not None:
            self.column_name = m.get('ColumnName')

        if m.get('ColumnType') is not None:
            self.column_type = m.get('ColumnType')

        if m.get('Comment') is not None:
            self.comment = m.get('Comment')

        if m.get('IsPartitionColumn') is not None:
            self.is_partition_column = m.get('IsPartitionColumn')

        return self

class GetIDEEventDetailResponseBodyEventDetailFileExecutionCommand(DaraModel):
    def __init__(
        self,
        content: str = None,
        data_source_name: str = None,
        file_id: int = None,
        file_type: int = None,
    ):
        # The file code that generates the current file version.
        self.content = content
        # The unique identifier of the data source associated with the file.
        self.data_source_name = data_source_name
        # The ID of the file.
        self.file_id = file_id
        # The file type. The code varies based on the file type. For more information, see [DataWorks node collection](https://help.aliyun.com/document_detail/600169.html).
        self.file_type = file_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content is not None:
            result['Content'] = self.content

        if self.data_source_name is not None:
            result['DataSourceName'] = self.data_source_name

        if self.file_id is not None:
            result['FileId'] = self.file_id

        if self.file_type is not None:
            result['FileType'] = self.file_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Content') is not None:
            self.content = m.get('Content')

        if m.get('DataSourceName') is not None:
            self.data_source_name = m.get('DataSourceName')

        if m.get('FileId') is not None:
            self.file_id = m.get('FileId')

        if m.get('FileType') is not None:
            self.file_type = m.get('FileType')

        return self

class GetIDEEventDetailResponseBodyEventDetailDeletedFile(DaraModel):
    def __init__(
        self,
        business_id: int = None,
        content: str = None,
        current_version: int = None,
        data_source_name: str = None,
        file_id: int = None,
        file_name: str = None,
        file_type: int = None,
        folder_id: str = None,
        node_id: int = None,
        owner: str = None,
        parent_file_id: int = None,
        use_type: str = None,
    ):
        # The ID of the workflow to which the file belongs.
        self.business_id = business_id
        # The file code that generates the current file version.
        self.content = content
        # The latest version of the current file.
        self.current_version = current_version
        # The unique identifier of the data source associated with the file.
        self.data_source_name = data_source_name
        # The ID of the file.
        self.file_id = file_id
        # The name of the file.
        self.file_name = file_name
        # The file type. The code varies based on the file type. For more information, see [DataWorks node collection](https://help.aliyun.com/document_detail/600169.html).
        self.file_type = file_type
        # The ID of the folder to which the file belongs. You can call the [GetFolder](https://help.aliyun.com/document_detail/173952.html) operation to query the file details by folder ID.
        self.folder_id = folder_id
        # The ID of the scheduling node.
        self.node_id = node_id
        # The owner of the file.
        self.owner = owner
        # The node ID of the loop node or traversal node to which the file belongs.
        self.parent_file_id = parent_file_id
        # The functional module to which the file belongs. Valid values:
        # - NORMAL: Data development
        # - MANUAL: Manual task
        # - MANUAL_BIZ: Manual workflow
        # - SKIP: Dry run scheduling in data development
        # - ADHOCQUERY: Ad hoc query
        # - COMPONENT: Component management
        self.use_type = use_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.business_id is not None:
            result['BusinessId'] = self.business_id

        if self.content is not None:
            result['Content'] = self.content

        if self.current_version is not None:
            result['CurrentVersion'] = self.current_version

        if self.data_source_name is not None:
            result['DataSourceName'] = self.data_source_name

        if self.file_id is not None:
            result['FileId'] = self.file_id

        if self.file_name is not None:
            result['FileName'] = self.file_name

        if self.file_type is not None:
            result['FileType'] = self.file_type

        if self.folder_id is not None:
            result['FolderId'] = self.folder_id

        if self.node_id is not None:
            result['NodeId'] = self.node_id

        if self.owner is not None:
            result['Owner'] = self.owner

        if self.parent_file_id is not None:
            result['ParentFileId'] = self.parent_file_id

        if self.use_type is not None:
            result['UseType'] = self.use_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BusinessId') is not None:
            self.business_id = m.get('BusinessId')

        if m.get('Content') is not None:
            self.content = m.get('Content')

        if m.get('CurrentVersion') is not None:
            self.current_version = m.get('CurrentVersion')

        if m.get('DataSourceName') is not None:
            self.data_source_name = m.get('DataSourceName')

        if m.get('FileId') is not None:
            self.file_id = m.get('FileId')

        if m.get('FileName') is not None:
            self.file_name = m.get('FileName')

        if m.get('FileType') is not None:
            self.file_type = m.get('FileType')

        if m.get('FolderId') is not None:
            self.folder_id = m.get('FolderId')

        if m.get('NodeId') is not None:
            self.node_id = m.get('NodeId')

        if m.get('Owner') is not None:
            self.owner = m.get('Owner')

        if m.get('ParentFileId') is not None:
            self.parent_file_id = m.get('ParentFileId')

        if m.get('UseType') is not None:
            self.use_type = m.get('UseType')

        return self

class GetIDEEventDetailResponseBodyEventDetailCommittedFile(DaraModel):
    def __init__(
        self,
        change_type: str = None,
        comment: str = None,
        committor: str = None,
        content: str = None,
        file_id: int = None,
        file_name: str = None,
        file_property_content: main_models.GetIDEEventDetailResponseBodyEventDetailCommittedFileFilePropertyContent = None,
        file_type: int = None,
        node_configuration: main_models.GetIDEEventDetailResponseBodyEventDetailCommittedFileNodeConfiguration = None,
        node_id: int = None,
        use_type: str = None,
    ):
        # The change type of the current file version. Valid values: CREATE, UPDATE, and DELETE.
        self.change_type = change_type
        # The description of the current file version.
        self.comment = comment
        # The ID of the Alibaba Cloud user who generated the current file version.
        self.committor = committor
        # The file code that generates the current file version.
        self.content = content
        # The ID of the file.
        self.file_id = file_id
        # The name of the file.
        self.file_name = file_name
        # The additional properties of the file.
        self.file_property_content = file_property_content
        # The file type. The code varies based on the file type. For more information, see [DataWorks node collection](https://help.aliyun.com/document_detail/600169.html).
        self.file_type = file_type
        # The scheduling property configurations of the file.
        self.node_configuration = node_configuration
        # The ID of the scheduling node.
        self.node_id = node_id
        # The functional module to which the file belongs. Valid values:
        # - NORMAL: Data development
        # - MANUAL: Manual task
        # - MANUAL_BIZ: Manual workflow
        # - SKIP: Dry run scheduling in data development
        # - ADHOCQUERY: Ad hoc query
        # - COMPONENT: Component management
        self.use_type = use_type

    def validate(self):
        if self.file_property_content:
            self.file_property_content.validate()
        if self.node_configuration:
            self.node_configuration.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.change_type is not None:
            result['ChangeType'] = self.change_type

        if self.comment is not None:
            result['Comment'] = self.comment

        if self.committor is not None:
            result['Committor'] = self.committor

        if self.content is not None:
            result['Content'] = self.content

        if self.file_id is not None:
            result['FileId'] = self.file_id

        if self.file_name is not None:
            result['FileName'] = self.file_name

        if self.file_property_content is not None:
            result['FilePropertyContent'] = self.file_property_content.to_map()

        if self.file_type is not None:
            result['FileType'] = self.file_type

        if self.node_configuration is not None:
            result['NodeConfiguration'] = self.node_configuration.to_map()

        if self.node_id is not None:
            result['NodeId'] = self.node_id

        if self.use_type is not None:
            result['UseType'] = self.use_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ChangeType') is not None:
            self.change_type = m.get('ChangeType')

        if m.get('Comment') is not None:
            self.comment = m.get('Comment')

        if m.get('Committor') is not None:
            self.committor = m.get('Committor')

        if m.get('Content') is not None:
            self.content = m.get('Content')

        if m.get('FileId') is not None:
            self.file_id = m.get('FileId')

        if m.get('FileName') is not None:
            self.file_name = m.get('FileName')

        if m.get('FilePropertyContent') is not None:
            temp_model = main_models.GetIDEEventDetailResponseBodyEventDetailCommittedFileFilePropertyContent()
            self.file_property_content = temp_model.from_map(m.get('FilePropertyContent'))

        if m.get('FileType') is not None:
            self.file_type = m.get('FileType')

        if m.get('NodeConfiguration') is not None:
            temp_model = main_models.GetIDEEventDetailResponseBodyEventDetailCommittedFileNodeConfiguration()
            self.node_configuration = temp_model.from_map(m.get('NodeConfiguration'))

        if m.get('NodeId') is not None:
            self.node_id = m.get('NodeId')

        if m.get('UseType') is not None:
            self.use_type = m.get('UseType')

        return self

class GetIDEEventDetailResponseBodyEventDetailCommittedFileNodeConfiguration(DaraModel):
    def __init__(
        self,
        auto_rerun_interval_millis: int = None,
        auto_rerun_times: int = None,
        cron_express: str = None,
        cycle_type: str = None,
        dependent_node_id_list: str = None,
        dependent_type: str = None,
        input_list: List[main_models.GetIDEEventDetailResponseBodyEventDetailCommittedFileNodeConfigurationInputList] = None,
        output_list: List[main_models.GetIDEEventDetailResponseBodyEventDetailCommittedFileNodeConfigurationOutputList] = None,
        para_value: str = None,
        rerun_mode: str = None,
        resource_group_id: int = None,
        scheduler_type: str = None,
    ):
        # The interval for automatic reruns, in milliseconds.
        self.auto_rerun_interval_millis = auto_rerun_interval_millis
        # The number of automatic reruns.
        self.auto_rerun_times = auto_rerun_times
        # The cron expression for scheduling.
        self.cron_express = cron_express
        # The type of the scheduling cycle. Valid values: NOT_DAY (minute and hour) and DAY (day, week, and month).
        # 
        # This parameter corresponds to the "Scheduling configuration > Time attributes > Scheduling cycle" setting for data development tasks in the [DataWorks console](https://workbench.data.aliyun.com/console).
        self.cycle_type = cycle_type
        # The IDs of the nodes on which the current file depends. This parameter is used for the Settings of the specific node IDs on which the current file depends when the DependentType parameter settings are set to USER_DEFINE. Separate multiple node IDs with commas (,).
        # 
        # This parameter corresponds to the Settings in "Scheduling Settings > Scheduling dependencies > Cross-epoch dependencies (formerly Previous epoch)" for data development tasks in the [DataWorks console](https://workbench.data.aliyun.com/console) when "Other nodes" is selected for the dependent item.
        self.dependent_node_id_list = dependent_node_id_list
        # The method used to depend on the previous cycle. Valid values:
        # - SELF: The dependent item is the current node.
        # - CHILD: The dependent item is the first-level child node.
        # - USER_DEFINE: The dependent item is another node.
        # - NONE: No dependent item is selected, which means the node does not depend on the previous cycle.
        self.dependent_type = dependent_type
        # The output information of the upstream files on which the file depends.
        self.input_list = input_list
        # The output information of the file.
        self.output_list = output_list
        # The scheduling parameters.
        # 
        # This parameter corresponds to the "Scheduling configuration > Parameters" setting for data development tasks in the [DataWorks console](https://workbench.data.aliyun.com/console). For more information, see [Scheduling parameters](https://help.aliyun.com/document_detail/137548.html).
        self.para_value = para_value
        # The rerun mode. Valid values:
        # - ALL_ALLOWED: The node can be rerun after a successful or failed run.
        # - FAILURE_ALLOWED: The node cannot be rerun after a successful run, but can be rerun after a failed run.
        # - ALL_DENIED: The node cannot be rerun regardless of whether the previous run was successful or failed.
        # 
        # This parameter corresponds to the "Scheduling configuration > Time attributes > Rerun mode" setting for data development tasks in the [DataWorks console](https://workbench.data.aliyun.com/console).
        self.rerun_mode = rerun_mode
        # The resource group used when the task is executed after the file is deployed as a task. You can call the [ListResourceGroups](https://help.aliyun.com/document_detail/173913.html) operation to obtain the list of available resource groups in the workspace.
        self.resource_group_id = resource_group_id
        # The scheduling type. Valid values:
        # - NORMAL: Normal scheduled task
        # - MANUAL: Manual task, which is not scheduled on a daily basis and corresponds to a node under a manual workflow
        # - PAUSE: Paused task
        # - SKIP: Dry run task, which is scheduled on a daily basis but is directly set to successful when the scheduling is started
        self.scheduler_type = scheduler_type

    def validate(self):
        if self.input_list:
            for v1 in self.input_list:
                 if v1:
                    v1.validate()
        if self.output_list:
            for v1 in self.output_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auto_rerun_interval_millis is not None:
            result['AutoRerunIntervalMillis'] = self.auto_rerun_interval_millis

        if self.auto_rerun_times is not None:
            result['AutoRerunTimes'] = self.auto_rerun_times

        if self.cron_express is not None:
            result['CronExpress'] = self.cron_express

        if self.cycle_type is not None:
            result['CycleType'] = self.cycle_type

        if self.dependent_node_id_list is not None:
            result['DependentNodeIdList'] = self.dependent_node_id_list

        if self.dependent_type is not None:
            result['DependentType'] = self.dependent_type

        result['InputList'] = []
        if self.input_list is not None:
            for k1 in self.input_list:
                result['InputList'].append(k1.to_map() if k1 else None)

        result['OutputList'] = []
        if self.output_list is not None:
            for k1 in self.output_list:
                result['OutputList'].append(k1.to_map() if k1 else None)

        if self.para_value is not None:
            result['ParaValue'] = self.para_value

        if self.rerun_mode is not None:
            result['RerunMode'] = self.rerun_mode

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.scheduler_type is not None:
            result['SchedulerType'] = self.scheduler_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AutoRerunIntervalMillis') is not None:
            self.auto_rerun_interval_millis = m.get('AutoRerunIntervalMillis')

        if m.get('AutoRerunTimes') is not None:
            self.auto_rerun_times = m.get('AutoRerunTimes')

        if m.get('CronExpress') is not None:
            self.cron_express = m.get('CronExpress')

        if m.get('CycleType') is not None:
            self.cycle_type = m.get('CycleType')

        if m.get('DependentNodeIdList') is not None:
            self.dependent_node_id_list = m.get('DependentNodeIdList')

        if m.get('DependentType') is not None:
            self.dependent_type = m.get('DependentType')

        self.input_list = []
        if m.get('InputList') is not None:
            for k1 in m.get('InputList'):
                temp_model = main_models.GetIDEEventDetailResponseBodyEventDetailCommittedFileNodeConfigurationInputList()
                self.input_list.append(temp_model.from_map(k1))

        self.output_list = []
        if m.get('OutputList') is not None:
            for k1 in m.get('OutputList'):
                temp_model = main_models.GetIDEEventDetailResponseBodyEventDetailCommittedFileNodeConfigurationOutputList()
                self.output_list.append(temp_model.from_map(k1))

        if m.get('ParaValue') is not None:
            self.para_value = m.get('ParaValue')

        if m.get('RerunMode') is not None:
            self.rerun_mode = m.get('RerunMode')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('SchedulerType') is not None:
            self.scheduler_type = m.get('SchedulerType')

        return self

class GetIDEEventDetailResponseBodyEventDetailCommittedFileNodeConfigurationOutputList(DaraModel):
    def __init__(
        self,
        output: str = None,
        ref_table_name: str = None,
    ):
        # The output name of the file.
        # 
        # This parameter corresponds to the "Output name" under "Scheduling configuration > Scheduling dependencies > Output name of the current node" for data development tasks in the [DataWorks console](https://workbench.data.aliyun.com/console).
        self.output = output
        # The output table name of the file.
        # 
        # This parameter corresponds to the "Output table name" under "Scheduling configuration > Scheduling dependencies > Output name of the current node" for data development tasks in the [DataWorks console](https://workbench.data.aliyun.com/console).
        self.ref_table_name = ref_table_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.output is not None:
            result['Output'] = self.output

        if self.ref_table_name is not None:
            result['RefTableName'] = self.ref_table_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Output') is not None:
            self.output = m.get('Output')

        if m.get('RefTableName') is not None:
            self.ref_table_name = m.get('RefTableName')

        return self

class GetIDEEventDetailResponseBodyEventDetailCommittedFileNodeConfigurationInputList(DaraModel):
    def __init__(
        self,
        input: str = None,
        parse_type: str = None,
    ):
        # The output name of the upstream file on which the file depends.
        # 
        # This parameter corresponds to the "Upstream node output name" under "Scheduling configuration > Scheduling dependencies > Dependent upstream nodes" for data development tasks in the [DataWorks console](https://workbench.data.aliyun.com/console).
        self.input = input
        # The method used to configure file dependencies. Valid values:
        # - MANUAL: Manual configuration
        # - AUTO: Automatic parsing
        self.parse_type = parse_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.input is not None:
            result['Input'] = self.input

        if self.parse_type is not None:
            result['ParseType'] = self.parse_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Input') is not None:
            self.input = m.get('Input')

        if m.get('ParseType') is not None:
            self.parse_type = m.get('ParseType')

        return self

class GetIDEEventDetailResponseBodyEventDetailCommittedFileFilePropertyContent(DaraModel):
    def __init__(
        self,
        business_id: int = None,
        current_version: int = None,
        data_source_name: str = None,
        folder_id: str = None,
        owner: str = None,
        parent_file_id: int = None,
    ):
        # The ID of the workflow to which the file belongs.
        self.business_id = business_id
        # The latest version of the current file.
        self.current_version = current_version
        # The unique identifier of the data source associated with the file.
        self.data_source_name = data_source_name
        # The ID of the folder to which the file belongs. You can call the [GetFolder](https://help.aliyun.com/document_detail/173952.html) operation to query the file details by folder ID.
        self.folder_id = folder_id
        # The owner of the file.
        self.owner = owner
        # The node ID of the loop node or traversal node to which the file belongs.
        self.parent_file_id = parent_file_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.business_id is not None:
            result['BusinessId'] = self.business_id

        if self.current_version is not None:
            result['CurrentVersion'] = self.current_version

        if self.data_source_name is not None:
            result['DataSourceName'] = self.data_source_name

        if self.folder_id is not None:
            result['FolderId'] = self.folder_id

        if self.owner is not None:
            result['Owner'] = self.owner

        if self.parent_file_id is not None:
            result['ParentFileId'] = self.parent_file_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BusinessId') is not None:
            self.business_id = m.get('BusinessId')

        if m.get('CurrentVersion') is not None:
            self.current_version = m.get('CurrentVersion')

        if m.get('DataSourceName') is not None:
            self.data_source_name = m.get('DataSourceName')

        if m.get('FolderId') is not None:
            self.folder_id = m.get('FolderId')

        if m.get('Owner') is not None:
            self.owner = m.get('Owner')

        if m.get('ParentFileId') is not None:
            self.parent_file_id = m.get('ParentFileId')

        return self

