# import tablib
# from django.contrib import messages
# from django.shortcuts import redirect
# from django.shortcuts import render
# from openpyxl import load_workbook

# from course_management.utils.resources import CourseSemesterMappingResource
# from curriculum_management.utils.resources import (
#     CurriculumCategoryCreditDistributionResource,
# )
# from curriculum_management.utils.resources import CurriculumResource
# from curriculum_management.utils.resources import (
#     SemesterCurriculumCategoryCreditDistributionResource,
# )

# RESOURCE_SHEET_MAP = {
#     "curriculum": CurriculumResource,
#     "category_distribution": CurriculumCategoryCreditDistributionResource,
#     "semester_distribution": SemesterCurriculumCategoryCreditDistributionResource,
#     "course_mapping": CourseSemesterMappingResource,
# }


# def bulk_upload_excel_view(request):
#     if request.method == "POST":
#         file = request.FILES.get("file")

#         if not file:
#             messages.error(request, "Please upload an Excel file.")
#             return redirect("bulk_upload_excel")

#         try:
#             wb = load_workbook(file)
#         except Exception as e:
#             messages.error(request, f"Invalid Excel file: {e}")
#             return redirect("bulk_upload_excel")

#         import_results = []
#         for sheet_name, resource_cls in RESOURCE_SHEET_MAP.items():
#             if sheet_name not in wb.sheetnames:
#                 import_results.append(f"❌ Sheet '{sheet_name}' not found, skipped.")
#                 continue

#             ws = wb[sheet_name]
#             data = list(ws.values)
#             if not data or len(data) < 2:
#                 import_results.append(
#                     f"⚠️ Sheet '{sheet_name}' is empty or missing headers."
#                 )
#                 continue

#             headers = data[0]

#             records = data[1:]
#             dataset = tablib.Dataset(*records, headers=headers)

#             resource = resource_cls()
#             result = resource.import_data(dataset, dry_run=True)

#             if result.has_errors():
#                 errors = [
#                     f"Row {err[0]}: {err[1][0].error}" for err in result.row_errors()
#                 ]
#                 import_results.append(
#                     f"❌ Errors in '{sheet_name}': " + "; ".join(errors)
#                 )
#                 continue

#             resource.import_data(dataset, dry_run=False)
#             import_results.append(
#                 f"✅ Imported {len(records)} rows into '{sheet_name}'."
#             )

#         for msg in import_results:
#             if msg.startswith("✅"):
#                 messages.success(request, msg)
#             else:
#                 messages.error(request, msg)

#         return redirect("bulk_upload_excel")

#     return render(request, "curriculum/bulk_upload_excel.html")
import tablib
from django.contrib import messages
from django.shortcuts import redirect, render
from openpyxl import load_workbook
from django.db import transaction

from course_management.utils.resources import CourseSemesterMappingResource
from curriculum_management.utils.resources import (
    CurriculumCategoryCreditDistributionResource,
    CurriculumResource,
    SemesterCurriculumCategoryCreditDistributionResource,
)

RESOURCE_SHEET_MAP = {
    "curriculum": CurriculumResource,
    "category_distribution": CurriculumCategoryCreditDistributionResource,
    "semester_distribution": SemesterCurriculumCategoryCreditDistributionResource,
    "course_mapping": CourseSemesterMappingResource,
}


def bulk_upload_excel_view(request):
    if request.method == "POST":
        file = request.FILES.get("file")

        if not file:
            messages.error(request, "Please upload an Excel file.")
            return redirect("bulk_upload_excel")

        try:
            wb = load_workbook(file)
        except Exception as e:
            messages.error(request, f"Invalid Excel file: {e}")
            return redirect("bulk_upload_excel")

        import_results = []

        try:
            with transaction.atomic():
                for sheet_name, resource_cls in RESOURCE_SHEET_MAP.items():
                    if sheet_name not in wb.sheetnames:
                        import_results.append(
                            f"❌ Sheet '{sheet_name}' not found, skipped."
                        )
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
                    # Dry run first
                    result = resource.import_data(
                        dataset, dry_run=True, use_transactions=True
                    )

                    if result.has_errors():
                        errors = [
                            f"Row {err[0]}: {err[1][0].error}"
                            for err in result.row_errors()
                        ]
                        raise Exception(
                            f"❌ Errors in '{sheet_name}': " + "; ".join(errors)
                        )

                    # Actual import
                    resource.import_data(dataset, dry_run=False, use_transactions=True)
                    import_results.append(
                        f"✅ Imported {len(records)} rows into '{sheet_name}'."
                    )

        except Exception as e:
            # Rollback happens automatically
            import_results.append(str(e))

        # Show messages
        for msg in import_results:
            if msg.startswith("✅"):
                messages.success(request, msg)
            else:
                messages.error(request, msg)

        return redirect("bulk_upload_excel")

    return render(request, "curriculum/bulk_upload_excel.html")
