# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_rds20140815 import models as main_models
from darabonba.model import DaraModel

class DescribeIntelligentAuditConfigsResponseBody(DaraModel):
    def __init__(
        self,
        enabled_count: int = None,
        failed_count: int = None,
        items: List[main_models.DescribeIntelligentAuditConfigsResponseBodyItems] = None,
        next_token: str = None,
        page_count: int = None,
        pending_count: int = None,
        request_id: str = None,
        total_count: int = None,
    ):
        # The number of instances for which SQL analysis is enabled.
        self.enabled_count = enabled_count
        # The number of instances that failed to be queried or configured.
        self.failed_count = failed_count
        # The list of SQL analysis configurations for instances.
        self.items = items
        # The cursor for the next page. An empty value indicates that the last page is reached.
        self.next_token = next_token
        # The number of instances returned on the current page.
        self.page_count = page_count
        # The number of instances whose configurations are being changed.
        self.pending_count = pending_count
        # The request ID.
        self.request_id = request_id
        # The total number of returned instances in specified instance mode. This field is not returned in discovery mode.
        self.total_count = total_count

    def validate(self):
        if self.items:
            for v1 in self.items:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enabled_count is not None:
            result['EnabledCount'] = self.enabled_count

        if self.failed_count is not None:
            result['FailedCount'] = self.failed_count

        result['Items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['Items'].append(k1.to_map() if k1 else None)

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.page_count is not None:
            result['PageCount'] = self.page_count

        if self.pending_count is not None:
            result['PendingCount'] = self.pending_count

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EnabledCount') is not None:
            self.enabled_count = m.get('EnabledCount')

        if m.get('FailedCount') is not None:
            self.failed_count = m.get('FailedCount')

        self.items = []
        if m.get('Items') is not None:
            for k1 in m.get('Items'):
                temp_model = main_models.DescribeIntelligentAuditConfigsResponseBodyItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('PageCount') is not None:
            self.page_count = m.get('PageCount')

        if m.get('PendingCount') is not None:
            self.pending_count = m.get('PendingCount')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class DescribeIntelligentAuditConfigsResponseBodyItems(DaraModel):
    def __init__(
        self,
        audit_enabled: bool = None,
        audit_retention_days: int = None,
        audit_status: str = None,
        config_updated_at: int = None,
        dbinstance_name: str = None,
        delivery_mode: str = None,
        engine: str = None,
        error_code: str = None,
        error_message: str = None,
        keep_old_audit: bool = None,
        last_task_id: int = None,
        pending_reason: str = None,
        region_id: str = None,
        retention_cleanup_enabled: bool = None,
    ):
        # The SQL analysis switch flag. This field is read separately from AuditStatus. Do not infer that SQL analysis is enabled based solely on a successful request.
        self.audit_enabled = audit_enabled
        # The retention period of SQL analysis details for the instance, in days. Valid values: 7, 30, 90, 180, and 365. If this parameter is omitted, the existing configuration is retained. The default value for the first configuration is 7.
        self.audit_retention_days = audit_retention_days
        # The current status of SQL analysis. Valid values: DISABLED, PENDING, ACTIVE, FAILED, UNKNOWN, and UNSUPPORTED. PENDING indicates that the configuration is not complete.
        self.audit_status = audit_status
        # The time when the configuration was updated. The value is a UNIX timestamp in milliseconds.
        self.config_updated_at = config_updated_at
        # The ID of the ApsaraDB RDS instance. The instance must belong to the current caller account.
        self.dbinstance_name = dbinstance_name
        # The SQL analysis delivery mode returned by the current service. The value is displayed as actually returned. Do not infer billing or completeness based on the name.
        self.delivery_mode = delivery_mode
        # The database DPI engine identifier, such as mysql. Do not infer the availability of a specific DPI engine version based on this field.
        self.engine = engine
        # The error code of the current failed item or task. The actual returned value prevails.
        self.error_code = error_code
        # The error message of the current failed item or task. Retain the RequestId for troubleshooting.
        self.error_message = error_message
        # Specifies whether to retain the original audit log delivery configuration. If this parameter is omitted, the existing configuration is retained. The default value for the first configuration is true.
        self.keep_old_audit = keep_old_audit
        # The ID of the most recent SQL analysis change task for the instance. You can use this ID to query the task by calling the DescribeTaskInfo operation.
        self.last_task_id = last_task_id
        # The current pending or exception reason. An empty value does not independently prove that the task is complete.
        self.pending_reason = pending_reason
        # The region ID of the instance. The request uses the ApsaraDB RDS endpoint of this region.
        self.region_id = region_id
        # The retention period cleanup switch returned by the service. Do not infer that cleanup is enabled based solely on the retention period.
        self.retention_cleanup_enabled = retention_cleanup_enabled

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.audit_enabled is not None:
            result['AuditEnabled'] = self.audit_enabled

        if self.audit_retention_days is not None:
            result['AuditRetentionDays'] = self.audit_retention_days

        if self.audit_status is not None:
            result['AuditStatus'] = self.audit_status

        if self.config_updated_at is not None:
            result['ConfigUpdatedAt'] = self.config_updated_at

        if self.dbinstance_name is not None:
            result['DBInstanceName'] = self.dbinstance_name

        if self.delivery_mode is not None:
            result['DeliveryMode'] = self.delivery_mode

        if self.engine is not None:
            result['Engine'] = self.engine

        if self.error_code is not None:
            result['ErrorCode'] = self.error_code

        if self.error_message is not None:
            result['ErrorMessage'] = self.error_message

        if self.keep_old_audit is not None:
            result['KeepOldAudit'] = self.keep_old_audit

        if self.last_task_id is not None:
            result['LastTaskId'] = self.last_task_id

        if self.pending_reason is not None:
            result['PendingReason'] = self.pending_reason

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.retention_cleanup_enabled is not None:
            result['RetentionCleanupEnabled'] = self.retention_cleanup_enabled

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AuditEnabled') is not None:
            self.audit_enabled = m.get('AuditEnabled')

        if m.get('AuditRetentionDays') is not None:
            self.audit_retention_days = m.get('AuditRetentionDays')

        if m.get('AuditStatus') is not None:
            self.audit_status = m.get('AuditStatus')

        if m.get('ConfigUpdatedAt') is not None:
            self.config_updated_at = m.get('ConfigUpdatedAt')

        if m.get('DBInstanceName') is not None:
            self.dbinstance_name = m.get('DBInstanceName')

        if m.get('DeliveryMode') is not None:
            self.delivery_mode = m.get('DeliveryMode')

        if m.get('Engine') is not None:
            self.engine = m.get('Engine')

        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('ErrorMessage') is not None:
            self.error_message = m.get('ErrorMessage')

        if m.get('KeepOldAudit') is not None:
            self.keep_old_audit = m.get('KeepOldAudit')

        if m.get('LastTaskId') is not None:
            self.last_task_id = m.get('LastTaskId')

        if m.get('PendingReason') is not None:
            self.pending_reason = m.get('PendingReason')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('RetentionCleanupEnabled') is not None:
            self.retention_cleanup_enabled = m.get('RetentionCleanupEnabled')

        return self

