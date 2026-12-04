# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_winnexo20260512 import models as main_models
from darabonba.model import DaraModel

class ListWorkflowInstancesResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        items: List[main_models.ListWorkflowInstancesResponseBodyItems] = None,
        message: str = None,
        page: int = None,
        page_size: int = None,
        request_id: str = None,
        total: int = None,
    ):
        # The business status code from the unified POP response wrapper.
        self.code = code
        # The list of instances on the current page.
        self.items = items
        # The user-visible error description from the unified POP response wrapper.
        self.message = message
        # The current page number.
        self.page = page
        # The number of entries per page.
        self.page_size = page_size
        # The request tracking ID.
        self.request_id = request_id
        # The total number of visible instances after filtering.
        self.total = total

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
        if self.code is not None:
            result['code'] = self.code

        result['items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['items'].append(k1.to_map() if k1 else None)

        if self.message is not None:
            result['message'] = self.message

        if self.page is not None:
            result['page'] = self.page

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.total is not None:
            result['total'] = self.total

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        self.items = []
        if m.get('items') is not None:
            for k1 in m.get('items'):
                temp_model = main_models.ListWorkflowInstancesResponseBodyItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('page') is not None:
            self.page = m.get('page')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('total') is not None:
            self.total = m.get('total')

        return self

class ListWorkflowInstancesResponseBodyItems(DaraModel):
    def __init__(
        self,
        business_id: str = None,
        collaboration_group_id: str = None,
        created_at: str = None,
        current_node: main_models.ListWorkflowInstancesResponseBodyItemsCurrentNode = None,
        current_nodes: List[main_models.ListWorkflowInstancesResponseBodyItemsCurrentNodes] = None,
        ended_at: str = None,
        initiator: str = None,
        instance_id: str = None,
        pause_scope: str = None,
        plan_id: str = None,
        progress: main_models.ListWorkflowInstancesResponseBodyItemsProgress = None,
        review_status: str = None,
        revision: int = None,
        run_id: str = None,
        runtime_status: str = None,
        started_at: str = None,
        state_version: int = None,
        status: str = None,
        template_id: str = None,
        title: str = None,
        work_item_id: str = None,
    ):
        # The unique external requirement ID within the space.
        self.business_id = business_id
        # The ID of the collaboration space.
        self.collaboration_group_id = collaboration_group_id
        # The time when the logical instance was created. The time follows the ISO 8601 standard.
        self.created_at = created_at
        # The first active node. The value is null if the instance is in a terminal state.
        self.current_node = current_node
        # All active nodes. Parallel DAGs are supported.
        self.current_nodes = current_nodes
        # The time when the current plan reached a terminal state. The value is null if the plan has not ended.
        self.ended_at = ended_at
        # The external initiator tag. This tag is not used for authentication.
        self.initiator = initiator
        # The stable logical instance ID. This ID does not change when the work item is restarted.
        self.instance_id = instance_id
        # The original plan pause scope.
        self.pause_scope = pause_scope
        # The revision ID of the current physical plan.
        self.plan_id = plan_id
        # The progress of the visible graph.
        self.progress = progress
        # The original plan review status.
        self.review_status = review_status
        # The revision number of the current physical plan.
        self.revision = revision
        # The current run ID. This ID changes after a restart.
        self.run_id = run_id
        # The original runtime status. Valid values: BUILDING, RUNNING, SUCCEEDED, FAILED, and CANCELLED.
        self.runtime_status = runtime_status
        # The time when the current plan node started for the first time. The value is null if the node has not been executed.
        self.started_at = started_at
        # The runtime status version.
        self.state_version = state_version
        # Running/Completed/Failed/Terminated
        self.status = status
        # The ID of the workflow template bound during creation.
        self.template_id = template_id
        # The current requirement title.
        self.title = title
        # The ID of the associated work item.
        self.work_item_id = work_item_id

    def validate(self):
        if self.current_node:
            self.current_node.validate()
        if self.current_nodes:
            for v1 in self.current_nodes:
                 if v1:
                    v1.validate()
        if self.progress:
            self.progress.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.business_id is not None:
            result['businessId'] = self.business_id

        if self.collaboration_group_id is not None:
            result['collaborationGroupId'] = self.collaboration_group_id

        if self.created_at is not None:
            result['createdAt'] = self.created_at

        if self.current_node is not None:
            result['currentNode'] = self.current_node.to_map()

        result['currentNodes'] = []
        if self.current_nodes is not None:
            for k1 in self.current_nodes:
                result['currentNodes'].append(k1.to_map() if k1 else None)

        if self.ended_at is not None:
            result['endedAt'] = self.ended_at

        if self.initiator is not None:
            result['initiator'] = self.initiator

        if self.instance_id is not None:
            result['instanceId'] = self.instance_id

        if self.pause_scope is not None:
            result['pauseScope'] = self.pause_scope

        if self.plan_id is not None:
            result['planId'] = self.plan_id

        if self.progress is not None:
            result['progress'] = self.progress.to_map()

        if self.review_status is not None:
            result['reviewStatus'] = self.review_status

        if self.revision is not None:
            result['revision'] = self.revision

        if self.run_id is not None:
            result['runId'] = self.run_id

        if self.runtime_status is not None:
            result['runtimeStatus'] = self.runtime_status

        if self.started_at is not None:
            result['startedAt'] = self.started_at

        if self.state_version is not None:
            result['stateVersion'] = self.state_version

        if self.status is not None:
            result['status'] = self.status

        if self.template_id is not None:
            result['templateId'] = self.template_id

        if self.title is not None:
            result['title'] = self.title

        if self.work_item_id is not None:
            result['workItemId'] = self.work_item_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('businessId') is not None:
            self.business_id = m.get('businessId')

        if m.get('collaborationGroupId') is not None:
            self.collaboration_group_id = m.get('collaborationGroupId')

        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')

        if m.get('currentNode') is not None:
            temp_model = main_models.ListWorkflowInstancesResponseBodyItemsCurrentNode()
            self.current_node = temp_model.from_map(m.get('currentNode'))

        self.current_nodes = []
        if m.get('currentNodes') is not None:
            for k1 in m.get('currentNodes'):
                temp_model = main_models.ListWorkflowInstancesResponseBodyItemsCurrentNodes()
                self.current_nodes.append(temp_model.from_map(k1))

        if m.get('endedAt') is not None:
            self.ended_at = m.get('endedAt')

        if m.get('initiator') is not None:
            self.initiator = m.get('initiator')

        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')

        if m.get('pauseScope') is not None:
            self.pause_scope = m.get('pauseScope')

        if m.get('planId') is not None:
            self.plan_id = m.get('planId')

        if m.get('progress') is not None:
            temp_model = main_models.ListWorkflowInstancesResponseBodyItemsProgress()
            self.progress = temp_model.from_map(m.get('progress'))

        if m.get('reviewStatus') is not None:
            self.review_status = m.get('reviewStatus')

        if m.get('revision') is not None:
            self.revision = m.get('revision')

        if m.get('runId') is not None:
            self.run_id = m.get('runId')

        if m.get('runtimeStatus') is not None:
            self.runtime_status = m.get('runtimeStatus')

        if m.get('startedAt') is not None:
            self.started_at = m.get('startedAt')

        if m.get('stateVersion') is not None:
            self.state_version = m.get('stateVersion')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('templateId') is not None:
            self.template_id = m.get('templateId')

        if m.get('title') is not None:
            self.title = m.get('title')

        if m.get('workItemId') is not None:
            self.work_item_id = m.get('workItemId')

        return self

class ListWorkflowInstancesResponseBodyItemsProgress(DaraModel):
    def __init__(
        self,
        completed_count: int = None,
        total_count: int = None,
    ):
        # The number of visible nodes that have succeeded or been skipped.
        self.completed_count = completed_count
        # The total number of visible nodes in the current graph. This number is not fixed at six.
        self.total_count = total_count

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.completed_count is not None:
            result['completedCount'] = self.completed_count

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('completedCount') is not None:
            self.completed_count = m.get('completedCount')

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        return self

class ListWorkflowInstancesResponseBodyItemsCurrentNodes(DaraModel):
    def __init__(
        self,
        handler: str = None,
        handler_id: str = None,
        node_id: str = None,
        node_name: str = None,
        node_type: str = None,
        status: str = None,
    ):
        # The display name of the current handler.
        self.handler = handler
        # The identifier of the handler or digital employee.
        self.handler_id = handler_id
        # The nodeKey of the actual running node.
        self.node_id = node_id
        # The display name of the node.
        self.node_name = node_name
        # The actual node type. Valid values: AGENT, HUMAN, and CONDITION.
        self.node_type = node_type
        # The running status of the node.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.handler is not None:
            result['handler'] = self.handler

        if self.handler_id is not None:
            result['handlerId'] = self.handler_id

        if self.node_id is not None:
            result['nodeId'] = self.node_id

        if self.node_name is not None:
            result['nodeName'] = self.node_name

        if self.node_type is not None:
            result['nodeType'] = self.node_type

        if self.status is not None:
            result['status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('handler') is not None:
            self.handler = m.get('handler')

        if m.get('handlerId') is not None:
            self.handler_id = m.get('handlerId')

        if m.get('nodeId') is not None:
            self.node_id = m.get('nodeId')

        if m.get('nodeName') is not None:
            self.node_name = m.get('nodeName')

        if m.get('nodeType') is not None:
            self.node_type = m.get('nodeType')

        if m.get('status') is not None:
            self.status = m.get('status')

        return self

class ListWorkflowInstancesResponseBodyItemsCurrentNode(DaraModel):
    def __init__(
        self,
        handler: str = None,
        handler_id: str = None,
        node_id: str = None,
        node_name: str = None,
        node_type: str = None,
        status: str = None,
    ):
        # The display name of the current handler.
        self.handler = handler
        # The identifier of the handler or digital employee.
        self.handler_id = handler_id
        # The nodeKey of the actual running node.
        self.node_id = node_id
        # The display name of the node.
        self.node_name = node_name
        # The actual node type. Valid values: AGENT, HUMAN, and CONDITION.
        self.node_type = node_type
        # The running status of the node.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.handler is not None:
            result['handler'] = self.handler

        if self.handler_id is not None:
            result['handlerId'] = self.handler_id

        if self.node_id is not None:
            result['nodeId'] = self.node_id

        if self.node_name is not None:
            result['nodeName'] = self.node_name

        if self.node_type is not None:
            result['nodeType'] = self.node_type

        if self.status is not None:
            result['status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('handler') is not None:
            self.handler = m.get('handler')

        if m.get('handlerId') is not None:
            self.handler_id = m.get('handlerId')

        if m.get('nodeId') is not None:
            self.node_id = m.get('nodeId')

        if m.get('nodeName') is not None:
            self.node_name = m.get('nodeName')

        if m.get('nodeType') is not None:
            self.node_type = m.get('nodeType')

        if m.get('status') is not None:
            self.status = m.get('status')

        return self

