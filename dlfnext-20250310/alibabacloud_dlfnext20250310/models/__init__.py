# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from ._ask_dlf_usage_summary import AskDlfUsageSummary
from ._cache_cluster import CacheCluster
from ._cache_load_task_info import CacheLoadTaskInfo
from ._catalog import Catalog
from ._catalog_summary import CatalogSummary
from ._catalog_summary_trend import CatalogSummaryTrend
from ._clean_room import CleanRoom
from ._clean_room_analysis import CleanRoomAnalysis
from ._clean_room_analysis_output import CleanRoomAnalysisOutput
from ._clean_room_analysis_parameter import CleanRoomAnalysisParameter
from ._clean_room_asset import CleanRoomAsset
from ._clean_room_asset_column import CleanRoomAssetColumn
from ._clean_room_asset_spec import CleanRoomAssetSpec
from ._clean_room_collaborator import CleanRoomCollaborator
from ._clean_room_collaborator_spec import CleanRoomCollaboratorSpec
from ._clean_room_output_delivery import CleanRoomOutputDelivery
from ._clean_room_output_destination import CleanRoomOutputDestination
from ._clean_room_output_destination_spec import CleanRoomOutputDestinationSpec
from ._clean_room_permission import CleanRoomPermission
from ._clean_room_review import CleanRoomReview
from ._clean_room_run import CleanRoomRun
from ._clean_room_run_asset import CleanRoomRunAsset
from ._clean_room_run_output import CleanRoomRunOutput
from ._column_mask import ColumnMask
from ._data_field import DataField
from ._database import Database
from ._database_summary import DatabaseSummary
from ._date_summary import DateSummary
from ._error_response import ErrorResponse
from ._failure_permission import FailurePermission
from ._field_ref import FieldRef
from ._full_data_type import FullDataType
from ._full_instant import FullInstant
from ._full_schema_change import FullSchemaChange
from ._function import Function
from ._function_change import FunctionChange
from ._function_definition import FunctionDefinition
from ._function_file_resource import FunctionFileResource
from ._iceberg_nested_field import IcebergNestedField
from ._iceberg_partition_field import IcebergPartitionField
from ._iceberg_snapshot import IcebergSnapshot
from ._iceberg_table import IcebergTable
from ._iceberg_table_metadata import IcebergTableMetadata
from ._identifier import Identifier
from ._juice_meta import JuiceMeta
from ._lance_table_task import LanceTableTask
from ._mo_mvalues import MoMValues
from ._move import Move
from ._namespace import Namespace
from ._partition import Partition
from ._partition_summaries import PartitionSummaries
from ._partition_summary import PartitionSummary
from ._permission import Permission
from ._predicate import Predicate
from ._prepay_resource import PrepayResource
from ._received_share import ReceivedShare
from ._receiver import Receiver
from ._resource_tag import ResourceTag
from ._role import Role
from ._row_filter import RowFilter
from ._saved_query import SavedQuery
from ._saved_query_resource import SavedQueryResource
from ._saved_query_summary import SavedQuerySummary
from ._schema import Schema
from ._share import Share
from ._share_options import ShareOptions
from ._share_resource import ShareResource
from ._snapshot import Snapshot
from ._statement_result import StatementResult
from ._table import Table
from ._table_compaction import TableCompaction
from ._table_compaction_history import TableCompactionHistory
from ._table_consumer import TableConsumer
from ._table_snapshot import TableSnapshot
from ._table_summary import TableSummary
from ._tag_resource import TagResource
from ._transform import Transform
from ._transform_input import TransformInput
from ._user import User
from ._view import View
from ._view_change import ViewChange
from ._view_schema import ViewSchema
from ._view_schema_change import ViewSchemaChange
from ._alter_catalog_request import AlterCatalogRequest
from ._alter_catalog_response_body import AlterCatalogResponseBody
from ._alter_catalog_response import AlterCatalogResponse
from ._alter_database_request import AlterDatabaseRequest
from ._alter_database_response_body import AlterDatabaseResponseBody
from ._alter_database_response import AlterDatabaseResponse
from ._alter_partition_storage_request import AlterPartitionStorageRequest
from ._alter_partition_storage_response import AlterPartitionStorageResponse
from ._alter_receiver_request import AlterReceiverRequest
from ._alter_receiver_response import AlterReceiverResponse
from ._alter_share_request import AlterShareRequest
from ._alter_share_response import AlterShareResponse
from ._alter_share_receivers_request import AlterShareReceiversRequest
from ._alter_share_receivers_response import AlterShareReceiversResponse
from ._alter_share_resources_request import AlterShareResourcesRequest
from ._alter_share_resources_response import AlterShareResourcesResponse
from ._alter_table_request import AlterTableRequest
from ._alter_table_response import AlterTableResponse
from ._alter_table_schema_request import AlterTableSchemaRequest
from ._alter_table_schema_response import AlterTableSchemaResponse
from ._alter_table_storage_request import AlterTableStorageRequest
from ._alter_table_storage_response import AlterTableStorageResponse
from ._batch_grant_permissions_request import BatchGrantPermissionsRequest
from ._batch_grant_permissions_response_body import BatchGrantPermissionsResponseBody
from ._batch_grant_permissions_response import BatchGrantPermissionsResponse
from ._batch_revoke_permissions_request import BatchRevokePermissionsRequest
from ._batch_revoke_permissions_response_body import BatchRevokePermissionsResponseBody
from ._batch_revoke_permissions_response import BatchRevokePermissionsResponse
from ._create_catalog_request import CreateCatalogRequest
from ._create_catalog_response_body import CreateCatalogResponseBody
from ._create_catalog_response import CreateCatalogResponse
from ._create_database_request import CreateDatabaseRequest
from ._create_database_response import CreateDatabaseResponse
from ._create_receiver_request import CreateReceiverRequest
from ._create_receiver_response import CreateReceiverResponse
from ._create_role_request import CreateRoleRequest
from ._create_role_response import CreateRoleResponse
from ._create_share_request import CreateShareRequest
from ._create_share_response import CreateShareResponse
from ._create_table_request import CreateTableRequest
from ._create_table_response import CreateTableResponse
from ._delete_role_request import DeleteRoleRequest
from ._delete_role_response import DeleteRoleResponse
from ._describe_regions_response_body import DescribeRegionsResponseBody
from ._describe_regions_response import DescribeRegionsResponse
from ._drop_catalog_response import DropCatalogResponse
from ._drop_database_response import DropDatabaseResponse
from ._drop_receiver_response import DropReceiverResponse
from ._drop_share_response import DropShareResponse
from ._drop_table_response import DropTableResponse
from ._get_access_control_settings_request import GetAccessControlSettingsRequest
from ._get_access_control_settings_response_body import GetAccessControlSettingsResponseBody
from ._get_access_control_settings_response import GetAccessControlSettingsResponse
from ._get_catalog_response import GetCatalogResponse
from ._get_catalog_by_id_response import GetCatalogByIdResponse
from ._get_catalog_kms_grants_request import GetCatalogKmsGrantsRequest
from ._get_catalog_kms_grants_response_body import GetCatalogKmsGrantsResponseBody
from ._get_catalog_kms_grants_response import GetCatalogKmsGrantsResponse
from ._get_catalog_summary_request import GetCatalogSummaryRequest
from ._get_catalog_summary_response import GetCatalogSummaryResponse
from ._get_catalog_summary_trend_request import GetCatalogSummaryTrendRequest
from ._get_catalog_summary_trend_response import GetCatalogSummaryTrendResponse
from ._get_catalog_token_response_body import GetCatalogTokenResponseBody
from ._get_catalog_token_response import GetCatalogTokenResponse
from ._get_database_response import GetDatabaseResponse
from ._get_database_summary_request import GetDatabaseSummaryRequest
from ._get_database_summary_response import GetDatabaseSummaryResponse
from ._get_iceberg_namespace_response import GetIcebergNamespaceResponse
from ._get_iceberg_table_response import GetIcebergTableResponse
from ._get_query_request import GetQueryRequest
from ._get_query_response_body import GetQueryResponseBody
from ._get_query_response import GetQueryResponse
from ._get_receiver_response import GetReceiverResponse
from ._get_region_status_response_body import GetRegionStatusResponseBody
from ._get_region_status_response import GetRegionStatusResponse
from ._get_role_request import GetRoleRequest
from ._get_role_response import GetRoleResponse
from ._get_share_response import GetShareResponse
from ._get_table_response import GetTableResponse
from ._get_table_compaction_response import GetTableCompactionResponse
from ._get_table_snapshot_response import GetTableSnapshotResponse
from ._get_table_summary_request import GetTableSummaryRequest
from ._get_table_summary_response import GetTableSummaryResponse
from ._get_table_token_request import GetTableTokenRequest
from ._get_table_token_response_body import GetTableTokenResponseBody
from ._get_table_token_response import GetTableTokenResponse
from ._get_user_request import GetUserRequest
from ._get_user_response import GetUserResponse
from ._get_vpc_config_response_body import GetVpcConfigResponseBody
from ._get_vpc_config_response import GetVpcConfigResponse
from ._grant_role_to_users_request import GrantRoleToUsersRequest
from ._grant_role_to_users_response import GrantRoleToUsersResponse
from ._list_catalogs_request import ListCatalogsRequest
from ._list_catalogs_response_body import ListCatalogsResponseBody
from ._list_catalogs_response import ListCatalogsResponse
from ._list_database_details_request import ListDatabaseDetailsRequest
from ._list_database_details_response_body import ListDatabaseDetailsResponseBody
from ._list_database_details_response import ListDatabaseDetailsResponse
from ._list_databases_request import ListDatabasesRequest
from ._list_databases_response_body import ListDatabasesResponseBody
from ._list_databases_response import ListDatabasesResponse
from ._list_functions_request import ListFunctionsRequest
from ._list_functions_response_body import ListFunctionsResponseBody
from ._list_functions_response import ListFunctionsResponse
from ._list_iceberg_namespace_details_request import ListIcebergNamespaceDetailsRequest
from ._list_iceberg_namespace_details_response_body import ListIcebergNamespaceDetailsResponseBody
from ._list_iceberg_namespace_details_response import ListIcebergNamespaceDetailsResponse
from ._list_iceberg_snapshots_request import ListIcebergSnapshotsRequest
from ._list_iceberg_snapshots_response_body import ListIcebergSnapshotsResponseBody
from ._list_iceberg_snapshots_response import ListIcebergSnapshotsResponse
from ._list_iceberg_table_details_request import ListIcebergTableDetailsRequest
from ._list_iceberg_table_details_response_body import ListIcebergTableDetailsResponseBody
from ._list_iceberg_table_details_response import ListIcebergTableDetailsResponse
from ._list_partition_summaries_request import ListPartitionSummariesRequest
from ._list_partition_summaries_response import ListPartitionSummariesResponse
from ._list_partitions_request import ListPartitionsRequest
from ._list_partitions_response_body import ListPartitionsResponseBody
from ._list_partitions_response import ListPartitionsResponse
from ._list_partitions_by_names_request import ListPartitionsByNamesRequest
from ._list_partitions_by_names_response_body import ListPartitionsByNamesResponseBody
from ._list_partitions_by_names_response import ListPartitionsByNamesResponse
from ._list_permissions_request import ListPermissionsRequest
from ._list_permissions_response_body import ListPermissionsResponseBody
from ._list_permissions_response import ListPermissionsResponse
from ._list_provided_shares_request import ListProvidedSharesRequest
from ._list_provided_shares_response_body import ListProvidedSharesResponseBody
from ._list_provided_shares_response import ListProvidedSharesResponse
from ._list_received_shares_request import ListReceivedSharesRequest
from ._list_received_shares_response_body import ListReceivedSharesResponseBody
from ._list_received_shares_response import ListReceivedSharesResponse
from ._list_receivers_request import ListReceiversRequest
from ._list_receivers_response_body import ListReceiversResponseBody
from ._list_receivers_response import ListReceiversResponse
from ._list_role_users_request import ListRoleUsersRequest
from ._list_role_users_response_body import ListRoleUsersResponseBody
from ._list_role_users_response import ListRoleUsersResponse
from ._list_roles_request import ListRolesRequest
from ._list_roles_response_body import ListRolesResponseBody
from ._list_roles_response import ListRolesResponse
from ._list_share_receivers_request import ListShareReceiversRequest
from ._list_share_receivers_response_body import ListShareReceiversResponseBody
from ._list_share_receivers_response import ListShareReceiversResponse
from ._list_share_resources_request import ListShareResourcesRequest
from ._list_share_resources_response_body import ListShareResourcesResponseBody
from ._list_share_resources_response import ListShareResourcesResponse
from ._list_snapshots_request import ListSnapshotsRequest
from ._list_snapshots_response_body import ListSnapshotsResponseBody
from ._list_snapshots_response import ListSnapshotsResponse
from ._list_table_details_request import ListTableDetailsRequest
from ._list_table_details_response_body import ListTableDetailsResponseBody
from ._list_table_details_response import ListTableDetailsResponse
from ._list_tables_request import ListTablesRequest
from ._list_tables_response_body import ListTablesResponseBody
from ._list_tables_response import ListTablesResponse
from ._list_user_roles_request import ListUserRolesRequest
from ._list_user_roles_response_body import ListUserRolesResponseBody
from ._list_user_roles_response import ListUserRolesResponse
from ._list_users_request import ListUsersRequest
from ._list_users_response_body import ListUsersResponseBody
from ._list_users_response import ListUsersResponse
from ._list_view_details_request import ListViewDetailsRequest
from ._list_view_details_response_body import ListViewDetailsResponseBody
from ._list_view_details_response import ListViewDetailsResponse
from ._list_views_request import ListViewsRequest
from ._list_views_response_body import ListViewsResponseBody
from ._list_views_response import ListViewsResponse
from ._refresh_partition_storage_request import RefreshPartitionStorageRequest
from ._refresh_partition_storage_response import RefreshPartitionStorageResponse
from ._refresh_table_storage_request import RefreshTableStorageRequest
from ._refresh_table_storage_response import RefreshTableStorageResponse
from ._refresh_user_sync_response import RefreshUserSyncResponse
from ._revoke_role_from_users_request import RevokeRoleFromUsersRequest
from ._revoke_role_from_users_response import RevokeRoleFromUsersResponse
from ._rollback_table_request import RollbackTableRequest
from ._rollback_table_response import RollbackTableResponse
from ._submit_query_request import SubmitQueryRequest
from ._submit_query_response_body import SubmitQueryResponseBody
from ._submit_query_response import SubmitQueryResponse
from ._subscribe_response import SubscribeResponse
from ._untag_resources_request import UntagResourcesRequest
from ._untag_resources_shrink_request import UntagResourcesShrinkRequest
from ._untag_resources_response import UntagResourcesResponse
from ._update_access_control_settings_request import UpdateAccessControlSettingsRequest
from ._update_access_control_settings_response import UpdateAccessControlSettingsResponse
from ._update_role_request import UpdateRoleRequest
from ._update_role_response import UpdateRoleResponse
from ._update_role_users_request import UpdateRoleUsersRequest
from ._update_role_users_response import UpdateRoleUsersResponse
from ._update_vpc_config_request import UpdateVpcConfigRequest
from ._update_vpc_config_response import UpdateVpcConfigResponse
from ._verify_catalog_kms_request import VerifyCatalogKmsRequest
from ._verify_catalog_kms_response_body import VerifyCatalogKmsResponseBody
from ._verify_catalog_kms_response import VerifyCatalogKmsResponse
from ._ask_dlf_usage_summary import AskDlfUsageSummaryGroups
from ._cache_cluster import CacheClusterVSwitches
from ._permission import PermissionColumns
from ._statement_result import StatementResultSchema
from ._describe_regions_response_body import DescribeRegionsResponseBodyRegions
from ._get_vpc_config_response_body import GetVpcConfigResponseBodyTrustedVpcs
from ._update_vpc_config_request import UpdateVpcConfigRequestUpdates

__all__ = [
    AskDlfUsageSummary,
    CacheCluster,
    CacheLoadTaskInfo,
    Catalog,
    CatalogSummary,
    CatalogSummaryTrend,
    CleanRoom,
    CleanRoomAnalysis,
    CleanRoomAnalysisOutput,
    CleanRoomAnalysisParameter,
    CleanRoomAsset,
    CleanRoomAssetColumn,
    CleanRoomAssetSpec,
    CleanRoomCollaborator,
    CleanRoomCollaboratorSpec,
    CleanRoomOutputDelivery,
    CleanRoomOutputDestination,
    CleanRoomOutputDestinationSpec,
    CleanRoomPermission,
    CleanRoomReview,
    CleanRoomRun,
    CleanRoomRunAsset,
    CleanRoomRunOutput,
    ColumnMask,
    DataField,
    Database,
    DatabaseSummary,
    DateSummary,
    ErrorResponse,
    FailurePermission,
    FieldRef,
    FullDataType,
    FullInstant,
    FullSchemaChange,
    Function,
    FunctionChange,
    FunctionDefinition,
    FunctionFileResource,
    IcebergNestedField,
    IcebergPartitionField,
    IcebergSnapshot,
    IcebergTable,
    IcebergTableMetadata,
    Identifier,
    JuiceMeta,
    LanceTableTask,
    MoMValues,
    Move,
    Namespace,
    Partition,
    PartitionSummaries,
    PartitionSummary,
    Permission,
    Predicate,
    PrepayResource,
    ReceivedShare,
    Receiver,
    ResourceTag,
    Role,
    RowFilter,
    SavedQuery,
    SavedQueryResource,
    SavedQuerySummary,
    Schema,
    Share,
    ShareOptions,
    ShareResource,
    Snapshot,
    StatementResult,
    Table,
    TableCompaction,
    TableCompactionHistory,
    TableConsumer,
    TableSnapshot,
    TableSummary,
    TagResource,
    Transform,
    TransformInput,
    User,
    View,
    ViewChange,
    ViewSchema,
    ViewSchemaChange,
    AlterCatalogRequest,
    AlterCatalogResponseBody,
    AlterCatalogResponse,
    AlterDatabaseRequest,
    AlterDatabaseResponseBody,
    AlterDatabaseResponse,
    AlterPartitionStorageRequest,
    AlterPartitionStorageResponse,
    AlterReceiverRequest,
    AlterReceiverResponse,
    AlterShareRequest,
    AlterShareResponse,
    AlterShareReceiversRequest,
    AlterShareReceiversResponse,
    AlterShareResourcesRequest,
    AlterShareResourcesResponse,
    AlterTableRequest,
    AlterTableResponse,
    AlterTableSchemaRequest,
    AlterTableSchemaResponse,
    AlterTableStorageRequest,
    AlterTableStorageResponse,
    BatchGrantPermissionsRequest,
    BatchGrantPermissionsResponseBody,
    BatchGrantPermissionsResponse,
    BatchRevokePermissionsRequest,
    BatchRevokePermissionsResponseBody,
    BatchRevokePermissionsResponse,
    CreateCatalogRequest,
    CreateCatalogResponseBody,
    CreateCatalogResponse,
    CreateDatabaseRequest,
    CreateDatabaseResponse,
    CreateReceiverRequest,
    CreateReceiverResponse,
    CreateRoleRequest,
    CreateRoleResponse,
    CreateShareRequest,
    CreateShareResponse,
    CreateTableRequest,
    CreateTableResponse,
    DeleteRoleRequest,
    DeleteRoleResponse,
    DescribeRegionsResponseBody,
    DescribeRegionsResponse,
    DropCatalogResponse,
    DropDatabaseResponse,
    DropReceiverResponse,
    DropShareResponse,
    DropTableResponse,
    GetAccessControlSettingsRequest,
    GetAccessControlSettingsResponseBody,
    GetAccessControlSettingsResponse,
    GetCatalogResponse,
    GetCatalogByIdResponse,
    GetCatalogKmsGrantsRequest,
    GetCatalogKmsGrantsResponseBody,
    GetCatalogKmsGrantsResponse,
    GetCatalogSummaryRequest,
    GetCatalogSummaryResponse,
    GetCatalogSummaryTrendRequest,
    GetCatalogSummaryTrendResponse,
    GetCatalogTokenResponseBody,
    GetCatalogTokenResponse,
    GetDatabaseResponse,
    GetDatabaseSummaryRequest,
    GetDatabaseSummaryResponse,
    GetIcebergNamespaceResponse,
    GetIcebergTableResponse,
    GetQueryRequest,
    GetQueryResponseBody,
    GetQueryResponse,
    GetReceiverResponse,
    GetRegionStatusResponseBody,
    GetRegionStatusResponse,
    GetRoleRequest,
    GetRoleResponse,
    GetShareResponse,
    GetTableResponse,
    GetTableCompactionResponse,
    GetTableSnapshotResponse,
    GetTableSummaryRequest,
    GetTableSummaryResponse,
    GetTableTokenRequest,
    GetTableTokenResponseBody,
    GetTableTokenResponse,
    GetUserRequest,
    GetUserResponse,
    GetVpcConfigResponseBody,
    GetVpcConfigResponse,
    GrantRoleToUsersRequest,
    GrantRoleToUsersResponse,
    ListCatalogsRequest,
    ListCatalogsResponseBody,
    ListCatalogsResponse,
    ListDatabaseDetailsRequest,
    ListDatabaseDetailsResponseBody,
    ListDatabaseDetailsResponse,
    ListDatabasesRequest,
    ListDatabasesResponseBody,
    ListDatabasesResponse,
    ListFunctionsRequest,
    ListFunctionsResponseBody,
    ListFunctionsResponse,
    ListIcebergNamespaceDetailsRequest,
    ListIcebergNamespaceDetailsResponseBody,
    ListIcebergNamespaceDetailsResponse,
    ListIcebergSnapshotsRequest,
    ListIcebergSnapshotsResponseBody,
    ListIcebergSnapshotsResponse,
    ListIcebergTableDetailsRequest,
    ListIcebergTableDetailsResponseBody,
    ListIcebergTableDetailsResponse,
    ListPartitionSummariesRequest,
    ListPartitionSummariesResponse,
    ListPartitionsRequest,
    ListPartitionsResponseBody,
    ListPartitionsResponse,
    ListPartitionsByNamesRequest,
    ListPartitionsByNamesResponseBody,
    ListPartitionsByNamesResponse,
    ListPermissionsRequest,
    ListPermissionsResponseBody,
    ListPermissionsResponse,
    ListProvidedSharesRequest,
    ListProvidedSharesResponseBody,
    ListProvidedSharesResponse,
    ListReceivedSharesRequest,
    ListReceivedSharesResponseBody,
    ListReceivedSharesResponse,
    ListReceiversRequest,
    ListReceiversResponseBody,
    ListReceiversResponse,
    ListRoleUsersRequest,
    ListRoleUsersResponseBody,
    ListRoleUsersResponse,
    ListRolesRequest,
    ListRolesResponseBody,
    ListRolesResponse,
    ListShareReceiversRequest,
    ListShareReceiversResponseBody,
    ListShareReceiversResponse,
    ListShareResourcesRequest,
    ListShareResourcesResponseBody,
    ListShareResourcesResponse,
    ListSnapshotsRequest,
    ListSnapshotsResponseBody,
    ListSnapshotsResponse,
    ListTableDetailsRequest,
    ListTableDetailsResponseBody,
    ListTableDetailsResponse,
    ListTablesRequest,
    ListTablesResponseBody,
    ListTablesResponse,
    ListUserRolesRequest,
    ListUserRolesResponseBody,
    ListUserRolesResponse,
    ListUsersRequest,
    ListUsersResponseBody,
    ListUsersResponse,
    ListViewDetailsRequest,
    ListViewDetailsResponseBody,
    ListViewDetailsResponse,
    ListViewsRequest,
    ListViewsResponseBody,
    ListViewsResponse,
    RefreshPartitionStorageRequest,
    RefreshPartitionStorageResponse,
    RefreshTableStorageRequest,
    RefreshTableStorageResponse,
    RefreshUserSyncResponse,
    RevokeRoleFromUsersRequest,
    RevokeRoleFromUsersResponse,
    RollbackTableRequest,
    RollbackTableResponse,
    SubmitQueryRequest,
    SubmitQueryResponseBody,
    SubmitQueryResponse,
    SubscribeResponse,
    UntagResourcesRequest,
    UntagResourcesShrinkRequest,
    UntagResourcesResponse,
    UpdateAccessControlSettingsRequest,
    UpdateAccessControlSettingsResponse,
    UpdateRoleRequest,
    UpdateRoleResponse,
    UpdateRoleUsersRequest,
    UpdateRoleUsersResponse,
    UpdateVpcConfigRequest,
    UpdateVpcConfigResponse,
    VerifyCatalogKmsRequest,
    VerifyCatalogKmsResponseBody,
    VerifyCatalogKmsResponse,
    AskDlfUsageSummaryGroups,
    CacheClusterVSwitches,
    PermissionColumns,
    StatementResultSchema,
    DescribeRegionsResponseBodyRegions,
    GetVpcConfigResponseBodyTrustedVpcs,
    UpdateVpcConfigRequestUpdates
]
