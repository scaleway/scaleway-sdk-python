# This file was automatically generated. DO NOT EDIT.
# If you have any remark or suggestion do not hesitate to open an issue.
from .types import CreateServerRequestBookIPIPType
from .types import CreateServerRequestServerVolumeVolumeType
from .types import CreateVolumeRequestVolumeType
from .types import ListDedicatedPoolsRequestOrderBy
from .types import ListPlacementGroupsRequestOrderBy
from .types import ListPrivateNetworkInterfacesRequestOrderBy
from .types import ListSecurityGroupsRequestOrderBy
from .types import ListServersRequestOrderBy
from .types import ListSnapshotsRequestOrderBy
from .types import ListTemplatesRequestOrderBy
from .types import ListVolumesRequestOrderBy
from .types import PlacementGroupPolicyType
from .types import PrivateNetworkInterfaceStatus
from .content import PRIVATE_NETWORK_INTERFACE_TRANSIENT_STATUSES
from .types import SecurityGroupAction
from .types import SecurityGroupRuleAction
from .types import SecurityGroupRuleDirection
from .types import SecurityGroupRuleProtocol
from .types import ServerArchitecture
from .types import ServerCDROMOption
from .types import ServerFilesystemStatus
from .content import SERVER_FILESYSTEM_TRANSIENT_STATUSES
from .types import ServerIPStatus
from .content import SERVER_IP_TRANSIENT_STATUSES
from .types import ServerPrivateNetworkInterfaceStatus
from .content import SERVER_PRIVATE_NETWORK_INTERFACE_TRANSIENT_STATUSES
from .types import ServerPublicNetworkInterfaceStatus
from .content import SERVER_PUBLIC_NETWORK_INTERFACE_TRANSIENT_STATUSES
from .types import ServerStatus
from .content import SERVER_TRANSIENT_STATUSES
from .types import ServerTypeArchitecture
from .types import ServerTypeAvailability
from .types import ServerVolumeVolumeType
from .types import SnapshotStatus
from .content import SNAPSHOT_TRANSIENT_STATUSES
from .types import SnapshotVolumeType
from .types import VolumeStatus
from .content import VOLUME_TRANSIENT_STATUSES
from .types import VolumeVolumeType
from .types import SecurityGroupRulePortRange
from .types import CreateServerRequestBookIP
from .types import SecurityGroupRule
from .types import CreateServerRequestServerIP
from .types import CreateServerRequestCreateVolume
from .types import ServerTypeGpuInfo
from .types import ServerTypeLimits
from .types import ServerTypeSpotInfo
from .types import ServerIP
from .types import CreateTemplateRequestPrivateNetworkTemplate
from .types import CreateTemplateRequestVolumeTemplate
from .types import SecurityGroupRuleConfig
from .types import SecurityGroup
from .types import CreateServerRequestPublicNetworkInterface
from .types import CreateServerRequestServerVolume
from .types import DedicatedPoolPhysicalHost
from .types import DedicatedPoolServerType
from .types import DedicatedPoolSummary
from .types import PlacementGroup
from .types import PrivateNetworkInterfaceSummary
from .types import SecurityGroupSummary
from .types import ServerType
from .types import ServerSummary
from .types import Snapshot
from .types import TemplateSummary
from .types import VolumeType
from .types import Volume
from .types import ServerFilesystem
from .types import ServerMaintenanceInfo
from .types import ServerPrivateNetworkInterface
from .types import ServerPublicNetworkInterface
from .types import ServerRDPPassword
from .types import ServerRuntimeInfo
from .types import ServerVolume
from .types import UpdateServerRequestPublicNetworkInterface
from .types import UpdateTemplateRequestUpdatePrivateNetworks
from .types import UpdateTemplateRequestUpdateVolumes
from .types import AddSecurityGroupRulesRequest
from .types import AddSecurityGroupRulesResponse
from .types import AttachServerFileSystemRequest
from .types import AttachServerIPRequest
from .types import AttachServerPrivateNetworkInterfaceRequest
from .types import AttachServerVolumeRequest
from .types import CheckTemplateRequest
from .types import CreatePlacementGroupRequest
from .types import CreatePrivateNetworkInterfaceRequest
from .types import CreateSecurityGroupRequest
from .types import CreateServerFromTemplateRequest
from .types import CreateServerRequest
from .types import CreateTemplateRequest
from .types import DedicatedPool
from .types import DeletePlacementGroupRequest
from .types import DeletePrivateNetworkInterfaceRequest
from .types import DeleteSecurityGroupRequest
from .types import DeleteSecurityGroupRulesRequest
from .types import DeleteServerRequest
from .types import DeleteTemplateRequest
from .types import DeleteTemplateUserDataRequest
from .types import DeleteUserDataRequest
from .types import DetachAndDeletePrivateNetworkInterfaceRequest
from .types import DetachServerFileSystemRequest
from .types import DetachServerIPRequest
from .types import DetachServerPrivateNetworkInterfaceRequest
from .types import DetachServerVolumeRequest
from .types import GetDedicatedPoolRequest
from .types import GetPlacementGroupRequest
from .types import GetPrivateNetworkInterfaceRequest
from .types import GetResourceCountsRequest
from .types import GetSecurityGroupRequest
from .types import GetServerCloudInitRequest
from .types import GetServerRequest
from .types import GetTemplateCloudInitRequest
from .types import GetTemplateRequest
from .types import GetTemplateUserDataRequest
from .types import GetUserDataRequest
from .types import ListDedicatedPoolServerTypesRequest
from .types import ListDedicatedPoolServerTypesResponse
from .types import ListDedicatedPoolsRequest
from .types import ListDedicatedPoolsResponse
from .types import ListPlacementGroupsRequest
from .types import ListPlacementGroupsResponse
from .types import ListPrivateNetworkInterfacesRequest
from .types import ListPrivateNetworkInterfacesResponse
from .types import ListSecurityGroupsRequest
from .types import ListSecurityGroupsResponse
from .types import ListServerCompatibleTypesRequest
from .types import ListServerCompatibleTypesResponse
from .types import ListServerTypesRequest
from .types import ListServerTypesResponse
from .types import ListServersRequest
from .types import ListServersResponse
from .types import ListSnapshotsResponse
from .types import ListTemplateUserDataKeysRequest
from .types import ListTemplateUserDataKeysResponse
from .types import ListTemplatesRequest
from .types import ListTemplatesResponse
from .types import ListUserDataKeysRequest
from .types import ListUserDataKeysResponse
from .types import ListVolumeTypesResponse
from .types import ListVolumesResponse
from .types import PauseServerRequest
from .types import PrivateNetworkInterface
from .types import RebootServerRequest
from .types import ResourceCounts
from .types import Server
from .types import SetSecurityGroupRulesRequest
from .types import SetServerCloudInitRequest
from .types import SetServerDefaultIPRequest
from .types import SetTemplateCloudInitRequest
from .types import SetTemplateUserDataRequest
from .types import SetUserDataRequest
from .types import StartServerRequest
from .types import StartSpotServerRequest
from .types import StopAndDeleteServerRequest
from .types import StopServerRequest
from .types import Template
from .types import UpdateDedicatedPoolRequest
from .types import UpdatePlacementGroupRequest
from .types import UpdatePrivateNetworkInterfaceRequest
from .types import UpdateSecurityGroupRequest
from .types import UpdateSecurityGroupRuleRequest
from .types import UpdateServerRequest
from .types import UpdateTemplateRequest
from .types import UserData
from .types import VolumeApiCreateSnapshotRequest
from .types import VolumeApiCreateVolumeRequest
from .types import VolumeApiDeleteSnapshotRequest
from .types import VolumeApiDeleteVolumeRequest
from .types import VolumeApiExportSnapshotToObjectStorageRequest
from .types import VolumeApiGetSnapshotRequest
from .types import VolumeApiGetVolumeRequest
from .types import VolumeApiImportSnapshotFromObjectStorageRequest
from .types import VolumeApiListSnapshotsRequest
from .types import VolumeApiListVolumeTypesRequest
from .types import VolumeApiListVolumesRequest
from .types import VolumeApiUpdateSnapshotRequest
from .types import VolumeApiUpdateVolumeRequest
from .api import InstanceV2Alpha1API
from .api import InstanceV2Alpha1VolumeAPI

__all__ = [
    "CreateServerRequestBookIPIPType",
    "CreateServerRequestServerVolumeVolumeType",
    "CreateVolumeRequestVolumeType",
    "ListDedicatedPoolsRequestOrderBy",
    "ListPlacementGroupsRequestOrderBy",
    "ListPrivateNetworkInterfacesRequestOrderBy",
    "ListSecurityGroupsRequestOrderBy",
    "ListServersRequestOrderBy",
    "ListSnapshotsRequestOrderBy",
    "ListTemplatesRequestOrderBy",
    "ListVolumesRequestOrderBy",
    "PlacementGroupPolicyType",
    "PrivateNetworkInterfaceStatus",
    "PRIVATE_NETWORK_INTERFACE_TRANSIENT_STATUSES",
    "SecurityGroupAction",
    "SecurityGroupRuleAction",
    "SecurityGroupRuleDirection",
    "SecurityGroupRuleProtocol",
    "ServerArchitecture",
    "ServerCDROMOption",
    "ServerFilesystemStatus",
    "SERVER_FILESYSTEM_TRANSIENT_STATUSES",
    "ServerIPStatus",
    "SERVER_IP_TRANSIENT_STATUSES",
    "ServerPrivateNetworkInterfaceStatus",
    "SERVER_PRIVATE_NETWORK_INTERFACE_TRANSIENT_STATUSES",
    "ServerPublicNetworkInterfaceStatus",
    "SERVER_PUBLIC_NETWORK_INTERFACE_TRANSIENT_STATUSES",
    "ServerStatus",
    "SERVER_TRANSIENT_STATUSES",
    "ServerTypeArchitecture",
    "ServerTypeAvailability",
    "ServerVolumeVolumeType",
    "SnapshotStatus",
    "SNAPSHOT_TRANSIENT_STATUSES",
    "SnapshotVolumeType",
    "VolumeStatus",
    "VOLUME_TRANSIENT_STATUSES",
    "VolumeVolumeType",
    "SecurityGroupRulePortRange",
    "CreateServerRequestBookIP",
    "SecurityGroupRule",
    "CreateServerRequestServerIP",
    "CreateServerRequestCreateVolume",
    "ServerTypeGpuInfo",
    "ServerTypeLimits",
    "ServerTypeSpotInfo",
    "ServerIP",
    "CreateTemplateRequestPrivateNetworkTemplate",
    "CreateTemplateRequestVolumeTemplate",
    "SecurityGroupRuleConfig",
    "SecurityGroup",
    "CreateServerRequestPublicNetworkInterface",
    "CreateServerRequestServerVolume",
    "DedicatedPoolPhysicalHost",
    "DedicatedPoolServerType",
    "DedicatedPoolSummary",
    "PlacementGroup",
    "PrivateNetworkInterfaceSummary",
    "SecurityGroupSummary",
    "ServerType",
    "ServerSummary",
    "Snapshot",
    "TemplateSummary",
    "VolumeType",
    "Volume",
    "ServerFilesystem",
    "ServerMaintenanceInfo",
    "ServerPrivateNetworkInterface",
    "ServerPublicNetworkInterface",
    "ServerRDPPassword",
    "ServerRuntimeInfo",
    "ServerVolume",
    "UpdateServerRequestPublicNetworkInterface",
    "UpdateTemplateRequestUpdatePrivateNetworks",
    "UpdateTemplateRequestUpdateVolumes",
    "AddSecurityGroupRulesRequest",
    "AddSecurityGroupRulesResponse",
    "AttachServerFileSystemRequest",
    "AttachServerIPRequest",
    "AttachServerPrivateNetworkInterfaceRequest",
    "AttachServerVolumeRequest",
    "CheckTemplateRequest",
    "CreatePlacementGroupRequest",
    "CreatePrivateNetworkInterfaceRequest",
    "CreateSecurityGroupRequest",
    "CreateServerFromTemplateRequest",
    "CreateServerRequest",
    "CreateTemplateRequest",
    "DedicatedPool",
    "DeletePlacementGroupRequest",
    "DeletePrivateNetworkInterfaceRequest",
    "DeleteSecurityGroupRequest",
    "DeleteSecurityGroupRulesRequest",
    "DeleteServerRequest",
    "DeleteTemplateRequest",
    "DeleteTemplateUserDataRequest",
    "DeleteUserDataRequest",
    "DetachAndDeletePrivateNetworkInterfaceRequest",
    "DetachServerFileSystemRequest",
    "DetachServerIPRequest",
    "DetachServerPrivateNetworkInterfaceRequest",
    "DetachServerVolumeRequest",
    "GetDedicatedPoolRequest",
    "GetPlacementGroupRequest",
    "GetPrivateNetworkInterfaceRequest",
    "GetResourceCountsRequest",
    "GetSecurityGroupRequest",
    "GetServerCloudInitRequest",
    "GetServerRequest",
    "GetTemplateCloudInitRequest",
    "GetTemplateRequest",
    "GetTemplateUserDataRequest",
    "GetUserDataRequest",
    "ListDedicatedPoolServerTypesRequest",
    "ListDedicatedPoolServerTypesResponse",
    "ListDedicatedPoolsRequest",
    "ListDedicatedPoolsResponse",
    "ListPlacementGroupsRequest",
    "ListPlacementGroupsResponse",
    "ListPrivateNetworkInterfacesRequest",
    "ListPrivateNetworkInterfacesResponse",
    "ListSecurityGroupsRequest",
    "ListSecurityGroupsResponse",
    "ListServerCompatibleTypesRequest",
    "ListServerCompatibleTypesResponse",
    "ListServerTypesRequest",
    "ListServerTypesResponse",
    "ListServersRequest",
    "ListServersResponse",
    "ListSnapshotsResponse",
    "ListTemplateUserDataKeysRequest",
    "ListTemplateUserDataKeysResponse",
    "ListTemplatesRequest",
    "ListTemplatesResponse",
    "ListUserDataKeysRequest",
    "ListUserDataKeysResponse",
    "ListVolumeTypesResponse",
    "ListVolumesResponse",
    "PauseServerRequest",
    "PrivateNetworkInterface",
    "RebootServerRequest",
    "ResourceCounts",
    "Server",
    "SetSecurityGroupRulesRequest",
    "SetServerCloudInitRequest",
    "SetServerDefaultIPRequest",
    "SetTemplateCloudInitRequest",
    "SetTemplateUserDataRequest",
    "SetUserDataRequest",
    "StartServerRequest",
    "StartSpotServerRequest",
    "StopAndDeleteServerRequest",
    "StopServerRequest",
    "Template",
    "UpdateDedicatedPoolRequest",
    "UpdatePlacementGroupRequest",
    "UpdatePrivateNetworkInterfaceRequest",
    "UpdateSecurityGroupRequest",
    "UpdateSecurityGroupRuleRequest",
    "UpdateServerRequest",
    "UpdateTemplateRequest",
    "UserData",
    "VolumeApiCreateSnapshotRequest",
    "VolumeApiCreateVolumeRequest",
    "VolumeApiDeleteSnapshotRequest",
    "VolumeApiDeleteVolumeRequest",
    "VolumeApiExportSnapshotToObjectStorageRequest",
    "VolumeApiGetSnapshotRequest",
    "VolumeApiGetVolumeRequest",
    "VolumeApiImportSnapshotFromObjectStorageRequest",
    "VolumeApiListSnapshotsRequest",
    "VolumeApiListVolumeTypesRequest",
    "VolumeApiListVolumesRequest",
    "VolumeApiUpdateSnapshotRequest",
    "VolumeApiUpdateVolumeRequest",
    "InstanceV2Alpha1API",
    "InstanceV2Alpha1VolumeAPI",
]
