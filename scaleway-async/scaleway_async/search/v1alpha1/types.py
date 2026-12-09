# This file was automatically generated. DO NOT EDIT.
# If you have any remark or suggestion do not hesitate to open an issue.
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Optional

from scaleway_core.bridge import (
    Region as ScwRegion,
    Zone as ScwZone,
)
from scaleway_core.utils import (
    StrEnumMeta,
)


class ObsDatasourceInfoDataType(str, Enum, metaclass=StrEnumMeta):
    UNKNOWN_DATA_TYPE = "unknown_data_type"
    METRICS = "metrics"
    LOGS = "logs"
    TRACES = "traces"

    def __str__(self) -> str:
        return str(self.value)


class ObsExporterInfoDestinationType(str, Enum, metaclass=StrEnumMeta):
    UNKNOWN_DESTINATION_TYPE = "unknown_destination_type"
    DATADOG = "datadog"
    OTLP = "otlp"

    def __str__(self) -> str:
        return str(self.value)


class ResourceType(str, Enum, metaclass=StrEnumMeta):
    UNKNOWN_TYPE = "unknown_type"
    INSTANCE_SERVER = "instance_server"
    INSTANCE_VOLUME = "instance_volume"
    INSTANCE_IMAGE = "instance_image"
    INSTANCE_SECURITY_GROUP = "instance_security_group"
    INSTANCE_PRIVATE_NIC = "instance_private_nic"
    INSTANCE_SNAPSHOT = "instance_snapshot"
    INSTANCE_PLACEMENT_GROUP = "instance_placement_group"
    INSTANCE_TEMPLATE = "instance_template"
    K8S_CLUSTER = "k8s_cluster"
    K8S_POOL = "k8s_pool"
    K8S_NODE = "k8s_node"
    DOMAIN_DOMAIN = "domain_domain"
    DNS_ZONE = "dns_zone"
    VPC_PRIVATE_NETWORK = "vpc_private_network"
    VPC_VPC = "vpc_vpc"
    VPG_GATEWAY = "vpg_gateway"
    APPLE_SILICON_SERVER = "apple_silicon_server"
    RDB_INSTANCE = "rdb_instance"
    RDB_SNAPSHOT = "rdb_snapshot"
    RDB_BACKUP = "rdb_backup"
    BAREMETAL_SERVER = "baremetal_server"
    TEM_DOMAIN = "tem_domain"
    LB_SERVER = "lb_server"
    SERVERLESS_FUNCTIONS_FUNCTION = "serverless_functions_function"
    SERVERLESS_CONTAINERS_CONTAINER = "serverless_containers_container"
    SERVERLESS_CONTAINERS_NAMESPACE = "serverless_containers_namespace"
    SERVERLESS_CONTAINERS_DOMAIN = "serverless_containers_domain"
    SERVERLESS_CONTAINERS_TRIGGER = "serverless_containers_trigger"
    WBH_HOSTING = "wbh_hosting"
    REDIS_CLUSTER = "redis_cluster"
    SM_SECRET = "sm_secret"
    KMS_KEY = "kms_key"
    EDG_PIPELINE = "edg_pipeline"
    MNQ_NATS_ACCOUNT = "mnq_nats_account"
    SBS_VOLUME = "sbs_volume"
    SBS_SNAPSHOT = "sbs_snapshot"
    IAM_SSH_KEY = "iam_ssh_key"
    SERVERLESS_JOB_DEFINITION = "serverless_job_definition"
    SERVERLESS_SQLDB_DATABASE = "serverless_sqldb_database"
    SERVERLESS_SQLDB_BACKUP = "serverless_sqldb_backup"
    DATALAB = "datalab"
    MGDB_INSTANCE = "mgdb_instance"
    MGDB_SNAPSHOT = "mgdb_snapshot"
    IFR_DEPLOYMENT = "ifr_deployment"
    IFR_MODEL = "ifr_model"
    GAPI_BATCH = "gapi_batch"
    DTWH_DEPLOYMENT = "dtwh_deployment"
    OBS_DATASOURCE = "obs_datasource"
    OBS_EXPORTER = "obs_exporter"
    SVPN_VPN_GATEWAY = "svpn_vpn_gateway"
    SVPN_CUSTOMER_GATEWAY = "svpn_customer_gateway"
    SVPN_CONNECTION = "svpn_connection"
    SVPN_ROUTING_POLICY = "svpn_routing_policy"
    KAFK_CLUSTER = "kafk_cluster"
    SEDB_CLUSTER = "sedb_cluster"
    AUTOSCALING_GROUP = "autoscaling_group"
    WOFL_DEFINITION = "wofl_definition"
    WOFL_RUN = "wofl_run"
    KVDB_INSTANCE = "kvdb_instance"
    KVDB_SNAPSHOT = "kvdb_snapshot"

    def __str__(self) -> str:
        return str(self.value)


class SearchResourcesRequestOrderBy(str, Enum, metaclass=StrEnumMeta):
    RELEVANCE = "relevance"
    CREATED_AT_ASC = "created_at_asc"
    CREATED_AT_DESC = "created_at_desc"
    MODIFIED_AT_ASC = "modified_at_asc"
    MODIFIED_AT_DESC = "modified_at_desc"
    NAME_ASC = "name_asc"
    NAME_DESC = "name_desc"
    TYPE_ASC = "type_asc"
    TYPE_DESC = "type_desc"

    def __str__(self) -> str:
        return str(self.value)


@dataclass
class BrmServerInfo:
    ip: str
    """
    IP address of the Baremetal server.
    """


@dataclass
class IamSSHKeyInfo:
    fingerprint: str
    """
    Fingerprint of the SSH key.
    """


@dataclass
class ObsDatasourceInfo:
    type_: ObsDatasourceInfoDataType
    """
    Type of data handled by the OBS datasource.
    """


@dataclass
class ObsExporterInfo:
    destination_type: ObsExporterInfoDestinationType
    """
    Destination type of the OBS exporter.
    """


@dataclass
class ServerlessContainersContainerInfo:
    namespace_id: str
    """
    ID of the Namespace the Serverless Container belongs to.
    """


@dataclass
class ServerlessFunctionsFunctionInfo:
    namespace_id: str
    """
    ID of the Namespace the Serverless Function belongs to.
    """


@dataclass
class ServerlessSqldbBackupInfo:
    database_id: str
    """
    ID of the Serverless SQL Database the backup belongs to.
    """


@dataclass
class VpcPrivateNetworkInfo:
    vpc_id: str
    """
    ID of the VPC the Private Network belongs to.
    """


@dataclass
class WoflDefinitionInfo:
    workflow_id: str


@dataclass
class WoflRunInfo:
    workflow_id: str


@dataclass
class Resource:
    id: str
    """
    ID of the resource.
    """

    organization_id: str
    """
    ID of the Organization the resource belongs to.
    """

    type_: ResourceType
    """
    Type of the resource.
    """

    name: Optional[str] = None
    """
    Name of the resource.
    """

    project_id: Optional[str] = None
    """
    ID of the Project the resource belongs to.
    """

    created_at: Optional[datetime] = None
    """
    Creation date.
    """

    updated_at: Optional[datetime] = None
    """
    Last update date.
    """

    global_: Optional[bool] = False

    zone: Optional[ScwZone] = None

    region: Optional[ScwRegion] = None

    vpc_private_network_info: Optional[VpcPrivateNetworkInfo] = None

    serverless_functions_function_info: Optional[ServerlessFunctionsFunctionInfo] = None

    serverless_containers_container_info: Optional[
        ServerlessContainersContainerInfo
    ] = None

    serverless_sqldb_backup_info: Optional[ServerlessSqldbBackupInfo] = None

    baremetal_server_info: Optional[BrmServerInfo] = None

    iam_ssh_key_info: Optional[IamSSHKeyInfo] = None

    obs_datasource_info: Optional[ObsDatasourceInfo] = None

    obs_exporter_info: Optional[ObsExporterInfo] = None

    wofl_definition_info: Optional[WoflDefinitionInfo] = None

    wofl_run_info: Optional[WoflRunInfo] = None


@dataclass
class SearchResourcesRequest:
    query: str
    """
    Search query.
    """

    organization_id: Optional[str] = None
    """
    ID of the Organization to search in.
    """

    project_ids: Optional[list[str]] = field(default_factory=list)
    """
    List of Project IDs to filter the resources by.
    """

    types: Optional[list[ResourceType]] = field(default_factory=list)
    """
    List of resource types to filter the resources by.
    """

    localities: Optional[list[str]] = field(default_factory=list)
    """
    List of scopes (zones, regions, or global) to filter the resources by.
    """

    created_after: Optional[datetime] = None
    """
    Filter resources created after this timestamp.
    """

    created_before: Optional[datetime] = None
    """
    Filter resources created before this timestamp.
    """

    modified_after: Optional[datetime] = None
    """
    Filter resources modified after this timestamp.
    """

    modified_before: Optional[datetime] = None
    """
    Filter resources modified before this timestamp.
    """

    page_token: Optional[str] = None
    """
    Leave empty or omit to fetch the first page.
    """

    page_size: Optional[int] = 0
    """
    Number of resources to retrieve per page.
    """

    order_by: Optional[SearchResourcesRequestOrderBy] = (
        SearchResourcesRequestOrderBy.RELEVANCE
    )
    """
    Sort order in the response.
    """


@dataclass
class SearchResourcesResponse:
    resources: list[Resource]
    """
    Top resources found.
    """

    next_page_token: str
    """
    If this string is empty, it means there are no more pages available.
    """
