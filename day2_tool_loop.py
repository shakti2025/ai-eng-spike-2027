import json
from pydantic import BaseModel, Field
from gemini_client import create_interaction_with_fallback


class StudyPlanRequest(BaseModel):
    hours_per_week: int = Field(gt=0, le=60)
    weeks: int = Field(gt=0, le=52)


def calculate_total_hours(req: StudyPlanRequest) -> dict:
    total = req.hours_per_week * req.weeks
    return {"total_hours": total, "equivalent_workweeks": round(total / 40, 1)}


def main() -> None:
    req = StudyPlanRequest(hours_per_week=14, weeks=27)
    calc_result = calculate_total_hours(req)

    prompt = (
        "You are a technical program adviser. Summarize this 27-week AI Engineering "
        f"commitment in 3 concise bullets using these exact numbers: {json.dumps(calc_result)}."
    )
    interaction = create_interaction_with_fallback(input_text=prompt)
    print(interaction.output_text)


if __name__ == "__main__":
    main()
