
from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from .forms import PredictionForm
from .ml_model import predict_gpa
from .models import Prediction


@login_required
def predict_view(request):

    if request.method == "POST":

        form = PredictionForm(request.POST)

        if form.is_valid():

            data = form.cleaned_data

            input_values = [
                data["study_hours"],
                data["sleep_hours"],
                data["physical_activity_hours"],
                data["social_hours"],
                data["extracurricular_hours"],
            ]

            predicted_gpa = predict_gpa(input_values)

            warnings = []

            training_ranges = {
                "Study Hours": (5, 10),
                "Sleep Hours": (5, 10),
                "Physical Activity Hours": (0, 13),
                "Social Hours": (0, 6),
                "Extracurricular Hours": (0, 4),
            }

            for feature, value in zip(training_ranges.keys(), input_values):

                minimum, maximum = training_ranges[feature]

                if value < minimum or value > maximum:
                    warnings.append(
                        f"{feature} is outside the original training range "
                        f"({minimum}-{maximum} hours)."
                    )

            prediction_record = Prediction.objects.create(
                user=request.user,
                study_hours=data["study_hours"],
                sleep_hours=data["sleep_hours"],
                physical_activity_hours=data["physical_activity_hours"],
                social_hours=data["social_hours"],
                extracurricular_hours=data["extracurricular_hours"],
                predicted_gpa=predicted_gpa,
                model_version="Ridge Regression v1.0"
            )

            return render(
                request,
                "predictor/result.html",
                {
                    "prediction": prediction_record,
                    "warnings": warnings
                }
            )

    else:
        form = PredictionForm()

    return render(
        request,
        "predictor/predict.html",
        {
            "form": form
        }
    )


@login_required
def prediction_history(request):

    # Show only the logged-in user's predictions
    predictions = Prediction.objects.filter(
        user=request.user
    ).order_by("-created_at")

    # Search by model version
    search_query = request.GET.get("search", "").strip()

    if search_query:
        predictions = predictions.filter(
            model_version__icontains=search_query
        )

    # Filter by minimum GPA
    min_gpa = request.GET.get("min_gpa", "").strip()

    if min_gpa:
        try:
            predictions = predictions.filter(
                predicted_gpa__gte=float(min_gpa)
            )
        except ValueError:
            min_gpa = ""

    # Filter by maximum GPA
    max_gpa = request.GET.get("max_gpa", "").strip()

    if max_gpa:
        try:
            predictions = predictions.filter(
                predicted_gpa__lte=float(max_gpa)
            )
        except ValueError:
            max_gpa = ""

    # Filter by date
    selected_date = request.GET.get("date", "").strip()

    if selected_date:
        predictions = predictions.filter(
            created_at__date=selected_date
        )

    return render(
        request,
        "predictor/history.html",
        {
            "predictions": predictions,
            "search_query": search_query,
            "min_gpa": min_gpa,
            "max_gpa": max_gpa,
            "selected_date": selected_date,
        }
    )
