import json
from http import HTTPStatus

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Employee


@csrf_exempt
def add_employee(request):

    try:

        if request.method == 'POST':

            data = json.loads(request.body)

            emp_data = Employee.objects.create(
                name=data.get("name"),
                emp_id=data.get("emp_id"),
                email=data.get("email"),
                phone=data.get("phone"),
                address=data.get("address"),
                designation=data.get("designation"),
                emp_type=data.get("emp_type"),
                salary=data.get("salary")
            )

            return JsonResponse({
                "message": "Employee Added Successfully",
                "emp_id": emp_data.emp_id,
                "status": HTTPStatus.OK
            })

        else:

            return JsonResponse({
                "message": "Invalid Request",
                "status": HTTPStatus.BAD_REQUEST
            })

    except Exception as e:

        return JsonResponse({
            "error": str(e),
            "status": HTTPStatus.INTERNAL_SERVER_ERROR
        })


def get_employee_details(request):

    try:

        emp_data = Employee.objects.all().values()

        return JsonResponse({
            "data": list(emp_data),
            "status": HTTPStatus.OK
        })

    except Exception as e:

        return JsonResponse({
            "error": str(e),
            "status": HTTPStatus.INTERNAL_SERVER_ERROR
        })


def get_emp_by_id(request, emp_id):

    try:

        emp_data = Employee.objects.get(emp_id=emp_id)

        return JsonResponse({
            "name": emp_data.name,
            "emp_id": emp_data.emp_id,
            "email": emp_data.email,
            "phone": emp_data.phone,
            "address": emp_data.address,
            "designation": emp_data.designation,
            "emp_type": emp_data.emp_type,
            "salary": emp_data.salary
        })

    except Employee.DoesNotExist:

        return JsonResponse({
            "message": "Employee Not Found"
        })

    except Exception as e:

        return JsonResponse({
            "error": str(e)
        })


@csrf_exempt
def delete_by_id(request, emp_id):

    try:

        emp_data = Employee.objects.get(emp_id=emp_id)

        emp_data.delete()

        return JsonResponse({
            "message": "Employee Deleted Successfully"
        })

    except Employee.DoesNotExist:

        return JsonResponse({
            "message": "Employee Not Found"
        })

    except Exception as e:

        return JsonResponse({
            "error": str(e)
        })