import tablib
from django.contrib import messages
from django.shortcuts import redirect, render
from openpyxl import load_workbook

from classroom_management.utils.resources.resource import (
    BuildingResource,
    FacilityResource,
    ClassroomResource,
    ClassroomFacilitiesResource,
)

RESOURCE_SHEET_MAP = {
    "building": BuildingResource,
    "facility": FacilityResource,
    "classroom": ClassroomResource,
    "classroom_facilities": ClassroomFacilitiesResource,
}


def bulk_upload_classroom_excel_view(request):
    if request.method == "POST":
        file = request.FILES.get("file")

        if not file:
            messages.error(request, "Please upload an Excel file.")
            return redirect("bulk_upload_classroom_excel")

        try:
            wb = load_workbook(file)
        except Exception as e:
            messages.error(request, f"Invalid Excel file: {e}")
            return redirect("bulk_upload_classroom_excel")

        import_results = []
        for sheet_name, resource_cls in RESOURCE_SHEET_MAP.items():
            if sheet_name not in wb.sheetnames:
                import_results.append(f"❌ Sheet '{sheet_name}' not found, skipped.")
                continue

            ws = wb[sheet_name]
            data = list(ws.values)
            if not data or len(data) < 2:
                import_results.append(
                    f"⚠️ Sheet '{sheet_name}' is empty or missing headers."
                )
                continue

            headers = data[0]
            records = data[1:]
            dataset = tablib.Dataset(*records, headers=headers)

            resource = resource_cls()
            result = resource.import_data(dataset, dry_run=True)

            if result.has_errors():
                errors = [
                    f"Row {err[0]}: {err[1][0].error}" for err in result.row_errors()
                ]
                import_results.append(
                    f"❌ Errors in '{sheet_name}': " + "; ".join(errors)
                )
                continue

            resource.import_data(dataset, dry_run=False)
            import_results.append(
                f"✅ Imported {len(records)} rows into '{sheet_name}'."
            )

        for msg in import_results:
            if msg.startswith("✅"):
                messages.success(request, msg)
            else:
                messages.error(request, msg)

        return redirect("bulk_upload_classroom_excel")

    return render(request, "classroom/bulk_upload_excel.html")
