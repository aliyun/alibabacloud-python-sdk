# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_hcs_mgw20240626 import models as main_models
from darabonba.model import DaraModel

class CreateJobInfo(DaraModel):
    def __init__(
        self,
        appendable_to_normal: bool = None,
        audit: main_models.Audit = None,
        convert_symlink_target: bool = None,
        create_report: bool = None,
        dest_address: str = None,
        enable_increment: bool = None,
        enable_multi_versioning: bool = None,
        filter_rule: main_models.FilterRule = None,
        import_qos: main_models.ImportQos = None,
        name: str = None,
        overwrite_mode: str = None,
        parent_version: str = None,
        schedule_rule: main_models.ScheduleRule = None,
        src_address: str = None,
        tags: str = None,
        target_storage_class: str = None,
        transfer_mode: str = None,
        with_last_modify_time: bool = None,
        with_storage_class: bool = None,
    ):
        # Specifies whether to migrate appendable files as normal or multipart files. Default value: false.
        self.appendable_to_normal = appendable_to_normal
        # The audit method.
        self.audit = audit
        # Specifies whether to convert the symbolic link target. When the source and destination data addresses are OSS to local, local to OSS, or local to local, you can specify this parameter to convert the symbolic link target so that the migrated symbolic links can be accessed normally.
        self.convert_symlink_target = convert_symlink_target
        # Specifies whether to create a migration report.
        self.create_report = create_report
        # The destination data address name.
        # 
        # This parameter is required.
        self.dest_address = dest_address
        # Specifies whether the task is an incremental synchronization task. Set this parameter to true for synchronization tasks. If this is an incremental task, the source data address must have QueueConfig configured. Default value: false.
        self.enable_increment = enable_increment
        # Specifies whether to migrate multiple versions. Multi-version migration is not supported.
        self.enable_multi_versioning = enable_multi_versioning
        # The filter rule.
        self.filter_rule = filter_rule
        # The task throttling.
        self.import_qos = import_qos
        # The task name. Valid values: lowercase letters, digits, and special characters such as hyphens (-) and underscores (_). The name must be 3 to 63 characters in length, case-sensitive, and UTF-8 encoded. It cannot start with a hyphen (-) or an underscore (_), and cannot be empty.
        # 
        # This parameter is required.
        self.name = name
        # The file overwrite mode. Valid values:
        # - never: Do not overwrite.
        # - always: Overwrite.
        # 
        # This parameter is required.
        self.overwrite_mode = overwrite_mode
        # The parent task ID. You can specify the parent task ID when you create a subtask to retry failed files.
        self.parent_version = parent_version
        # The scheduling rule.
        self.schedule_rule = schedule_rule
        # The source data address name.
        # 
        # This parameter is required.
        self.src_address = src_address
        # The tags in key-value format. Allowed characters: uppercase and lowercase letters, digits, and special characters such as hyphens (-), underscores (_), and commas (,). Maximum length: 1,024 characters.
        self.tags = tags
        # The storage class of the destination file. The destination address must be OSS. Valid values: Standard, IA, Archive, ColdArchive, and DeepColdArchive.
        self.target_storage_class = target_storage_class
        # The file transfer mode. Valid values:
        # - all: Full transfer.
        # - lastmodified: Incremental transfer.
        # You can combine OverwriteMode and TransferMode as follows:
        # - always and all: Force overwrite.
        # - always and lastmodified: Overwrite based on the last modified time of the file.
        # - never and empty value: Do not overwrite files with the same name.
        # 
        # This parameter is required.
        self.transfer_mode = transfer_mode
        # Specifies whether to retain the last modified time. Default value: true.
        self.with_last_modify_time = with_last_modify_time
        # Specifies whether to migrate the storage class property. This is only allowed for OSS-to-OSS migration.
        self.with_storage_class = with_storage_class

    def validate(self):
        if self.audit:
            self.audit.validate()
        if self.filter_rule:
            self.filter_rule.validate()
        if self.import_qos:
            self.import_qos.validate()
        if self.schedule_rule:
            self.schedule_rule.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.appendable_to_normal is not None:
            result['AppendableToNormal'] = self.appendable_to_normal

        if self.audit is not None:
            result['Audit'] = self.audit.to_map()

        if self.convert_symlink_target is not None:
            result['ConvertSymlinkTarget'] = self.convert_symlink_target

        if self.create_report is not None:
            result['CreateReport'] = self.create_report

        if self.dest_address is not None:
            result['DestAddress'] = self.dest_address

        if self.enable_increment is not None:
            result['EnableIncrement'] = self.enable_increment

        if self.enable_multi_versioning is not None:
            result['EnableMultiVersioning'] = self.enable_multi_versioning

        if self.filter_rule is not None:
            result['FilterRule'] = self.filter_rule.to_map()

        if self.import_qos is not None:
            result['ImportQos'] = self.import_qos.to_map()

        if self.name is not None:
            result['Name'] = self.name

        if self.overwrite_mode is not None:
            result['OverwriteMode'] = self.overwrite_mode

        if self.parent_version is not None:
            result['ParentVersion'] = self.parent_version

        if self.schedule_rule is not None:
            result['ScheduleRule'] = self.schedule_rule.to_map()

        if self.src_address is not None:
            result['SrcAddress'] = self.src_address

        if self.tags is not None:
            result['Tags'] = self.tags

        if self.target_storage_class is not None:
            result['TargetStorageClass'] = self.target_storage_class

        if self.transfer_mode is not None:
            result['TransferMode'] = self.transfer_mode

        if self.with_last_modify_time is not None:
            result['WithLastModifyTime'] = self.with_last_modify_time

        if self.with_storage_class is not None:
            result['WithStorageClass'] = self.with_storage_class

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AppendableToNormal') is not None:
            self.appendable_to_normal = m.get('AppendableToNormal')

        if m.get('Audit') is not None:
            temp_model = main_models.Audit()
            self.audit = temp_model.from_map(m.get('Audit'))

        if m.get('ConvertSymlinkTarget') is not None:
            self.convert_symlink_target = m.get('ConvertSymlinkTarget')

        if m.get('CreateReport') is not None:
            self.create_report = m.get('CreateReport')

        if m.get('DestAddress') is not None:
            self.dest_address = m.get('DestAddress')

        if m.get('EnableIncrement') is not None:
            self.enable_increment = m.get('EnableIncrement')

        if m.get('EnableMultiVersioning') is not None:
            self.enable_multi_versioning = m.get('EnableMultiVersioning')

        if m.get('FilterRule') is not None:
            temp_model = main_models.FilterRule()
            self.filter_rule = temp_model.from_map(m.get('FilterRule'))

        if m.get('ImportQos') is not None:
            temp_model = main_models.ImportQos()
            self.import_qos = temp_model.from_map(m.get('ImportQos'))

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('OverwriteMode') is not None:
            self.overwrite_mode = m.get('OverwriteMode')

        if m.get('ParentVersion') is not None:
            self.parent_version = m.get('ParentVersion')

        if m.get('ScheduleRule') is not None:
            temp_model = main_models.ScheduleRule()
            self.schedule_rule = temp_model.from_map(m.get('ScheduleRule'))

        if m.get('SrcAddress') is not None:
            self.src_address = m.get('SrcAddress')

        if m.get('Tags') is not None:
            self.tags = m.get('Tags')

        if m.get('TargetStorageClass') is not None:
            self.target_storage_class = m.get('TargetStorageClass')

        if m.get('TransferMode') is not None:
            self.transfer_mode = m.get('TransferMode')

        if m.get('WithLastModifyTime') is not None:
            self.with_last_modify_time = m.get('WithLastModifyTime')

        if m.get('WithStorageClass') is not None:
            self.with_storage_class = m.get('WithStorageClass')

        return self

