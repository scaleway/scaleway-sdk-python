# This file was automatically generated. DO NOT EDIT.
# If you have any remark or suggestion do not hesitate to open an issue.
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Optional

from scaleway_core.bridge import (
    Region as ScwRegion,
)
from scaleway_core.utils import (
    StrEnumMeta,
)


class ArtifactStatus(str, Enum, metaclass=StrEnumMeta):
    UNKNOWN_STATUS = "unknown_status"
    READY = "ready"
    LOCKED = "locked"

    def __str__(self) -> str:
        return str(self.value)


class ListArtifactsRequestOrderBy(str, Enum, metaclass=StrEnumMeta):
    CREATED_AT_ASC = "created_at_asc"
    CREATED_AT_DESC = "created_at_desc"
    NAME_ASC = "name_asc"
    NAME_DESC = "name_desc"

    def __str__(self) -> str:
        return str(self.value)


class ListArtifactsRequestTagsFilter(str, Enum, metaclass=StrEnumMeta):
    ALL = "all"
    TAGGED_ONLY = "tagged_only"
    UNTAGGED_ONLY = "untagged_only"

    def __str__(self) -> str:
        return str(self.value)


class ListNamespacesRequestOrderBy(str, Enum, metaclass=StrEnumMeta):
    CREATED_AT_ASC = "created_at_asc"
    CREATED_AT_DESC = "created_at_desc"
    NAME_ASC = "name_asc"
    NAME_DESC = "name_desc"

    def __str__(self) -> str:
        return str(self.value)


class ListRegistriesRequestOrderBy(str, Enum, metaclass=StrEnumMeta):
    CREATED_AT_ASC = "created_at_asc"
    CREATED_AT_DESC = "created_at_desc"
    NAME_ASC = "name_asc"
    NAME_DESC = "name_desc"

    def __str__(self) -> str:
        return str(self.value)


class ListRepositoriesRequestOrderBy(str, Enum, metaclass=StrEnumMeta):
    CREATED_AT_ASC = "created_at_asc"
    CREATED_AT_DESC = "created_at_desc"
    NAME_ASC = "name_asc"
    NAME_DESC = "name_desc"

    def __str__(self) -> str:
        return str(self.value)


class NamespaceStatus(str, Enum, metaclass=StrEnumMeta):
    UNKNOWN_STATUS = "unknown_status"
    READY = "ready"
    DELETING = "deleting"
    LOCKED = "locked"
    KEY_ROTATING = "key_rotating"

    def __str__(self) -> str:
        return str(self.value)


class RegistryStatus(str, Enum, metaclass=StrEnumMeta):
    UNKNOWN_STATUS = "unknown_status"
    READY = "ready"
    DELETING = "deleting"
    LOCKED = "locked"

    def __str__(self) -> str:
        return str(self.value)


class RepositoryStatus(str, Enum, metaclass=StrEnumMeta):
    UNKNOWN_STATUS = "unknown_status"
    READY = "ready"
    LOCKED = "locked"

    def __str__(self) -> str:
        return str(self.value)


@dataclass
class Artifact:
    id: str
    """
    Artifact ID.
    """

    repository_id: str
    """
    ID of the Repository the artifact is bound to.
    """

    name: str
    """
    The full path name that identify the artifact.
    """

    digest: str
    """
    Digest of the artifact.
    """

    size: int
    """
    Size of the artifact.
    """

    status: ArtifactStatus
    """
    Artifact status.
    """

    region: ScwRegion
    """
    Region.
    """

    tags: list[str]
    """
    List of bound tags.
    """

    srn: str
    """
    The SRN of the artifact.
    """

    created_at: Optional[datetime] = None
    """
    Date and time of creation.
    """


@dataclass
class Namespace:
    id: str
    """
    Namespace ID.
    """

    name: str
    """
    Namespace name, unique in a registry_id.
    """

    description: str
    """
    Description of the namespace.
    """

    status: NamespaceStatus
    """
    Namespace status.
    """

    region: ScwRegion
    """
    Region.
    """

    srn: str
    """
    The SRN of the namespace.
    """

    registry_id: str
    """
    Registry ID the namespace belongs to.
    """

    size: int
    """
    Namespace total size in bytes; the cumulated repositories size.
    """

    created_at: Optional[datetime] = None
    """
    Date and time of creation.
    """

    updated_at: Optional[datetime] = None
    """
    Date and time of last update.
    """

    kms_key_id: Optional[str] = None
    """
    The KMS Key ID used to encrypt the data.
    """


@dataclass
class Registry:
    id: str
    """
    Registry ID.
    """

    name: str
    """
    Registry name, unique in a project_id.
    """

    description: str
    """
    Description of the registry.
    """

    status: RegistryStatus
    """
    Registry status.
    """

    hostname: str
    """
    The hostname of the registry.
    """

    region: ScwRegion
    """
    Region.
    """

    srn: str
    """
    The SRN of the registry.
    """

    project_id: str
    """
    Project ID the registry belongs to.
    """

    organization_id: str
    """
    Organization ID the registry belongs to.
    """

    size: int
    """
    Registry total size in bytes; the cumulated namespaces size.
    """

    created_at: Optional[datetime] = None
    """
    Date and time of creation.
    """

    updated_at: Optional[datetime] = None
    """
    Date and time of last update.
    """

    default_kms_key_id: Optional[str] = None
    """
    The KMS Key ID used by the namespaces to encrypt the data.
    """


@dataclass
class Repository:
    id: str
    """
    Repository ID.
    """

    name: str
    """
    Repository name.
    """

    namespace_id: str
    """
    Namespace ID in which the repository is located into.
    """

    status: RepositoryStatus
    """
    Repository status.
    """

    size: int
    """
    Repository total size in bytes.
    """

    region: ScwRegion
    """
    Region.
    """

    srn: str
    """
    The SRN of the repository.
    """

    created_at: Optional[datetime] = None
    """
    Date on which the repository was created.
    """

    updated_at: Optional[datetime] = None
    """
    Date on which the repository was last updated.
    """


@dataclass
class CreateArtifactTagRequest:
    name: str
    """
    Name of the tag.
    """

    artifact_id: str
    """
    ID of the artifact to attach the tag to.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """


@dataclass
class CreateNamespaceRequest:
    name: str
    """
    Namespace name.
    """

    registry_id: str
    """
    Registry ID the namespace belongs to.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """

    description: Optional[str] = None
    """
    Namespace description.
    """

    kms_key_id: Optional[str] = None
    """
    The KMS Key ID used to encrypt the data.
    """


@dataclass
class CreateRegistryRequest:
    name: str
    """
    Registry name.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """

    description: Optional[str] = None
    """
    Registry description.
    """

    project_id: Optional[str] = None
    """
    Project ID on which the registry will be created.
    """

    default_kms_key_id: Optional[str] = None
    """
    The default KMS Key ID populated to namespaces.
    """


@dataclass
class DeleteArtifactTagsRequest:
    names: list[str]
    """
    Names of the tags to delete.
    """

    artifact_id: str
    """
    ID of the artifact to detach the tag from.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """


@dataclass
class DeleteArtifactsRequest:
    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """

    artifact_ids: Optional[list[str]] = field(default_factory=list)


@dataclass
class DeleteNamespaceRequest:
    namespace_id: str
    """
    ID of the namespace to delete.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """


@dataclass
class DeleteRegistryRequest:
    registry_id: str
    """
    ID of the registry to delete.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """


@dataclass
class DeleteRepositoryRequest:
    repository_id: str
    """
    ID of the repository to delete.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """


@dataclass
class GetArtifactRequest:
    artifact_id: str
    """
    ID of the artifact to get.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """


@dataclass
class GetNamespaceRequest:
    namespace_id: str
    """
    ID of the namespace to get.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """


@dataclass
class GetRegistryRequest:
    registry_id: str
    """
    ID of the registry to get.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """


@dataclass
class GetRepositoryRequest:
    repository_id: str
    """
    ID of the repository to get.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """


@dataclass
class ListArtifactsRequest:
    repository_id: str
    """
    Repository ID on which to filter the returned artifacts.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """

    page: Optional[int] = 0
    """
    Page number to return for artifacts, from the paginated results.
    """

    page_size: Optional[int] = 0
    """
    Maximum number of artifacts per page.
    """

    order_by: Optional[ListArtifactsRequestOrderBy] = (
        ListArtifactsRequestOrderBy.CREATED_AT_ASC
    )
    """
    Sort order of returned artifacts, defaults to `created_at_asc`.
    """

    tags_filter: Optional[ListArtifactsRequestTagsFilter] = (
        ListArtifactsRequestTagsFilter.ALL
    )
    """
    Filter on artifacts that are tagged or untagged (sha256 addressed).
    """


@dataclass
class ListArtifactsResponse:
    artifacts: list[Artifact]
    """
    Paginated list of artifacts that match the selected filters.
    """

    total_count: int
    """
    Total number of artifacts that match the selected filters.
    """


@dataclass
class ListNamespacesRequest:
    registry_id: str
    """
    Registry ID the namespace belongs to.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """

    page: Optional[int] = 0
    """
    Page number to return for namespaces, from the paginated results.
    """

    page_size: Optional[int] = 0
    """
    Maximum number of namespaces per page.
    """

    order_by: Optional[ListNamespacesRequestOrderBy] = (
        ListNamespacesRequestOrderBy.CREATED_AT_ASC
    )
    """
    Sort order of returned namespaces, defaults to `created_at_asc`.
    """

    name: Optional[str] = None
    """
    Name on which to filter the returned namespaces (partial match).
    """


@dataclass
class ListNamespacesResponse:
    namespaces: list[Namespace]
    """
    Paginated list of namespaces that match the selected filters.
    """

    total_count: int
    """
    Total number of namespaces that match the selected filters.
    """


@dataclass
class ListRegistriesRequest:
    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """

    page: Optional[int] = 0
    """
    Page number to return for registries, from the paginated results.
    """

    page_size: Optional[int] = 0
    """
    Maximum number of registries per page.
    """

    order_by: Optional[ListRegistriesRequestOrderBy] = (
        ListRegistriesRequestOrderBy.CREATED_AT_ASC
    )
    """
    Sort order of returned registries, defaults to `created_at_asc`.
    """

    name: Optional[str] = None
    """
    Name on which to filter the returned registries (partial match).
    """

    project_id: Optional[str] = None

    organization_id: Optional[str] = None


@dataclass
class ListRegistriesResponse:
    registries: list[Registry]
    """
    Paginated list of registries that match the selected filters.
    """

    total_count: int
    """
    Total number of registries that match the selected filters.
    """


@dataclass
class ListRepositoriesRequest:
    namespace_id: str
    """
    Namespace ID on which to filter the returned repositories.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """

    page: Optional[int] = 0
    """
    Page number to return for repositories, from the paginated results.
    """

    page_size: Optional[int] = 0
    """
    Maximum number of repositories per page.
    """

    order_by: Optional[ListRepositoriesRequestOrderBy] = (
        ListRepositoriesRequestOrderBy.CREATED_AT_ASC
    )
    """
    Sort order of returned repositories, defaults to `created_at_asc`.
    """

    name: Optional[str] = None
    """
    Name on which to filter the returned repositories (partial match).
    """


@dataclass
class ListRepositoriesResponse:
    repositories: list[Repository]
    """
    Paginated list of repositories that match the selected filters.
    """

    total_count: int
    """
    Total number of repositories that match the selected filters.
    """


@dataclass
class UpdateNamespaceRequest:
    namespace_id: str
    """
    ID of the namespace to update.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """

    description: Optional[str] = None
    """
    Namespace description.
    """

    kms_key_id: Optional[str] = None
    """
    The KMS Key ID used to encrypt the data.
    """


@dataclass
class UpdateRegistryRequest:
    registry_id: str
    """
    ID of the registry to update.
    """

    region: Optional[ScwRegion] = None
    """
    Region to target. If none is passed will use default region from the config.
    """

    description: Optional[str] = None
    """
    Registry description.
    """

    default_kms_key_id: Optional[str] = None
    """
    The default KMS Key ID populated to namespaces.
    """
