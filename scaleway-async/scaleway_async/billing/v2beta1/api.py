# This file was automatically generated. DO NOT EDIT.
# If you have any remark or suggestion do not hesitate to open an issue.

from datetime import datetime
from typing import Optional

from scaleway_core.api import API
from scaleway_core.bridge import (
    ScwFile,
    unmarshal_ScwFile,
)
from scaleway_core.utils import (
    OneOfPossibility,
    resolve_one_of,
    validate_path_param,
    fetch_all_pages_async,
)
from .types import (
    DownloadInvoiceRequestFileType,
    ExportInvoicesRequestFileType,
    ExportInvoicesRequestOrderBy,
    InvoiceType,
    ListChargesRequestOrderBy,
    ListConsumptionsRequestOrderBy,
    ListDiscountsRequestOrderBy,
    ListInvoicesRequestOrderBy,
    ListTaxesRequestOrderBy,
    Discount,
    DiscountLine,
    Invoice,
    InvoiceLine,
    ListChargesResponse,
    ListConsumptionsResponse,
    ListConsumptionsResponseConsumption,
    ListDiscountLinesResponse,
    ListDiscountsResponse,
    ListInvoiceLinesResponse,
    ListInvoicesResponse,
    ListTaxesResponse,
    ListTaxesResponseTax,
)
from .marshalling import (
    unmarshal_Discount,
    unmarshal_Invoice,
    unmarshal_ListChargesResponse,
    unmarshal_ListConsumptionsResponse,
    unmarshal_ListDiscountLinesResponse,
    unmarshal_ListDiscountsResponse,
    unmarshal_ListInvoiceLinesResponse,
    unmarshal_ListInvoicesResponse,
    unmarshal_ListTaxesResponse,
)


class BillingV2Beta1API(API):
    """
    This API allows you to manage and query your Scaleway billing and consumption.
    """

    async def list_consumptions(
        self,
        *,
        order_by: Optional[ListConsumptionsRequestOrderBy] = None,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
        organization_id: Optional[str] = None,
        project_id: Optional[str] = None,
        category_name: Optional[str] = None,
        billing_period: Optional[str] = None,
    ) -> ListConsumptionsResponse:
        """
        Get monthly consumption.
        Consumption allows you to retrieve your past or current consumption cost, by project or category.
        :param order_by: Order consumptions list in the response by their update date.
        :param page: Positive integer to choose the page to return.
        :param page_size: Positive integer lower or equal to 100 to select the number of items to return.
        :param organization_id: Filter by Organization ID.
        One-Of ('project_identifier'): at most one of 'organization_id', 'project_id' could be set.
        :param project_id: Filter by Project ID.
        One-Of ('project_identifier'): at most one of 'organization_id', 'project_id' could be set.
        :param category_name: Filter by name of a Category as they are shown in the invoice (Compute, Network, Observability).
        :param billing_period: Filter by the billing period in the YYYY-MM format. If it is empty the current billing period will be used as default.
        :return: :class:`ListConsumptionsResponse <ListConsumptionsResponse>`

        Usage:
        ::

            result = await api.list_consumptions()
        """

        res = self._request(
            "GET",
            "/billing/v2beta1/consumptions",
            params={
                "billing_period": billing_period,
                "category_name": category_name,
                "order_by": order_by,
                "page": page,
                "page_size": page_size or self.client.default_page_size,
                **resolve_one_of(
                    [
                        OneOfPossibility("organization_id", organization_id),
                        OneOfPossibility("project_id", project_id),
                    ]
                ),
            },
        )

        self._throw_on_error(res)
        return unmarshal_ListConsumptionsResponse(res.json())

    async def list_consumptions_all(
        self,
        *,
        order_by: Optional[ListConsumptionsRequestOrderBy] = None,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
        organization_id: Optional[str] = None,
        project_id: Optional[str] = None,
        category_name: Optional[str] = None,
        billing_period: Optional[str] = None,
    ) -> list[ListConsumptionsResponseConsumption]:
        """
        Get monthly consumption.
        Consumption allows you to retrieve your past or current consumption cost, by project or category.
        :param order_by: Order consumptions list in the response by their update date.
        :param page: Positive integer to choose the page to return.
        :param page_size: Positive integer lower or equal to 100 to select the number of items to return.
        :param organization_id: Filter by Organization ID.
        One-Of ('project_identifier'): at most one of 'organization_id', 'project_id' could be set.
        :param project_id: Filter by Project ID.
        One-Of ('project_identifier'): at most one of 'organization_id', 'project_id' could be set.
        :param category_name: Filter by name of a Category as they are shown in the invoice (Compute, Network, Observability).
        :param billing_period: Filter by the billing period in the YYYY-MM format. If it is empty the current billing period will be used as default.
        :return: :class:`list[ListConsumptionsResponseConsumption] <list[ListConsumptionsResponseConsumption]>`

        Usage:
        ::

            result = await api.list_consumptions_all()
        """

        return await fetch_all_pages_async(
            type=ListConsumptionsResponse,
            key="consumptions",
            fetcher=self.list_consumptions,
            args={
                "order_by": order_by,
                "page": page,
                "page_size": page_size,
                "category_name": category_name,
                "billing_period": billing_period,
                "organization_id": organization_id,
                "project_id": project_id,
            },
        )

    async def list_taxes(
        self,
        *,
        order_by: Optional[ListTaxesRequestOrderBy] = None,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
        organization_id: Optional[str] = None,
        billing_period: Optional[str] = None,
    ) -> ListTaxesResponse:
        """
        Get monthly consumption taxes.
        Consumption Tax allows you to retrieve your past or current tax charges, by project or category.
        :param order_by: Order consumed taxes list in the response by their update date.
        :param page: Page number.
        :param page_size: Positive integer lower or equal to 100 to select the number of items to return.
        :param organization_id: Filter by Organization ID.
        :param billing_period: Filter by the billing period in the YYYY-MM format. If it is empty the current billing period will be used as default.
        :return: :class:`ListTaxesResponse <ListTaxesResponse>`

        Usage:
        ::

            result = await api.list_taxes()
        """

        res = self._request(
            "GET",
            "/billing/v2beta1/taxes",
            params={
                "billing_period": billing_period,
                "order_by": order_by,
                "organization_id": organization_id
                or self.client.default_organization_id,
                "page": page,
                "page_size": page_size or self.client.default_page_size,
            },
        )

        self._throw_on_error(res)
        return unmarshal_ListTaxesResponse(res.json())

    async def list_taxes_all(
        self,
        *,
        order_by: Optional[ListTaxesRequestOrderBy] = None,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
        organization_id: Optional[str] = None,
        billing_period: Optional[str] = None,
    ) -> list[ListTaxesResponseTax]:
        """
        Get monthly consumption taxes.
        Consumption Tax allows you to retrieve your past or current tax charges, by project or category.
        :param order_by: Order consumed taxes list in the response by their update date.
        :param page: Page number.
        :param page_size: Positive integer lower or equal to 100 to select the number of items to return.
        :param organization_id: Filter by Organization ID.
        :param billing_period: Filter by the billing period in the YYYY-MM format. If it is empty the current billing period will be used as default.
        :return: :class:`list[ListTaxesResponseTax] <list[ListTaxesResponseTax]>`

        Usage:
        ::

            result = await api.list_taxes_all()
        """

        return await fetch_all_pages_async(
            type=ListTaxesResponse,
            key="taxes",
            fetcher=self.list_taxes,
            args={
                "order_by": order_by,
                "page": page,
                "page_size": page_size,
                "organization_id": organization_id,
                "billing_period": billing_period,
            },
        )

    async def list_invoices(
        self,
        *,
        organization_id: Optional[str] = None,
        billing_period_start_after: Optional[datetime] = None,
        billing_period_start_before: Optional[datetime] = None,
        invoice_type: Optional[InvoiceType] = None,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
        order_by: Optional[ListInvoicesRequestOrderBy] = None,
    ) -> ListInvoicesResponse:
        """
        List invoices.
        List all your invoices, filtering by `start_date` and `invoice_type`. Each invoice has its own ID.
        :param organization_id: Organization ID. If specified, only invoices from this Organization will be returned.
        :param billing_period_start_after: Return only invoice with start date greater than the first day of the month of billing_period_start.
        :param billing_period_start_before: Return only invoice with start date less than the last day of the month of billing_period_start.
        :param invoice_type: Invoice type. It can either be `periodic`, `purchase` or `credit_note`.
        :param page: Page number.
        :param page_size: Positive integer lower or equal to 100 to select the number of items to return.
        :param order_by: How invoices are ordered in the response.
        :return: :class:`ListInvoicesResponse <ListInvoicesResponse>`

        Usage:
        ::

            result = await api.list_invoices()
        """

        res = self._request(
            "GET",
            "/billing/v2beta1/invoices",
            params={
                "billing_period_start_after": billing_period_start_after,
                "billing_period_start_before": billing_period_start_before,
                "invoice_type": invoice_type,
                "order_by": order_by,
                "organization_id": organization_id
                or self.client.default_organization_id,
                "page": page,
                "page_size": page_size or self.client.default_page_size,
            },
        )

        self._throw_on_error(res)
        return unmarshal_ListInvoicesResponse(res.json())

    async def list_invoices_all(
        self,
        *,
        organization_id: Optional[str] = None,
        billing_period_start_after: Optional[datetime] = None,
        billing_period_start_before: Optional[datetime] = None,
        invoice_type: Optional[InvoiceType] = None,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
        order_by: Optional[ListInvoicesRequestOrderBy] = None,
    ) -> list[Invoice]:
        """
        List invoices.
        List all your invoices, filtering by `start_date` and `invoice_type`. Each invoice has its own ID.
        :param organization_id: Organization ID. If specified, only invoices from this Organization will be returned.
        :param billing_period_start_after: Return only invoice with start date greater than the first day of the month of billing_period_start.
        :param billing_period_start_before: Return only invoice with start date less than the last day of the month of billing_period_start.
        :param invoice_type: Invoice type. It can either be `periodic`, `purchase` or `credit_note`.
        :param page: Page number.
        :param page_size: Positive integer lower or equal to 100 to select the number of items to return.
        :param order_by: How invoices are ordered in the response.
        :return: :class:`list[Invoice] <list[Invoice]>`

        Usage:
        ::

            result = await api.list_invoices_all()
        """

        return await fetch_all_pages_async(
            type=ListInvoicesResponse,
            key="invoices",
            fetcher=self.list_invoices,
            args={
                "organization_id": organization_id,
                "billing_period_start_after": billing_period_start_after,
                "billing_period_start_before": billing_period_start_before,
                "invoice_type": invoice_type,
                "page": page,
                "page_size": page_size,
                "order_by": order_by,
            },
        )

    async def export_invoices(
        self,
        *,
        organization_id: Optional[str] = None,
        billing_period_start_after: Optional[datetime] = None,
        billing_period_start_before: Optional[datetime] = None,
        invoice_type: Optional[InvoiceType] = None,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
        order_by: Optional[ExportInvoicesRequestOrderBy] = None,
        file_type: Optional[ExportInvoicesRequestFileType] = None,
    ) -> ScwFile:
        """
        Export invoices.
        Export invoices in a CSV file.
        :param organization_id: Organization ID. If specified, only invoices from this Organization will be returned.
        :param billing_period_start_after: Return only invoice with start date greater than billing_period_start.
        :param billing_period_start_before: Return only invoice with start date less than billing_period_start.
        :param invoice_type: Invoice type. It can either be `periodic`, `purchase` or `credit_note`.
        :param page: Page number.
        :param page_size: Positive integer lower or equal to 100 to select the number of items to return.
        :param order_by: How invoices are ordered in the response.
        :param file_type: File format for exporting the invoice list.
        :return: :class:`ScwFile <ScwFile>`

        Usage:
        ::

            result = await api.export_invoices()
        """

        res = self._request(
            "GET",
            "/billing/v2beta1/export-invoices",
            params={
                "billing_period_start_after": billing_period_start_after,
                "billing_period_start_before": billing_period_start_before,
                "file_type": file_type,
                "invoice_type": invoice_type,
                "order_by": order_by,
                "organization_id": organization_id
                or self.client.default_organization_id,
                "page": page,
                "page_size": page_size or self.client.default_page_size,
            },
        )

        self._throw_on_error(res)
        return unmarshal_ScwFile(res.json())

    async def get_invoice(
        self,
        *,
        invoice_id: str,
    ) -> Invoice:
        """
        Get an invoice.
        Get a specific invoice, specified by its ID.
        :param invoice_id: Invoice ID.
        :return: :class:`Invoice <Invoice>`

        Usage:
        ::

            result = await api.get_invoice(
                invoice_id="example",
            )
        """

        param_invoice_id = validate_path_param("invoice_id", invoice_id)

        res = self._request(
            "GET",
            f"/billing/v2beta1/invoices/{param_invoice_id}",
        )

        self._throw_on_error(res)
        return unmarshal_Invoice(res.json())

    async def download_invoice(
        self,
        *,
        invoice_id: str,
        file_type: Optional[DownloadInvoiceRequestFileType] = None,
    ) -> ScwFile:
        """
        Download an invoice.
        Download a specific invoice, specified by its ID.
        :param invoice_id: Invoice ID.
        :param file_type: File type. PDF by default.
        :return: :class:`ScwFile <ScwFile>`

        Usage:
        ::

            result = await api.download_invoice(
                invoice_id="example",
            )
        """

        param_invoice_id = validate_path_param("invoice_id", invoice_id)

        res = self._request(
            "GET",
            f"/billing/v2beta1/invoices/{param_invoice_id}/download",
            params={
                "file_type": file_type,
            },
        )

        self._throw_on_error(res)
        return unmarshal_ScwFile(res.json())

    async def list_discounts(
        self,
        *,
        order_by: Optional[ListDiscountsRequestOrderBy] = None,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
        organization_id: Optional[str] = None,
    ) -> ListDiscountsResponse:
        """
        List discounts.
        List all discounts for your Organization and usable categories, products, offers, references, regions and zones where the discount can be applied. As a reseller:
        - If you do not specify an `organization_id` you will list the discounts applied to your own Organization and your customers
        - If you indicate your `organization_id` you will list only the discounts applied to your Organization
        - If you indicate `the organization_id` of one of your customers, you will list the discounts applied to their Organization.
        :param order_by: Order discounts in the response by their description.
        :param page: Positive integer to choose the page to return.
        :param page_size: Positive integer lower or equal to 100 to select the number of items to return.
        :param organization_id: ID of the organization.
        :return: :class:`ListDiscountsResponse <ListDiscountsResponse>`

        Usage:
        ::

            result = await api.list_discounts()
        """

        res = self._request(
            "GET",
            "/billing/v2beta1/discounts",
            params={
                "order_by": order_by,
                "organization_id": organization_id
                or self.client.default_organization_id,
                "page": page,
                "page_size": page_size or self.client.default_page_size,
            },
        )

        self._throw_on_error(res)
        return unmarshal_ListDiscountsResponse(res.json())

    async def list_discounts_all(
        self,
        *,
        order_by: Optional[ListDiscountsRequestOrderBy] = None,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
        organization_id: Optional[str] = None,
    ) -> list[Discount]:
        """
        List discounts.
        List all discounts for your Organization and usable categories, products, offers, references, regions and zones where the discount can be applied. As a reseller:
        - If you do not specify an `organization_id` you will list the discounts applied to your own Organization and your customers
        - If you indicate your `organization_id` you will list only the discounts applied to your Organization
        - If you indicate `the organization_id` of one of your customers, you will list the discounts applied to their Organization.
        :param order_by: Order discounts in the response by their description.
        :param page: Positive integer to choose the page to return.
        :param page_size: Positive integer lower or equal to 100 to select the number of items to return.
        :param organization_id: ID of the organization.
        :return: :class:`list[Discount] <list[Discount]>`

        Usage:
        ::

            result = await api.list_discounts_all()
        """

        return await fetch_all_pages_async(
            type=ListDiscountsResponse,
            key="discounts",
            fetcher=self.list_discounts,
            args={
                "order_by": order_by,
                "page": page,
                "page_size": page_size,
                "organization_id": organization_id,
            },
        )

    async def redeem_coupon(
        self,
        *,
        code: str,
        organization_id: Optional[str] = None,
    ) -> Discount:
        """
        Redeem coupon.
        Redeem a coupon given the related code.
        :param code: The code of the coupon to redeem.
        :param organization_id: The Organization ID of the discount.
        :return: :class:`Discount <Discount>`

        Usage:
        ::

            result = await api.redeem_coupon(
                code="example",
            )
        """

        res = self._request(
            "POST",
            "/billing/v2beta1/redeem-coupon",
            params={
                "code": code,
                "organization_id": organization_id
                or self.client.default_organization_id,
            },
        )

        self._throw_on_error(res)
        return unmarshal_Discount(res.json())

    async def list_invoice_lines(
        self,
        *,
        invoice_id: str,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
    ) -> ListInvoiceLinesResponse:
        """
        List invoice lines.
        List all lines of a given invoice, specified by its ID.
        :param invoice_id: Invoice ID.
        :param page: Positive integer to choose the page to return.
        :param page_size: Positive integer lower or equal to 1000 to select the number of items to return.
        :return: :class:`ListInvoiceLinesResponse <ListInvoiceLinesResponse>`

        Usage:
        ::

            result = await api.list_invoice_lines(
                invoice_id="example",
            )
        """

        param_invoice_id = validate_path_param("invoice_id", invoice_id)

        res = self._request(
            "GET",
            f"/billing/v2beta1/invoices/{param_invoice_id}/lines",
            params={
                "page": page,
                "page_size": page_size or self.client.default_page_size,
            },
        )

        self._throw_on_error(res)
        return unmarshal_ListInvoiceLinesResponse(res.json())

    async def list_invoice_lines_all(
        self,
        *,
        invoice_id: str,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
    ) -> list[InvoiceLine]:
        """
        List invoice lines.
        List all lines of a given invoice, specified by its ID.
        :param invoice_id: Invoice ID.
        :param page: Positive integer to choose the page to return.
        :param page_size: Positive integer lower or equal to 1000 to select the number of items to return.
        :return: :class:`list[InvoiceLine] <list[InvoiceLine]>`

        Usage:
        ::

            result = await api.list_invoice_lines_all(
                invoice_id="example",
            )
        """

        return await fetch_all_pages_async(
            type=ListInvoiceLinesResponse,
            key="invoice_lines",
            fetcher=self.list_invoice_lines,
            args={
                "invoice_id": invoice_id,
                "page": page,
                "page_size": page_size,
            },
        )

    async def list_discount_lines(
        self,
        *,
        invoice_id: str,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
    ) -> ListDiscountLinesResponse:
        """
        List discount lines.
        List all discount lines of a given invoice, specified by its ID.
        :param invoice_id: Invoice ID.
        :param page: Positive integer to choose the page to return.
        :param page_size: Positive integer lower or equal to 1000 to select the number of items to return.
        :return: :class:`ListDiscountLinesResponse <ListDiscountLinesResponse>`

        Usage:
        ::

            result = await api.list_discount_lines(
                invoice_id="example",
            )
        """

        param_invoice_id = validate_path_param("invoice_id", invoice_id)

        res = self._request(
            "GET",
            f"/billing/v2beta1/invoices/{param_invoice_id}/discount-lines",
            params={
                "page": page,
                "page_size": page_size or self.client.default_page_size,
            },
        )

        self._throw_on_error(res)
        return unmarshal_ListDiscountLinesResponse(res.json())

    async def list_discount_lines_all(
        self,
        *,
        invoice_id: str,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
    ) -> list[DiscountLine]:
        """
        List discount lines.
        List all discount lines of a given invoice, specified by its ID.
        :param invoice_id: Invoice ID.
        :param page: Positive integer to choose the page to return.
        :param page_size: Positive integer lower or equal to 1000 to select the number of items to return.
        :return: :class:`list[DiscountLine] <list[DiscountLine]>`

        Usage:
        ::

            result = await api.list_discount_lines_all(
                invoice_id="example",
            )
        """

        return await fetch_all_pages_async(
            type=ListDiscountLinesResponse,
            key="discount_lines",
            fetcher=self.list_discount_lines,
            args={
                "invoice_id": invoice_id,
                "page": page,
                "page_size": page_size,
            },
        )


class BillingV2Beta1FinOpsAPI(API):
    """ """

    async def list_charges(
        self,
        *,
        order_by: Optional[ListChargesRequestOrderBy] = None,
        page_token: Optional[str] = None,
        page_size: Optional[int] = None,
        start_date_after: Optional[datetime] = None,
        end_date_before: Optional[datetime] = None,
        invoice_ids: Optional[list[str]] = None,
        organization_id: Optional[str] = None,
        project_ids: Optional[list[str]] = None,
        resource_ids: Optional[list[str]] = None,
        resource_names: Optional[list[str]] = None,
        skus: Optional[list[str]] = None,
        clamp_to_time_range: Optional[bool] = None,
    ) -> ListChargesResponse:
        """
        List charges.
        List charges for organizations or projects. You must specify at least `organization_ids` or `project_ids`.
        :param order_by: Sort order of charges in the response.
        :param page_token: Token returned by previous call to list next paginated charges, omitted for first page.
        :param page_size: Number of charges to return per page.
        :param start_date_after: Minimum start date of charges to filter for, defaults to the start of the billing period.
        :param end_date_before: Maximum end date of charges to filter for, defaults to the end of the billing period.
        :param invoice_ids: Invoice IDs to filter for, only charges from these invoices will be returned.
        :param organization_id: Organization ID to filter for, only charges for this organization will be returned.
        :param project_ids: Project IDs to filter for, only charges for these projects will be returned.
        :param resource_ids: Resource IDs to filter for, only charges for these resources will be returned.
        :param resource_names: Resource display names to filter for, only charges for these resources will be returned.
        :param skus: SKU IDs to filter for, only charges for these SKUs will be returned.
        :param clamp_to_time_range: Clamp charges to the requested time range.
        :return: :class:`ListChargesResponse <ListChargesResponse>`

        Usage:
        ::

            result = await api.list_charges()
        """

        res = self._request(
            "GET",
            "/billing/v2beta1/charges",
            params={
                "clamp_to_time_range": clamp_to_time_range,
                "end_date_before": end_date_before,
                "invoice_ids": invoice_ids,
                "order_by": order_by,
                "organization_id": organization_id
                or self.client.default_organization_id,
                "page_size": page_size or self.client.default_page_size,
                "page_token": page_token,
                "project_ids": project_ids,
                "resource_ids": resource_ids,
                "resource_names": resource_names,
                "skus": skus,
                "start_date_after": start_date_after,
            },
        )

        self._throw_on_error(res)
        return unmarshal_ListChargesResponse(res.json())
