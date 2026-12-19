
import csv

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from analysis.models import DatasetRecord


class Command(BaseCommand):
    help = "Import the student lifestyle dataset into the database"

    def handle(self, *args, **options):

        file_path = (
            settings.BASE_DIR
            / "data"
            / "raw"
            / "student_lifestyle_dataset.csv"
        )

        if not file_path.exists():
            raise CommandError(
                f"Dataset file not found: {file_path}"
            )

        required_columns = [
            "Student_ID",
            "Study_Hours_Per_Day",
            "Sleep_Hours_Per_Day",
            "Physical_Activity_Hours_Per_Day",
            "Social_Hours_Per_Day",
            "Extracurricular_Hours_Per_Day",
            "GPA",
            "Stress_Level",
        ]

        created_count = 0
        updated_count = 0

        try:
            with open(
                file_path,
                "r",
                encoding="utf-8-sig",
                newline=""
            ) as csv_file:

                reader = csv.DictReader(csv_file)

                if not reader.fieldnames:
                    raise CommandError("CSV file is empty.")

                missing_columns = [
                    column
                    for column in required_columns
                    if column not in reader.fieldnames
                ]

                if missing_columns:
                    raise CommandError(
                        f"Missing CSV columns: {missing_columns}"
                    )

                with transaction.atomic():

                    for row in reader:

                        student_id = row["Student_ID"].strip()

                        if not student_id:
                            raise CommandError(
                                "A record has an empty Student_ID."
                            )

                        record, created = (
                            DatasetRecord.objects.update_or_create(
                                student_id=student_id,
                                defaults={
                                    "study_hours": float(
                                        row["Study_Hours_Per_Day"]
                                    ),
                                    "sleep_hours": float(
                                        row["Sleep_Hours_Per_Day"]
                                    ),
                                    "physical_activity_hours": float(
                                        row["Physical_Activity_Hours_Per_Day"]
                                    ),
                                    "social_hours": float(
                                        row["Social_Hours_Per_Day"]
                                    ),
                                    "extracurricular_hours": float(
                                        row["Extracurricular_Hours_Per_Day"]
                                    ),
                                    "gpa": float(row["GPA"]),
                                    "stress_level": row["Stress_Level"].strip(),
                                },
                            )
                        )

                        if created:
                            created_count += 1
                        else:
                            updated_count += 1

        except (ValueError, KeyError, csv.Error) as error:
            raise CommandError(
                f"Could not import the dataset: {error}"
            )

        self.stdout.write(
            self.style.SUCCESS(
                "Dataset import completed successfully!"
            )
        )

        self.stdout.write(f"New records created: {created_count}")
        self.stdout.write(f"Existing records updated: {updated_count}")
        self.stdout.write(
            f"Total records in database: {DatasetRecord.objects.count()}"
        )
