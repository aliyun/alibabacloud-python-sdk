# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_winnexo20260512 import models as main_models
from darabonba.model import DaraModel

class QueryWorkItemFeedResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        entries: List[main_models.QueryWorkItemFeedResponseBodyEntries] = None,
        has_more: bool = None,
        message: str = None,
        next_cursor: str = None,
        request_id: str = None,
        scope_counts: Dict[str, Any] = None,
        status_counts: Dict[str, Any] = None,
        total_entry_count: int = None,
        total_work_item_count: int = None,
    ):
        # The business status code. A value of 200 indicates success.
        self.code = code
        # The entries on the current page. The entryType field determines which fields take effect: item for WORK_ITEM, and aggregation fields for TASK_GROUP.
        self.entries = entries
        # Indicates whether more data is available.
        self.has_more = has_more
        # The error description.
        self.message = message
        # The cursor for the next page.
        self.next_cursor = next_cursor
        # The request tracking ID.
        self.request_id = request_id
        # The counts of items in the visible pool by personal scope.
        self.scope_counts = scope_counts
        # The counts of items in the visible pool by business status.
        self.status_counts = status_counts
        # The total number of entries in the visible pool.
        self.total_entry_count = total_entry_count
        # The total number of work items in the visible pool.
        self.total_work_item_count = total_work_item_count

    def validate(self):
        if self.entries:
            for v1 in self.entries:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        result['entries'] = []
        if self.entries is not None:
            for k1 in self.entries:
                result['entries'].append(k1.to_map() if k1 else None)

        if self.has_more is not None:
            result['hasMore'] = self.has_more

        if self.message is not None:
            result['message'] = self.message

        if self.next_cursor is not None:
            result['nextCursor'] = self.next_cursor

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.scope_counts is not None:
            result['scopeCounts'] = self.scope_counts

        if self.status_counts is not None:
            result['statusCounts'] = self.status_counts

        if self.total_entry_count is not None:
            result['totalEntryCount'] = self.total_entry_count

        if self.total_work_item_count is not None:
            result['totalWorkItemCount'] = self.total_work_item_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        self.entries = []
        if m.get('entries') is not None:
            for k1 in m.get('entries'):
                temp_model = main_models.QueryWorkItemFeedResponseBodyEntries()
                self.entries.append(temp_model.from_map(k1))

        if m.get('hasMore') is not None:
            self.has_more = m.get('hasMore')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('nextCursor') is not None:
            self.next_cursor = m.get('nextCursor')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('scopeCounts') is not None:
            self.scope_counts = m.get('scopeCounts')

        if m.get('statusCounts') is not None:
            self.status_counts = m.get('statusCounts')

        if m.get('totalEntryCount') is not None:
            self.total_entry_count = m.get('totalEntryCount')

        if m.get('totalWorkItemCount') is not None:
            self.total_work_item_count = m.get('totalWorkItemCount')

        return self

class QueryWorkItemFeedResponseBodyEntries(DaraModel):
    def __init__(
        self,
        entry_type: str = None,
        has_more_children: bool = None,
        item: main_models.QueryWorkItemFeedResponseBodyEntriesItem = None,
        items: List[main_models.QueryWorkItemFeedResponseBodyEntriesItems] = None,
        latest_work_item_at: str = None,
        matched_work_item_count: int = None,
        source_task_id: str = None,
        task_name: str = None,
    ):
        # The entry type.
        self.entry_type = entry_type
        # Indicates whether there are more child items to be displayed.
        self.has_more_children = has_more_children
        # The content of a regular work item row.
        self.item = item
        # The latest five work items in the task aggregation row.
        self.items = items
        # The time of the latest work item, in ISO 8601 format.
        self.latest_work_item_at = latest_work_item_at
        # The total number of matched work items.
        self.matched_work_item_count = matched_work_item_count
        # The source task ID.
        self.source_task_id = source_task_id
        # The task name.
        self.task_name = task_name

    def validate(self):
        if self.item:
            self.item.validate()
        if self.items:
            for v1 in self.items:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.entry_type is not None:
            result['entryType'] = self.entry_type

        if self.has_more_children is not None:
            result['hasMoreChildren'] = self.has_more_children

        if self.item is not None:
            result['item'] = self.item.to_map()

        result['items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['items'].append(k1.to_map() if k1 else None)

        if self.latest_work_item_at is not None:
            result['latestWorkItemAt'] = self.latest_work_item_at

        if self.matched_work_item_count is not None:
            result['matchedWorkItemCount'] = self.matched_work_item_count

        if self.source_task_id is not None:
            result['sourceTaskId'] = self.source_task_id

        if self.task_name is not None:
            result['taskName'] = self.task_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('entryType') is not None:
            self.entry_type = m.get('entryType')

        if m.get('hasMoreChildren') is not None:
            self.has_more_children = m.get('hasMoreChildren')

        if m.get('item') is not None:
            temp_model = main_models.QueryWorkItemFeedResponseBodyEntriesItem()
            self.item = temp_model.from_map(m.get('item'))

        self.items = []
        if m.get('items') is not None:
            for k1 in m.get('items'):
                temp_model = main_models.QueryWorkItemFeedResponseBodyEntriesItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('latestWorkItemAt') is not None:
            self.latest_work_item_at = m.get('latestWorkItemAt')

        if m.get('matchedWorkItemCount') is not None:
            self.matched_work_item_count = m.get('matchedWorkItemCount')

        if m.get('sourceTaskId') is not None:
            self.source_task_id = m.get('sourceTaskId')

        if m.get('taskName') is not None:
            self.task_name = m.get('taskName')

        return self

class QueryWorkItemFeedResponseBodyEntriesItems(DaraModel):
    def __init__(
        self,
        acceptance_criteria: str = None,
        applied_status_version: int = None,
        attachments: List[main_models.QueryWorkItemFeedResponseBodyEntriesItemsAttachments] = None,
        business_status: str = None,
        can_delete: bool = None,
        can_manage: bool = None,
        can_manage_visibility: bool = None,
        can_rename: bool = None,
        collaboration_group_id: str = None,
        collaborator_user_ids: List[int] = None,
        conversation_id: str = None,
        created_at: str = None,
        created_by_user_id: int = None,
        creation_type: str = None,
        current_plan_id: str = None,
        current_revision: int = None,
        current_run_id: str = None,
        current_run_seq: int = None,
        current_step_name: str = None,
        description: str = None,
        input_version: int = None,
        item_type: str = None,
        last_processing_at: str = None,
        legacy_topic: bool = None,
        member_user_ids: List[int] = None,
        modified_at: str = None,
        owner_user_id: int = None,
        pinned: bool = None,
        priority: str = None,
        progress_completed: int = None,
        progress_total: int = None,
        source_execution_id: str = None,
        source_task_id: str = None,
        source_task_name: str = None,
        source_trigger_key: str = None,
        source_type: str = None,
        title: str = None,
        trigger_timezone: str = None,
        triggered_at: str = None,
        version: int = None,
        visibility: str = None,
        visibility_source: str = None,
        work_item_id: str = None,
        workflow_status: str = None,
        workflow_template_ids: List[str] = None,
    ):
        # The acceptance criteria.
        self.acceptance_criteria = acceptance_criteria
        # The applied status version.
        self.applied_status_version = applied_status_version
        # The list of input attachments.
        self.attachments = attachments
        # The business status, which includes seven states.
        self.business_status = business_status
        # Indicates whether the caller can delete the item.
        self.can_delete = can_delete
        # Indicates whether the caller can manage the item.
        self.can_manage = can_manage
        # Indicates whether the visibility scope can be adjusted independently.
        self.can_manage_visibility = can_manage_visibility
        # Indicates whether the caller can rename the item.
        self.can_rename = can_rename
        # The collaboration workspace ID.
        self.collaboration_group_id = collaboration_group_id
        # The list of user IDs of the collaborators.
        self.collaborator_user_ids = collaborator_user_ids
        # The ID of the associated conversation.
        self.conversation_id = conversation_id
        # The creation time, in ISO 8601 format.
        self.created_at = created_at
        # The user ID of the creator.
        self.created_by_user_id = created_by_user_id
        # The creation source. Valid values: DEFAULT and TASK.
        self.creation_type = creation_type
        # The current physical plan ID.
        self.current_plan_id = current_plan_id
        # The current revision number.
        self.current_revision = current_revision
        # The current run ID.
        self.current_run_id = current_run_id
        # The current run sequence number.
        self.current_run_seq = current_run_seq
        # The current step name.
        self.current_step_name = current_step_name
        # The description.
        self.description = description
        # The input snapshot version.
        self.input_version = input_version
        # The work item type.
        self.item_type = item_type
        # The time when the item last entered the processing state, in ISO 8601 format.
        self.last_processing_at = last_processing_at
        # Indicates whether the topic is a free exploration topic during the compatibility period.
        self.legacy_topic = legacy_topic
        # The list of user IDs of the visible members.
        self.member_user_ids = member_user_ids
        # The modification time, in ISO 8601 format.
        self.modified_at = modified_at
        # The user ID of the owner.
        self.owner_user_id = owner_user_id
        # The personal pinning status for the caller.
        self.pinned = pinned
        # The priority.
        self.priority = priority
        # The completed progress.
        self.progress_completed = progress_completed
        # The total progress.
        self.progress_total = progress_total
        # The execution ID of the task.
        self.source_execution_id = source_execution_id
        # The source ID of the task.
        self.source_task_id = source_task_id
        # The source name of the task.
        self.source_task_name = source_task_name
        # The trigger key of the task.
        self.source_trigger_key = source_trigger_key
        # The source type of the task.
        self.source_type = source_type
        # The title.
        self.title = title
        # The time zone when the task is triggered.
        self.trigger_timezone = trigger_timezone
        # The trigger time of the task, in ISO 8601 format.
        self.triggered_at = triggered_at
        # The optimistic version number.
        self.version = version
        # The visibility scope.
        self.visibility = visibility
        # The source of the visibility scope. Valid values: SELF, TASK, and TEMPLATE.
        self.visibility_source = visibility_source
        # The work item ID.
        self.work_item_id = work_item_id
        # The four-state projection of the workflow status.
        self.workflow_status = workflow_status
        # The list of IDs of the bound workflow templates.
        self.workflow_template_ids = workflow_template_ids

    def validate(self):
        if self.attachments:
            for v1 in self.attachments:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.acceptance_criteria is not None:
            result['acceptanceCriteria'] = self.acceptance_criteria

        if self.applied_status_version is not None:
            result['appliedStatusVersion'] = self.applied_status_version

        result['attachments'] = []
        if self.attachments is not None:
            for k1 in self.attachments:
                result['attachments'].append(k1.to_map() if k1 else None)

        if self.business_status is not None:
            result['businessStatus'] = self.business_status

        if self.can_delete is not None:
            result['canDelete'] = self.can_delete

        if self.can_manage is not None:
            result['canManage'] = self.can_manage

        if self.can_manage_visibility is not None:
            result['canManageVisibility'] = self.can_manage_visibility

        if self.can_rename is not None:
            result['canRename'] = self.can_rename

        if self.collaboration_group_id is not None:
            result['collaborationGroupId'] = self.collaboration_group_id

        if self.collaborator_user_ids is not None:
            result['collaboratorUserIds'] = self.collaborator_user_ids

        if self.conversation_id is not None:
            result['conversationId'] = self.conversation_id

        if self.created_at is not None:
            result['createdAt'] = self.created_at

        if self.created_by_user_id is not None:
            result['createdByUserId'] = self.created_by_user_id

        if self.creation_type is not None:
            result['creationType'] = self.creation_type

        if self.current_plan_id is not None:
            result['currentPlanId'] = self.current_plan_id

        if self.current_revision is not None:
            result['currentRevision'] = self.current_revision

        if self.current_run_id is not None:
            result['currentRunId'] = self.current_run_id

        if self.current_run_seq is not None:
            result['currentRunSeq'] = self.current_run_seq

        if self.current_step_name is not None:
            result['currentStepName'] = self.current_step_name

        if self.description is not None:
            result['description'] = self.description

        if self.input_version is not None:
            result['inputVersion'] = self.input_version

        if self.item_type is not None:
            result['itemType'] = self.item_type

        if self.last_processing_at is not None:
            result['lastProcessingAt'] = self.last_processing_at

        if self.legacy_topic is not None:
            result['legacyTopic'] = self.legacy_topic

        if self.member_user_ids is not None:
            result['memberUserIds'] = self.member_user_ids

        if self.modified_at is not None:
            result['modifiedAt'] = self.modified_at

        if self.owner_user_id is not None:
            result['ownerUserId'] = self.owner_user_id

        if self.pinned is not None:
            result['pinned'] = self.pinned

        if self.priority is not None:
            result['priority'] = self.priority

        if self.progress_completed is not None:
            result['progressCompleted'] = self.progress_completed

        if self.progress_total is not None:
            result['progressTotal'] = self.progress_total

        if self.source_execution_id is not None:
            result['sourceExecutionId'] = self.source_execution_id

        if self.source_task_id is not None:
            result['sourceTaskId'] = self.source_task_id

        if self.source_task_name is not None:
            result['sourceTaskName'] = self.source_task_name

        if self.source_trigger_key is not None:
            result['sourceTriggerKey'] = self.source_trigger_key

        if self.source_type is not None:
            result['sourceType'] = self.source_type

        if self.title is not None:
            result['title'] = self.title

        if self.trigger_timezone is not None:
            result['triggerTimezone'] = self.trigger_timezone

        if self.triggered_at is not None:
            result['triggeredAt'] = self.triggered_at

        if self.version is not None:
            result['version'] = self.version

        if self.visibility is not None:
            result['visibility'] = self.visibility

        if self.visibility_source is not None:
            result['visibilitySource'] = self.visibility_source

        if self.work_item_id is not None:
            result['workItemId'] = self.work_item_id

        if self.workflow_status is not None:
            result['workflowStatus'] = self.workflow_status

        if self.workflow_template_ids is not None:
            result['workflowTemplateIds'] = self.workflow_template_ids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('acceptanceCriteria') is not None:
            self.acceptance_criteria = m.get('acceptanceCriteria')

        if m.get('appliedStatusVersion') is not None:
            self.applied_status_version = m.get('appliedStatusVersion')

        self.attachments = []
        if m.get('attachments') is not None:
            for k1 in m.get('attachments'):
                temp_model = main_models.QueryWorkItemFeedResponseBodyEntriesItemsAttachments()
                self.attachments.append(temp_model.from_map(k1))

        if m.get('businessStatus') is not None:
            self.business_status = m.get('businessStatus')

        if m.get('canDelete') is not None:
            self.can_delete = m.get('canDelete')

        if m.get('canManage') is not None:
            self.can_manage = m.get('canManage')

        if m.get('canManageVisibility') is not None:
            self.can_manage_visibility = m.get('canManageVisibility')

        if m.get('canRename') is not None:
            self.can_rename = m.get('canRename')

        if m.get('collaborationGroupId') is not None:
            self.collaboration_group_id = m.get('collaborationGroupId')

        if m.get('collaboratorUserIds') is not None:
            self.collaborator_user_ids = m.get('collaboratorUserIds')

        if m.get('conversationId') is not None:
            self.conversation_id = m.get('conversationId')

        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')

        if m.get('createdByUserId') is not None:
            self.created_by_user_id = m.get('createdByUserId')

        if m.get('creationType') is not None:
            self.creation_type = m.get('creationType')

        if m.get('currentPlanId') is not None:
            self.current_plan_id = m.get('currentPlanId')

        if m.get('currentRevision') is not None:
            self.current_revision = m.get('currentRevision')

        if m.get('currentRunId') is not None:
            self.current_run_id = m.get('currentRunId')

        if m.get('currentRunSeq') is not None:
            self.current_run_seq = m.get('currentRunSeq')

        if m.get('currentStepName') is not None:
            self.current_step_name = m.get('currentStepName')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('inputVersion') is not None:
            self.input_version = m.get('inputVersion')

        if m.get('itemType') is not None:
            self.item_type = m.get('itemType')

        if m.get('lastProcessingAt') is not None:
            self.last_processing_at = m.get('lastProcessingAt')

        if m.get('legacyTopic') is not None:
            self.legacy_topic = m.get('legacyTopic')

        if m.get('memberUserIds') is not None:
            self.member_user_ids = m.get('memberUserIds')

        if m.get('modifiedAt') is not None:
            self.modified_at = m.get('modifiedAt')

        if m.get('ownerUserId') is not None:
            self.owner_user_id = m.get('ownerUserId')

        if m.get('pinned') is not None:
            self.pinned = m.get('pinned')

        if m.get('priority') is not None:
            self.priority = m.get('priority')

        if m.get('progressCompleted') is not None:
            self.progress_completed = m.get('progressCompleted')

        if m.get('progressTotal') is not None:
            self.progress_total = m.get('progressTotal')

        if m.get('sourceExecutionId') is not None:
            self.source_execution_id = m.get('sourceExecutionId')

        if m.get('sourceTaskId') is not None:
            self.source_task_id = m.get('sourceTaskId')

        if m.get('sourceTaskName') is not None:
            self.source_task_name = m.get('sourceTaskName')

        if m.get('sourceTriggerKey') is not None:
            self.source_trigger_key = m.get('sourceTriggerKey')

        if m.get('sourceType') is not None:
            self.source_type = m.get('sourceType')

        if m.get('title') is not None:
            self.title = m.get('title')

        if m.get('triggerTimezone') is not None:
            self.trigger_timezone = m.get('triggerTimezone')

        if m.get('triggeredAt') is not None:
            self.triggered_at = m.get('triggeredAt')

        if m.get('version') is not None:
            self.version = m.get('version')

        if m.get('visibility') is not None:
            self.visibility = m.get('visibility')

        if m.get('visibilitySource') is not None:
            self.visibility_source = m.get('visibilitySource')

        if m.get('workItemId') is not None:
            self.work_item_id = m.get('workItemId')

        if m.get('workflowStatus') is not None:
            self.workflow_status = m.get('workflowStatus')

        if m.get('workflowTemplateIds') is not None:
            self.workflow_template_ids = m.get('workflowTemplateIds')

        return self

class QueryWorkItemFeedResponseBodyEntriesItemsAttachments(DaraModel):
    def __init__(
        self,
        attachment_id: str = None,
        content_type: str = None,
        ref_url: str = None,
        resource_id: str = None,
        resource_kind: str = None,
        size_bytes: int = None,
        title: str = None,
    ):
        # The attachment ID.
        self.attachment_id = attachment_id
        # The content type.
        self.content_type = content_type
        # The access URL of the attachment, which is prefixed with an OpenAPI 302 redirect.
        self.ref_url = ref_url
        # The resource ID of the attachment.
        self.resource_id = resource_id
        # The resource type of the attachment.
        self.resource_kind = resource_kind
        # The size of the attachment in bytes.
        self.size_bytes = size_bytes
        # The title of the attachment.
        self.title = title

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.attachment_id is not None:
            result['attachmentId'] = self.attachment_id

        if self.content_type is not None:
            result['contentType'] = self.content_type

        if self.ref_url is not None:
            result['refUrl'] = self.ref_url

        if self.resource_id is not None:
            result['resourceId'] = self.resource_id

        if self.resource_kind is not None:
            result['resourceKind'] = self.resource_kind

        if self.size_bytes is not None:
            result['sizeBytes'] = self.size_bytes

        if self.title is not None:
            result['title'] = self.title

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('attachmentId') is not None:
            self.attachment_id = m.get('attachmentId')

        if m.get('contentType') is not None:
            self.content_type = m.get('contentType')

        if m.get('refUrl') is not None:
            self.ref_url = m.get('refUrl')

        if m.get('resourceId') is not None:
            self.resource_id = m.get('resourceId')

        if m.get('resourceKind') is not None:
            self.resource_kind = m.get('resourceKind')

        if m.get('sizeBytes') is not None:
            self.size_bytes = m.get('sizeBytes')

        if m.get('title') is not None:
            self.title = m.get('title')

        return self

class QueryWorkItemFeedResponseBodyEntriesItem(DaraModel):
    def __init__(
        self,
        acceptance_criteria: str = None,
        applied_status_version: int = None,
        attachments: List[main_models.QueryWorkItemFeedResponseBodyEntriesItemAttachments] = None,
        business_status: str = None,
        can_delete: bool = None,
        can_manage: bool = None,
        can_manage_visibility: bool = None,
        can_rename: bool = None,
        collaboration_group_id: str = None,
        collaborator_user_ids: List[int] = None,
        conversation_id: str = None,
        created_at: str = None,
        created_by_user_id: int = None,
        creation_type: str = None,
        current_plan_id: str = None,
        current_revision: int = None,
        current_run_id: str = None,
        current_run_seq: int = None,
        current_step_name: str = None,
        description: str = None,
        input_version: int = None,
        item_type: str = None,
        last_processing_at: str = None,
        legacy_topic: bool = None,
        member_user_ids: List[int] = None,
        modified_at: str = None,
        owner_user_id: int = None,
        pinned: bool = None,
        priority: str = None,
        progress_completed: int = None,
        progress_total: int = None,
        source_execution_id: str = None,
        source_task_id: str = None,
        source_task_name: str = None,
        source_trigger_key: str = None,
        source_type: str = None,
        title: str = None,
        trigger_timezone: str = None,
        triggered_at: str = None,
        version: int = None,
        visibility: str = None,
        visibility_source: str = None,
        work_item_id: str = None,
        workflow_status: str = None,
        workflow_template_ids: List[str] = None,
    ):
        # The acceptance criteria.
        self.acceptance_criteria = acceptance_criteria
        # The applied status version.
        self.applied_status_version = applied_status_version
        # The list of input attachments.
        self.attachments = attachments
        # The business status, which includes seven states.
        self.business_status = business_status
        # Indicates whether the caller can delete the item.
        self.can_delete = can_delete
        # Indicates whether the caller can manage the item.
        self.can_manage = can_manage
        # Indicates whether the visibility scope can be adjusted independently.
        self.can_manage_visibility = can_manage_visibility
        # Indicates whether the caller can rename the item.
        self.can_rename = can_rename
        # The collaboration workspace ID.
        self.collaboration_group_id = collaboration_group_id
        # The list of user IDs of the collaborators.
        self.collaborator_user_ids = collaborator_user_ids
        # The ID of the associated conversation.
        self.conversation_id = conversation_id
        # The creation time, in ISO 8601 format.
        self.created_at = created_at
        # The user ID of the creator.
        self.created_by_user_id = created_by_user_id
        # The creation source. Valid values: DEFAULT and TASK.
        self.creation_type = creation_type
        # The current physical plan ID.
        self.current_plan_id = current_plan_id
        # The current revision number.
        self.current_revision = current_revision
        # The current run ID.
        self.current_run_id = current_run_id
        # The current run sequence number.
        self.current_run_seq = current_run_seq
        # The current step name.
        self.current_step_name = current_step_name
        # The description.
        self.description = description
        # The input snapshot version.
        self.input_version = input_version
        # The work item type.
        self.item_type = item_type
        # The time when the item last entered the processing state, in ISO 8601 format.
        self.last_processing_at = last_processing_at
        # Indicates whether the topic is a free exploration topic during the compatibility period.
        self.legacy_topic = legacy_topic
        # The list of user IDs of the visible members.
        self.member_user_ids = member_user_ids
        # The modification time, in ISO 8601 format.
        self.modified_at = modified_at
        # The user ID of the owner.
        self.owner_user_id = owner_user_id
        # The personal pinning status for the caller.
        self.pinned = pinned
        # The priority.
        self.priority = priority
        # The completed progress.
        self.progress_completed = progress_completed
        # The total progress.
        self.progress_total = progress_total
        # The execution ID of the task.
        self.source_execution_id = source_execution_id
        # The source ID of the task.
        self.source_task_id = source_task_id
        # The source name of the task.
        self.source_task_name = source_task_name
        # The trigger key of the task.
        self.source_trigger_key = source_trigger_key
        # The source type of the task.
        self.source_type = source_type
        # The title.
        self.title = title
        # The time zone when the task is triggered.
        self.trigger_timezone = trigger_timezone
        # The trigger time of the task, in ISO 8601 format.
        self.triggered_at = triggered_at
        # The optimistic version number.
        self.version = version
        # The visibility scope.
        self.visibility = visibility
        # The source of the visibility scope. Valid values: SELF, TASK, and TEMPLATE.
        self.visibility_source = visibility_source
        # The work item ID.
        self.work_item_id = work_item_id
        # The four-state projection of the workflow status.
        self.workflow_status = workflow_status
        # The list of IDs of the bound workflow templates.
        self.workflow_template_ids = workflow_template_ids

    def validate(self):
        if self.attachments:
            for v1 in self.attachments:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.acceptance_criteria is not None:
            result['acceptanceCriteria'] = self.acceptance_criteria

        if self.applied_status_version is not None:
            result['appliedStatusVersion'] = self.applied_status_version

        result['attachments'] = []
        if self.attachments is not None:
            for k1 in self.attachments:
                result['attachments'].append(k1.to_map() if k1 else None)

        if self.business_status is not None:
            result['businessStatus'] = self.business_status

        if self.can_delete is not None:
            result['canDelete'] = self.can_delete

        if self.can_manage is not None:
            result['canManage'] = self.can_manage

        if self.can_manage_visibility is not None:
            result['canManageVisibility'] = self.can_manage_visibility

        if self.can_rename is not None:
            result['canRename'] = self.can_rename

        if self.collaboration_group_id is not None:
            result['collaborationGroupId'] = self.collaboration_group_id

        if self.collaborator_user_ids is not None:
            result['collaboratorUserIds'] = self.collaborator_user_ids

        if self.conversation_id is not None:
            result['conversationId'] = self.conversation_id

        if self.created_at is not None:
            result['createdAt'] = self.created_at

        if self.created_by_user_id is not None:
            result['createdByUserId'] = self.created_by_user_id

        if self.creation_type is not None:
            result['creationType'] = self.creation_type

        if self.current_plan_id is not None:
            result['currentPlanId'] = self.current_plan_id

        if self.current_revision is not None:
            result['currentRevision'] = self.current_revision

        if self.current_run_id is not None:
            result['currentRunId'] = self.current_run_id

        if self.current_run_seq is not None:
            result['currentRunSeq'] = self.current_run_seq

        if self.current_step_name is not None:
            result['currentStepName'] = self.current_step_name

        if self.description is not None:
            result['description'] = self.description

        if self.input_version is not None:
            result['inputVersion'] = self.input_version

        if self.item_type is not None:
            result['itemType'] = self.item_type

        if self.last_processing_at is not None:
            result['lastProcessingAt'] = self.last_processing_at

        if self.legacy_topic is not None:
            result['legacyTopic'] = self.legacy_topic

        if self.member_user_ids is not None:
            result['memberUserIds'] = self.member_user_ids

        if self.modified_at is not None:
            result['modifiedAt'] = self.modified_at

        if self.owner_user_id is not None:
            result['ownerUserId'] = self.owner_user_id

        if self.pinned is not None:
            result['pinned'] = self.pinned

        if self.priority is not None:
            result['priority'] = self.priority

        if self.progress_completed is not None:
            result['progressCompleted'] = self.progress_completed

        if self.progress_total is not None:
            result['progressTotal'] = self.progress_total

        if self.source_execution_id is not None:
            result['sourceExecutionId'] = self.source_execution_id

        if self.source_task_id is not None:
            result['sourceTaskId'] = self.source_task_id

        if self.source_task_name is not None:
            result['sourceTaskName'] = self.source_task_name

        if self.source_trigger_key is not None:
            result['sourceTriggerKey'] = self.source_trigger_key

        if self.source_type is not None:
            result['sourceType'] = self.source_type

        if self.title is not None:
            result['title'] = self.title

        if self.trigger_timezone is not None:
            result['triggerTimezone'] = self.trigger_timezone

        if self.triggered_at is not None:
            result['triggeredAt'] = self.triggered_at

        if self.version is not None:
            result['version'] = self.version

        if self.visibility is not None:
            result['visibility'] = self.visibility

        if self.visibility_source is not None:
            result['visibilitySource'] = self.visibility_source

        if self.work_item_id is not None:
            result['workItemId'] = self.work_item_id

        if self.workflow_status is not None:
            result['workflowStatus'] = self.workflow_status

        if self.workflow_template_ids is not None:
            result['workflowTemplateIds'] = self.workflow_template_ids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('acceptanceCriteria') is not None:
            self.acceptance_criteria = m.get('acceptanceCriteria')

        if m.get('appliedStatusVersion') is not None:
            self.applied_status_version = m.get('appliedStatusVersion')

        self.attachments = []
        if m.get('attachments') is not None:
            for k1 in m.get('attachments'):
                temp_model = main_models.QueryWorkItemFeedResponseBodyEntriesItemAttachments()
                self.attachments.append(temp_model.from_map(k1))

        if m.get('businessStatus') is not None:
            self.business_status = m.get('businessStatus')

        if m.get('canDelete') is not None:
            self.can_delete = m.get('canDelete')

        if m.get('canManage') is not None:
            self.can_manage = m.get('canManage')

        if m.get('canManageVisibility') is not None:
            self.can_manage_visibility = m.get('canManageVisibility')

        if m.get('canRename') is not None:
            self.can_rename = m.get('canRename')

        if m.get('collaborationGroupId') is not None:
            self.collaboration_group_id = m.get('collaborationGroupId')

        if m.get('collaboratorUserIds') is not None:
            self.collaborator_user_ids = m.get('collaboratorUserIds')

        if m.get('conversationId') is not None:
            self.conversation_id = m.get('conversationId')

        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')

        if m.get('createdByUserId') is not None:
            self.created_by_user_id = m.get('createdByUserId')

        if m.get('creationType') is not None:
            self.creation_type = m.get('creationType')

        if m.get('currentPlanId') is not None:
            self.current_plan_id = m.get('currentPlanId')

        if m.get('currentRevision') is not None:
            self.current_revision = m.get('currentRevision')

        if m.get('currentRunId') is not None:
            self.current_run_id = m.get('currentRunId')

        if m.get('currentRunSeq') is not None:
            self.current_run_seq = m.get('currentRunSeq')

        if m.get('currentStepName') is not None:
            self.current_step_name = m.get('currentStepName')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('inputVersion') is not None:
            self.input_version = m.get('inputVersion')

        if m.get('itemType') is not None:
            self.item_type = m.get('itemType')

        if m.get('lastProcessingAt') is not None:
            self.last_processing_at = m.get('lastProcessingAt')

        if m.get('legacyTopic') is not None:
            self.legacy_topic = m.get('legacyTopic')

        if m.get('memberUserIds') is not None:
            self.member_user_ids = m.get('memberUserIds')

        if m.get('modifiedAt') is not None:
            self.modified_at = m.get('modifiedAt')

        if m.get('ownerUserId') is not None:
            self.owner_user_id = m.get('ownerUserId')

        if m.get('pinned') is not None:
            self.pinned = m.get('pinned')

        if m.get('priority') is not None:
            self.priority = m.get('priority')

        if m.get('progressCompleted') is not None:
            self.progress_completed = m.get('progressCompleted')

        if m.get('progressTotal') is not None:
            self.progress_total = m.get('progressTotal')

        if m.get('sourceExecutionId') is not None:
            self.source_execution_id = m.get('sourceExecutionId')

        if m.get('sourceTaskId') is not None:
            self.source_task_id = m.get('sourceTaskId')

        if m.get('sourceTaskName') is not None:
            self.source_task_name = m.get('sourceTaskName')

        if m.get('sourceTriggerKey') is not None:
            self.source_trigger_key = m.get('sourceTriggerKey')

        if m.get('sourceType') is not None:
            self.source_type = m.get('sourceType')

        if m.get('title') is not None:
            self.title = m.get('title')

        if m.get('triggerTimezone') is not None:
            self.trigger_timezone = m.get('triggerTimezone')

        if m.get('triggeredAt') is not None:
            self.triggered_at = m.get('triggeredAt')

        if m.get('version') is not None:
            self.version = m.get('version')

        if m.get('visibility') is not None:
            self.visibility = m.get('visibility')

        if m.get('visibilitySource') is not None:
            self.visibility_source = m.get('visibilitySource')

        if m.get('workItemId') is not None:
            self.work_item_id = m.get('workItemId')

        if m.get('workflowStatus') is not None:
            self.workflow_status = m.get('workflowStatus')

        if m.get('workflowTemplateIds') is not None:
            self.workflow_template_ids = m.get('workflowTemplateIds')

        return self

class QueryWorkItemFeedResponseBodyEntriesItemAttachments(DaraModel):
    def __init__(
        self,
        attachment_id: str = None,
        content_type: str = None,
        ref_url: str = None,
        resource_id: str = None,
        resource_kind: str = None,
        size_bytes: int = None,
        title: str = None,
    ):
        # The attachment ID.
        self.attachment_id = attachment_id
        # The content type.
        self.content_type = content_type
        # The access URL of the attachment, which is prefixed with an OpenAPI 302 redirect.
        self.ref_url = ref_url
        # The resource ID of the attachment.
        self.resource_id = resource_id
        # The resource type of the attachment.
        self.resource_kind = resource_kind
        # The size of the attachment in bytes.
        self.size_bytes = size_bytes
        # The title of the attachment.
        self.title = title

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.attachment_id is not None:
            result['attachmentId'] = self.attachment_id

        if self.content_type is not None:
            result['contentType'] = self.content_type

        if self.ref_url is not None:
            result['refUrl'] = self.ref_url

        if self.resource_id is not None:
            result['resourceId'] = self.resource_id

        if self.resource_kind is not None:
            result['resourceKind'] = self.resource_kind

        if self.size_bytes is not None:
            result['sizeBytes'] = self.size_bytes

        if self.title is not None:
            result['title'] = self.title

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('attachmentId') is not None:
            self.attachment_id = m.get('attachmentId')

        if m.get('contentType') is not None:
            self.content_type = m.get('contentType')

        if m.get('refUrl') is not None:
            self.ref_url = m.get('refUrl')

        if m.get('resourceId') is not None:
            self.resource_id = m.get('resourceId')

        if m.get('resourceKind') is not None:
            self.resource_kind = m.get('resourceKind')

        if m.get('sizeBytes') is not None:
            self.size_bytes = m.get('sizeBytes')

        if m.get('title') is not None:
            self.title = m.get('title')

        return self

