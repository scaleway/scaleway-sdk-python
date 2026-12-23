# This file was automatically generated. DO NOT EDIT.
# If you have any remark or suggestion do not hesitate to open an issue.

from typing import Any
from dateutil import parser

from scaleway_core.profile import ProfileDefaults
from .types import (
    ArtifactStatus,
    NamespaceStatus,
    RegistryStatus,
    RepositoryStatus,
    Artifact,
    Namespace,
    Registry,
    Repository,
    ListArtifactsResponse,
    ListNamespacesResponse,
    ListRegistriesResponse,
    ListRepositoriesResponse,
    CreateArtifactTagRequest,
    CreateNamespaceRequest,
    CreateRegistryRequest,
    UpdateNamespaceRequest,
    UpdateRegistryRequest,
)


def unmarshal_Artifact(data: Any) -> Artifact:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'Artifact' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("id", None)
    if field is not None:
        args["id"] = field
    else:
        args["id"] = None

    field = data.get("repository_id", None)
    if field is not None:
        args["repository_id"] = field
    else:
        args["repository_id"] = None

    field = data.get("name", None)
    if field is not None:
        args["name"] = field
    else:
        args["name"] = None

    field = data.get("digest", None)
    if field is not None:
        args["digest"] = field
    else:
        args["digest"] = None

    field = data.get("size", None)
    if field is not None:
        args["size"] = field
    else:
        args["size"] = 0

    field = data.get("status", None)
    if field is not None:
        args["status"] = field
    else:
        args["status"] = ArtifactStatus.UNKNOWN_STATUS

    field = data.get("region", None)
    if field is not None:
        args["region"] = field
    else:
        args["region"] = None

    field = data.get("tags", None)
    if field is not None:
        args["tags"] = field
    else:
        args["tags"] = []

    field = data.get("srn", None)
    if field is not None:
        args["srn"] = field
    else:
        args["srn"] = None

    field = data.get("created_at", None)
    if field is not None:
        args["created_at"] = parser.isoparse(field) if isinstance(field, str) else field
    else:
        args["created_at"] = None

    return Artifact(**args)


def unmarshal_Namespace(data: Any) -> Namespace:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'Namespace' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("id", None)
    if field is not None:
        args["id"] = field
    else:
        args["id"] = None

    field = data.get("name", None)
    if field is not None:
        args["name"] = field
    else:
        args["name"] = None

    field = data.get("description", None)
    if field is not None:
        args["description"] = field
    else:
        args["description"] = None

    field = data.get("status", None)
    if field is not None:
        args["status"] = field
    else:
        args["status"] = NamespaceStatus.UNKNOWN_STATUS

    field = data.get("region", None)
    if field is not None:
        args["region"] = field
    else:
        args["region"] = None

    field = data.get("srn", None)
    if field is not None:
        args["srn"] = field
    else:
        args["srn"] = None

    field = data.get("registry_id", None)
    if field is not None:
        args["registry_id"] = field
    else:
        args["registry_id"] = None

    field = data.get("size", None)
    if field is not None:
        args["size"] = field
    else:
        args["size"] = 0

    field = data.get("created_at", None)
    if field is not None:
        args["created_at"] = parser.isoparse(field) if isinstance(field, str) else field
    else:
        args["created_at"] = None

    field = data.get("updated_at", None)
    if field is not None:
        args["updated_at"] = parser.isoparse(field) if isinstance(field, str) else field
    else:
        args["updated_at"] = None

    field = data.get("kms_key_id", None)
    if field is not None:
        args["kms_key_id"] = field
    else:
        args["kms_key_id"] = None

    return Namespace(**args)


def unmarshal_Registry(data: Any) -> Registry:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'Registry' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("id", None)
    if field is not None:
        args["id"] = field
    else:
        args["id"] = None

    field = data.get("name", None)
    if field is not None:
        args["name"] = field
    else:
        args["name"] = None

    field = data.get("description", None)
    if field is not None:
        args["description"] = field
    else:
        args["description"] = None

    field = data.get("status", None)
    if field is not None:
        args["status"] = field
    else:
        args["status"] = RegistryStatus.UNKNOWN_STATUS

    field = data.get("hostname", None)
    if field is not None:
        args["hostname"] = field
    else:
        args["hostname"] = None

    field = data.get("region", None)
    if field is not None:
        args["region"] = field
    else:
        args["region"] = None

    field = data.get("created_at", None)
    if field is not None:
        args["created_at"] = parser.isoparse(field) if isinstance(field, str) else field
    else:
        args["created_at"] = None

    field = data.get("updated_at", None)
    if field is not None:
        args["updated_at"] = parser.isoparse(field) if isinstance(field, str) else field
    else:
        args["updated_at"] = None

    field = data.get("default_kms_key_id", None)
    if field is not None:
        args["default_kms_key_id"] = field
    else:
        args["default_kms_key_id"] = None

    field = data.get("srn", None)
    if field is not None:
        args["srn"] = field
    else:
        args["srn"] = None

    field = data.get("project_id", None)
    if field is not None:
        args["project_id"] = field
    else:
        args["project_id"] = None

    field = data.get("organization_id", None)
    if field is not None:
        args["organization_id"] = field
    else:
        args["organization_id"] = None

    field = data.get("size", None)
    if field is not None:
        args["size"] = field
    else:
        args["size"] = 0

    return Registry(**args)


def unmarshal_Repository(data: Any) -> Repository:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'Repository' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("id", None)
    if field is not None:
        args["id"] = field
    else:
        args["id"] = None

    field = data.get("name", None)
    if field is not None:
        args["name"] = field
    else:
        args["name"] = None

    field = data.get("namespace_id", None)
    if field is not None:
        args["namespace_id"] = field
    else:
        args["namespace_id"] = None

    field = data.get("status", None)
    if field is not None:
        args["status"] = field
    else:
        args["status"] = RepositoryStatus.UNKNOWN_STATUS

    field = data.get("size", None)
    if field is not None:
        args["size"] = field
    else:
        args["size"] = 0

    field = data.get("region", None)
    if field is not None:
        args["region"] = field
    else:
        args["region"] = None

    field = data.get("srn", None)
    if field is not None:
        args["srn"] = field
    else:
        args["srn"] = None

    field = data.get("created_at", None)
    if field is not None:
        args["created_at"] = parser.isoparse(field) if isinstance(field, str) else field
    else:
        args["created_at"] = None

    field = data.get("updated_at", None)
    if field is not None:
        args["updated_at"] = parser.isoparse(field) if isinstance(field, str) else field
    else:
        args["updated_at"] = None

    return Repository(**args)


def unmarshal_ListArtifactsResponse(data: Any) -> ListArtifactsResponse:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'ListArtifactsResponse' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("artifacts", None)
    if field is not None:
        args["artifacts"] = (
            [unmarshal_Artifact(v) for v in field] if field is not None else None
        )
    else:
        args["artifacts"] = []

    field = data.get("total_count", None)
    if field is not None:
        args["total_count"] = field
    else:
        args["total_count"] = 0

    return ListArtifactsResponse(**args)


def unmarshal_ListNamespacesResponse(data: Any) -> ListNamespacesResponse:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'ListNamespacesResponse' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("namespaces", None)
    if field is not None:
        args["namespaces"] = (
            [unmarshal_Namespace(v) for v in field] if field is not None else None
        )
    else:
        args["namespaces"] = []

    field = data.get("total_count", None)
    if field is not None:
        args["total_count"] = field
    else:
        args["total_count"] = 0

    return ListNamespacesResponse(**args)


def unmarshal_ListRegistriesResponse(data: Any) -> ListRegistriesResponse:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'ListRegistriesResponse' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("registries", None)
    if field is not None:
        args["registries"] = (
            [unmarshal_Registry(v) for v in field] if field is not None else None
        )
    else:
        args["registries"] = []

    field = data.get("total_count", None)
    if field is not None:
        args["total_count"] = field
    else:
        args["total_count"] = 0

    return ListRegistriesResponse(**args)


def unmarshal_ListRepositoriesResponse(data: Any) -> ListRepositoriesResponse:
    if not isinstance(data, dict):
        raise TypeError(
            "Unmarshalling the type 'ListRepositoriesResponse' failed as data isn't a dictionary."
        )

    args: dict[str, Any] = {}

    field = data.get("repositories", None)
    if field is not None:
        args["repositories"] = (
            [unmarshal_Repository(v) for v in field] if field is not None else None
        )
    else:
        args["repositories"] = []

    field = data.get("total_count", None)
    if field is not None:
        args["total_count"] = field
    else:
        args["total_count"] = 0

    return ListRepositoriesResponse(**args)


def marshal_CreateArtifactTagRequest(
    request: CreateArtifactTagRequest,
    defaults: ProfileDefaults,
) -> dict[str, Any]:
    output: dict[str, Any] = {}

    if request.name is not None:
        output["name"] = request.name

    return output


def marshal_CreateNamespaceRequest(
    request: CreateNamespaceRequest,
    defaults: ProfileDefaults,
) -> dict[str, Any]:
    output: dict[str, Any] = {}

    if request.name is not None:
        output["name"] = request.name

    if request.registry_id is not None:
        output["registry_id"] = request.registry_id

    if request.description is not None:
        output["description"] = request.description

    if request.kms_key_id is not None:
        output["kms_key_id"] = request.kms_key_id

    return output


def marshal_CreateRegistryRequest(
    request: CreateRegistryRequest,
    defaults: ProfileDefaults,
) -> dict[str, Any]:
    output: dict[str, Any] = {}

    if request.name is not None:
        output["name"] = request.name

    if request.description is not None:
        output["description"] = request.description

    if request.project_id is not None:
        output["project_id"] = request.project_id
    else:
        output["project_id"] = defaults.default_project_id

    if request.default_kms_key_id is not None:
        output["default_kms_key_id"] = request.default_kms_key_id

    return output


def marshal_UpdateNamespaceRequest(
    request: UpdateNamespaceRequest,
    defaults: ProfileDefaults,
) -> dict[str, Any]:
    output: dict[str, Any] = {}

    if request.description is not None:
        output["description"] = request.description

    if request.kms_key_id is not None:
        output["kms_key_id"] = request.kms_key_id

    return output


def marshal_UpdateRegistryRequest(
    request: UpdateRegistryRequest,
    defaults: ProfileDefaults,
) -> dict[str, Any]:
    output: dict[str, Any] = {}

    if request.description is not None:
        output["description"] = request.description

    if request.default_kms_key_id is not None:
        output["default_kms_key_id"] = request.default_kms_key_id

    return output
