
from django.shortcuts import render
import plotly.express as px
import plotly.io as pio

from .models import DatasetRecord


def analysis_dashboard(request):

    selected_stress = request.GET.get("stress", "All")

    records = DatasetRecord.objects.all()

    if selected_stress != "All":
        records = records.filter(stress_level=selected_stress)

    chart_data = list(
        records.values(
            "student_id",
            "study_hours",
            "gpa",
            "stress_level"
        )
    )

    # Chart 1: Study Hours vs GPA
    fig1 = px.scatter(
        chart_data,
        x="study_hours",
        y="gpa",
        color="stress_level",
        hover_data=["student_id"],
        title="Relationship Between Daily Study Hours and GPA",
        labels={
            "study_hours": "Daily Study Hours",
            "gpa": "GPA",
            "stress_level": "Stress Level"
        }
    )

    fig1.update_layout(
        template="plotly_white",
        xaxis_title="Daily Study Hours",
        yaxis_title="GPA"
    )

    chart1_html = pio.to_html(
        fig1,
        full_html=False,
        include_plotlyjs="cdn"
    )

    # Chart 2: GPA Distribution by Stress Level
    fig2 = px.box(
        chart_data,
        x="stress_level",
        y="gpa",
        color="stress_level",
        points="all",
        hover_data=["student_id"],
        title="GPA Distribution Across Stress Levels",
        labels={
            "stress_level": "Stress Level",
            "gpa": "GPA"
        }
    )

    fig2.update_layout(
        template="plotly_white",
        xaxis_title="Stress Level",
        yaxis_title="GPA",
        showlegend=False
    )

    chart2_html = pio.to_html(
        fig2,
        full_html=False,
        include_plotlyjs=False
    )

    stress_options = [
        "All",
        "Low",
        "Moderate",
        "High"
    ]

    return render(
        request,
        "analysis/dashboard.html",
        {
            "chart1_html": chart1_html,
            "chart2_html": chart2_html,
            "stress_options": stress_options,
            "selected_stress": selected_stress,
            "total_records": len(chart_data)
        }
    )
