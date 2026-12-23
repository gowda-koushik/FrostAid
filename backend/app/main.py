

from mangum import Mangum

from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from pydantic import BaseModel
from typing import Optional, Literal
from datetime import datetime, timezone

from backend.app.services.weather_service import get_weather
from backend.app.schemas import EmergencyRequest
from backend.app.priority_engine import calculate_priority
from backend.app.services.nlp_service import analyze_description
from backend.app.database import engine, Base, get_db
from backend.app import models

from ml.predict import predict_urgency
from ml.predict_resources import predict_resources

app = FastAPI(
    title="FrostAid API",
    description="Winter Emergency Intelligence & Response System",
    version="1.0.0"
)
Base.metadata.create_all(bind=engine)


class EmergencyResponseUpdate(BaseModel):

    response_status: Optional[
        Literal["Pending", "Under Review", "In Progress", "Resolved"]
    ] = None

    assigned_team: Optional[str] = None

    allocated_resources: Optional[dict[str, int]] = None

    response_notes: Optional[str] = None



@app.get("/")
def home():
    return {
        "message": "Welcome to FrostAid API",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "FrostAid Backend"
    }


@app.post("/requests")
def create_emergency_request(
    request: EmergencyRequest,
    db: Session = Depends(get_db)
):

    # 1. Fetch current weather
    weather = get_weather(
        request.latitude,
        request.longitude
    )

    temperature = weather.get("temperature")

    # 2. Calculate rule-based emergency priority
    priority_result = calculate_priority(
        request,
        temperature
    )

    # 3. Analyse emergency description using NLP
    nlp_result = analyze_description(
        request.description
    )

    # 4. Extract detected NLP categories
    detected_categories = [
        signal["category"]
        for signal in nlp_result["detected_signals"]
    ]

    # 5. Convert NLP signals into ML input features
    shelter_damage = int(
        "shelter_damage" in detected_categories
    )

    lack_of_blankets = int(
        "lack_of_blankets" in detected_categories
    )

    lack_of_heating = int(
        "lack_of_heating" in detected_categories
    )

    cold_exposure = int(
        "cold_exposure" in detected_categories
    )

    water_intrusion = int(
        "water_intrusion" in detected_categories
    )

    # 6. Predict required resources using ML
    resource_result = predict_resources(
        shelter_condition=request.shelter_condition,
        winter_protection=request.winter_protection,
        shelter_damage=shelter_damage,
        lack_of_blankets=lack_of_blankets,
        lack_of_heating=lack_of_heating,
        cold_exposure=cold_exposure,
        water_intrusion=water_intrusion
    )

    # 7. Handle unavailable weather for urgency ML
    ml_temperature = (
        temperature if temperature is not None else 10.0
    )

    # 8. Predict urgency using Machine Learning
    ml_result = predict_urgency(
        elderly_count=request.elderly_count,
        children_under_5=request.children_under_5,
        shelter_condition=request.shelter_condition,
        winter_protection=request.winter_protection,
        temperature=ml_temperature
    )
    # 9. Save emergency request to Supabase
    db_request = models.EmergencyRequestDB(
        area=request.area,
        latitude=request.latitude,
        longitude=request.longitude,

        household_size=request.household_size,
        elderly_count=request.elderly_count,
        children_under_5=request.children_under_5,

        shelter_condition=request.shelter_condition,
        winter_protection=request.winter_protection,
        description=request.description,

        temperature=temperature,

        priority_score=priority_result["score"],
        priority=priority_result["priority"],
        priority_reasons=priority_result["reasons"],

        predicted_urgency=ml_result["predicted_urgency"],
        ml_confidence=ml_result["confidence"],

        nlp_analysis=nlp_result,
        resource_recommendations=resource_result
    )

    db.add(db_request)
    db.commit()
    db.refresh(db_request)

    # 10. Return complete analysis
    return {
        "message": "Emergency request analysed successfully",
        "database_id": db_request.id,
        "request_data": request.model_dump(),
        "weather_information": weather,
        "priority_analysis": priority_result,
        "nlp_analysis": nlp_result,
        "ml_prediction": ml_result,
        "resource_recommendations": resource_result,
        "ml_temperature_used": ml_temperature,
        "ml_weather_fallback_used": temperature is None
    }




@app.get("/requests")
def get_emergency_requests(
    priority: str = None,
    area: str = None,
    db: Session = Depends(get_db)
):

    query = db.query(models.EmergencyRequestDB)

    # 1. Filter by priority
    if priority:
        query = query.filter(
            models.EmergencyRequestDB.priority == priority
        )

    # 2. Filter by area
    if area:
        query = query.filter(
            models.EmergencyRequestDB.area.ilike(f"%{area}%")
        )

    # 3. Retrieve filtered records
    requests = query.order_by(
        models.EmergencyRequestDB.created_at.desc()
    ).all()

    # 4. Return results
    return {
        "total_requests": len(requests),
        "filters_applied": {
            "priority": priority,
            "area": area
        },
                "emergency_requests": [

            {
                "id": item.id,
                "area": item.area,
                "latitude": item.latitude,
                "longitude": item.longitude,

                "household_size": item.household_size,
                "elderly_count": item.elderly_count,
                "children_under_5": item.children_under_5,

                "shelter_condition": item.shelter_condition,
                "winter_protection": item.winter_protection,

                "temperature": item.temperature,

                "priority_score": item.priority_score,
                "priority": item.priority,
                "priority_reasons": item.priority_reasons or [],

                "predicted_urgency": item.predicted_urgency,
                "ml_confidence": item.ml_confidence,

                "nlp_analysis": item.nlp_analysis or {},
                "resource_recommendations": item.resource_recommendations or {},

                "description": item.description,
                "created_at": item.created_at,

                # Response operations information
                "response_status": item.response_status,
                "assigned_team": item.assigned_team,
                "allocated_resources": item.allocated_resources or {},
                "response_notes": item.response_notes,
                "resolved_at": item.resolved_at,
                "updated_at": item.updated_at
            }

            for item in requests
        ]
    }



# ---------------------------------
# EMERGENCY RESPONSE MANAGEMENT
# ---------------------------------

@app.patch("/requests/{request_id}/response")
def update_emergency_response(
    request_id: int,
    response: EmergencyResponseUpdate,
    db: Session = Depends(get_db)
):

    # 1. Find emergency record
    emergency = db.query(
        models.EmergencyRequestDB
    ).filter(
        models.EmergencyRequestDB.id == request_id
    ).first()

    if not emergency:
        raise HTTPException(
            status_code=404,
            detail="Emergency request not found"
        )

    # 2. Extract only fields supplied by the user
    updates = response.model_dump(exclude_unset=True)

    # 3. Validate response status
    if (
        "response_status" in updates
        and updates["response_status"] is None
    ):
        raise HTTPException(
            status_code=400,
            detail="Response status cannot be empty"
        )

    # 4. Validate allocated resource quantities
    allocated = updates.get("allocated_resources")

    if allocated is not None:

        if any(
            quantity < 0
            for quantity in allocated.values()
        ):
            raise HTTPException(
                status_code=400,
                detail="Resource quantities cannot be negative"
            )

    # 5. Update supplied fields
    for field, value in updates.items():

        if field == "allocated_resources":
            value = value or {}

        setattr(emergency, field, value)

    # 6. Manage resolution timestamp
    if "response_status" in updates:

        if updates["response_status"] == "Resolved":

            if emergency.resolved_at is None:
                emergency.resolved_at = datetime.now(timezone.utc)

        else:
            emergency.resolved_at = None

    # 7. Update modification timestamp
    emergency.updated_at = datetime.now(timezone.utc)

    # 8. Save changes to database
    db.commit()
    db.refresh(emergency)

    # 9. Return updated response information
    return {
        "message": "Emergency response updated successfully",

        "emergency_id": emergency.id,
        "area": emergency.area,

        "response_status": emergency.response_status,
        "assigned_team": emergency.assigned_team,

        "allocated_resources": (
            emergency.allocated_resources or {}
        ),

        "response_notes": emergency.response_notes,

        "resolved_at": emergency.resolved_at,
        "updated_at": emergency.updated_at
    }




# ---------------------------------
# RESOURCE RECOMMENDATION BACKFILL
# ---------------------------------

@app.post("/requests/generate-missing-resources")
def generate_missing_resource_recommendations(
    db: Session = Depends(get_db)
):

    # 1. Find existing emergencies
    emergencies = db.query(
        models.EmergencyRequestDB
    ).all()

    updated_cases = []
    skipped_cases = []

    # 2. Process each emergency
    for emergency in emergencies:

        # Skip records that already have recommendations
        if emergency.resource_recommendations:
            skipped_cases.append(emergency.id)
            continue

        # 3. Analyse existing emergency description
        nlp_result = analyze_description(
            emergency.description or ""
        )

        detected_categories = [
            signal["category"]
            for signal in nlp_result["detected_signals"]
        ]

        # 4. Convert NLP signals into ML inputs
        shelter_damage = int(
            "shelter_damage" in detected_categories
        )

        lack_of_blankets = int(
            "lack_of_blankets" in detected_categories
        )

        lack_of_heating = int(
            "lack_of_heating" in detected_categories
        )

        cold_exposure = int(
            "cold_exposure" in detected_categories
        )

        water_intrusion = int(
            "water_intrusion" in detected_categories
        )

        # 5. Generate resource recommendations
        resource_result = predict_resources(
            shelter_condition=emergency.shelter_condition,
            winter_protection=emergency.winter_protection,
            shelter_damage=shelter_damage,
            lack_of_blankets=lack_of_blankets,
            lack_of_heating=lack_of_heating,
            cold_exposure=cold_exposure,
            water_intrusion=water_intrusion
        )

        # 6. Save recommendations and NLP analysis
        emergency.resource_recommendations = resource_result
        emergency.nlp_analysis = nlp_result

        updated_cases.append({
            "emergency_id": emergency.id,
            "area": emergency.area,
            "resource_recommendations": resource_result
        })

    # 7. Commit database changes
    if updated_cases:
        db.commit()

    # 8. Return processing summary
    return {
        "message": "Missing resource recommendations processed",
        "updated_count": len(updated_cases),
        "skipped_count": len(skipped_cases),
        "updated_cases": updated_cases,
        "skipped_emergency_ids": skipped_cases
    }


# AWS Lambda handler
handler = Mangum(app)