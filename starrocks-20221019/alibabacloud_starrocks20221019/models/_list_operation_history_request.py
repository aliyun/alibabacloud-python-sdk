# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListOperationHistoryRequest(DaraModel):
    def __init__(
        self,
        end_time: int = None,
        instance_id: str = None,
        operation_id: str = None,
        operation_status: str = None,
        operation_type: str = None,
        page_number: int = None,
        page_size: int = None,
        start_time: int = None,
    ):
        # The end time of the operation. The time is a UNIX timestamp in milliseconds.
        self.end_time = end_time
        # The instance ID.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The operation ID.
        self.operation_id = operation_id
        # The operation status. Valid values:
        # - COMPLETED: completed
        # - TERMINATED: terminated
        # - HUMAN_PROCESSING: pending manual processing
        self.operation_status = operation_status
        # The operation type. Valid values:
        # - trial_to_official: upgrade from the trial edition to the standard edition
        # - upgrade_version: version upgrade
        # - update_configuration: configuration update
        # - update_public_network_status: update the public network status
        # - create_cluster: create a cluster
        # - delete_cluster: delete a cluster
        # - disable_cluster: stop a cluster
        # - enable_cluster: recover a cluster
        # - restart_cluster: restart a cluster
        # - migrate_cluster: migrate a cluster
        # - renew_cluster: cluster renewal
        # - modify_charge_type: change the billing method
        # - UPGRADE: upgrade a cluster
        # - DOWNGRADE: downgrade a cluster
        # - create_node_group: create a node group
        # - delete_node_group: delete a node group
        # - disable_node_group: stop a node group
        # - enable_node_group: recover a node group
        # - sre_operation: perform O&M on a cluster
        # - resource_change: resource change
        # - disable_postpaid_resource: disable pay-as-you-go resources
        # - enable_postpaid_resource: recover pay-as-you-go resources
        # - restart_node_group: restart a compute group
        # - enable_ha_cluster: enable high availability (HA) for a cluster to keep it active
        # - restart_node: restart a node
        # - backup: data backup
        # - delete_backup: delete a data backup
        # - cancel_backup_task: cancel a data backup task
        # - modify_timezone: change the system time zone
        # - restore: recover data
        # - switch_az: switch the primary and secondary active zones
        # - rollback_upgrade_version: roll back a version upgrade
        # - scale_out_fe: scale out FE nodes
        # - scale_in_fe: scale in FE nodes
        # - upgrade_fe_cu: upgrade FE CU specifications
        # - downgrade_fe_cu: decrease the quota of FE CU specifications
        # - increase_fe_disk_size: increase the FE disk size
        # - decrease_fe_disk_size: decrease the FE disk size
        # - increase_fe_disk_number: increase the number of FE disks
        # - decrease_fe_disk_number: decrease the number of FE disks
        # - upgrade_fe_disk_performance_level: upgrade the FE disk performance level (PL)
        # - downgrade_fe_disk_performance_level: decrease the quota of the FE disk performance level (PL)
        # - create_agent: create an agent
        # - upgrade_agent_cu: upgrade agent CU specifications
        # - scale_out_be: scale out BE nodes
        # - scale_in_be: scale in BE nodes
        # - upgrade_be_cu: upgrade BE CU specifications
        # - downgrade_be_cu: decrease the quota of BE CU specifications
        # - increase_be_disk_size: increase the BE disk size
        # - decrease_be_disk_size: decrease the BE disk size
        # - increase_be_disk_number: increase the number of BE disks
        # - decrease_be_disk_number: decrease the number of BE disks
        # - upgrade_be_disk_performance_level: upgrade the BE disk performance level (PL)
        # - downgrade_be_disk_performance_level: decrease the quota of the BE disk performance level (PL)
        # - upgrade_be_spec_type: upgrade the BE specification type
        # - downgrade_be_spec_type: decrease the quota of the BE specification type
        # - scale_out_cn: scale out CN nodes
        # - scale_in_cn: scale in CN nodes
        # - upgrade_cn_cu: upgrade CN CU specifications
        # - downgrade_cn_cu: decrease the quota of CN CU specifications
        # - increase_cn_disk_size: increase the CN disk size
        # - decrease_cn_disk_size: decrease the CN disk size
        # - increase_cn_disk_number: increase the number of CN disks
        # - decrease_cn_disk_number: decrease the number of CN disks
        # - upgrade_cn_disk_performance: upgrade the CN disk performance level (PL)
        # - downgrade_cn_disk_performance: decrease the quota of the CN disk performance level (PL)
        # - upgrade_cn_spec_type: upgrade the CN specification type
        # - downgrade_cn_spec_type: decrease the quota of the CN specification type
        # - elastic_scale_out_cn: elastically scale out CN nodes
        # - elastic_scale_in_cn: elastically scale in CN nodes
        self.operation_type = operation_type
        # The page number. Default value: 1.
        self.page_number = page_number
        # The number of entries per page in a paging query. Default value: 10.
        self.page_size = page_size
        # The start time of the operation. The time is a UNIX timestamp in milliseconds.
        self.start_time = start_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.operation_id is not None:
            result['OperationId'] = self.operation_id

        if self.operation_status is not None:
            result['OperationStatus'] = self.operation_status

        if self.operation_type is not None:
            result['OperationType'] = self.operation_type

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('OperationId') is not None:
            self.operation_id = m.get('OperationId')

        if m.get('OperationStatus') is not None:
            self.operation_status = m.get('OperationStatus')

        if m.get('OperationType') is not None:
            self.operation_type = m.get('OperationType')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        return self

