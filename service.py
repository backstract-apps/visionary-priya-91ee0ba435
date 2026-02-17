from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_meal_plans(request: Request, db: Session):

    query = db.query(models.MealPlans)

    meal_plans_all = query.all()
    meal_plans_all = (
        [new_data.to_dict() for new_data in meal_plans_all]
        if meal_plans_all
        else meal_plans_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plans_all": meal_plans_all},
    }
    return res


async def get_meal_plan_recipes_meal_plan_id(
    request: Request, db: Session, meal_plan_id: Union[int, float]
):

    query = db.query(models.MealPlanRecipes)
    query = query.filter(and_(models.MealPlanRecipes.meal_plan_id == meal_plan_id))

    meal_plan_recipes_one = query.first()

    meal_plan_recipes_one = (
        (
            meal_plan_recipes_one.to_dict()
            if hasattr(meal_plan_recipes_one, "to_dict")
            else vars(meal_plan_recipes_one)
        )
        if meal_plan_recipes_one
        else meal_plan_recipes_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plan_recipes_one": meal_plan_recipes_one},
    }
    return res


async def get_food_logs(request: Request, db: Session):

    query = db.query(models.FoodLogs)

    food_logs_all = query.all()
    food_logs_all = (
        [new_data.to_dict() for new_data in food_logs_all]
        if food_logs_all
        else food_logs_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_logs_all": food_logs_all},
    }
    return res


async def get_food_logs_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.FoodLogs)
    query = query.filter(and_(models.FoodLogs.id == id))

    food_logs_one = query.first()

    food_logs_one = (
        (
            food_logs_one.to_dict()
            if hasattr(food_logs_one, "to_dict")
            else vars(food_logs_one)
        )
        if food_logs_one
        else food_logs_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_logs_one": food_logs_one},
    }
    return res


async def get_meal_plan_recipes(request: Request, db: Session):

    query = db.query(models.MealPlanRecipes)

    meal_plan_recipes_all = query.all()
    meal_plan_recipes_all = (
        [new_data.to_dict() for new_data in meal_plan_recipes_all]
        if meal_plan_recipes_all
        else meal_plan_recipes_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plan_recipes_all": meal_plan_recipes_all},
    }
    return res


async def get_recipes(request: Request, db: Session):

    query = db.query(models.Recipes)

    recipes_all = query.all()
    recipes_all = (
        [new_data.to_dict() for new_data in recipes_all] if recipes_all else recipes_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_all": recipes_all},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_meal_plans_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.MealPlans)
    query = query.filter(and_(models.MealPlans.id == id))

    meal_plans_one = query.first()

    meal_plans_one = (
        (
            meal_plans_one.to_dict()
            if hasattr(meal_plans_one, "to_dict")
            else vars(meal_plans_one)
        )
        if meal_plans_one
        else meal_plans_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plans_one": meal_plans_one},
    }
    return res


async def put_food_logs_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutFoodLogsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    food_name: str = raw_data.food_name
    calories: Union[int, float] = raw_data.calories
    meal_type: str = raw_data.meal_type
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.FoodLogs)
    query = query.filter(and_(models.FoodLogs.id == id))
    food_logs_edited_record = query.first()

    if food_logs_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "calories": calories,
            "food_name": food_name,
            "meal_type": meal_type,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(food_logs_edited_record, key, value)

        db.commit()

        # db.refresh(food_logs_edited_record)

        food_logs_edited_record = (
            food_logs_edited_record.to_dict()
            if hasattr(food_logs_edited_record, "to_dict")
            else vars(food_logs_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_logs_edited_record": food_logs_edited_record},
    }
    return res


async def get_recipes_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Recipes)
    query = query.filter(and_(models.Recipes.id == id))

    recipes_one = query.first()

    recipes_one = (
        (
            recipes_one.to_dict()
            if hasattr(recipes_one, "to_dict")
            else vars(recipes_one)
        )
        if recipes_one
        else recipes_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_one": recipes_one},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_meal_plan_recipes(
    request: Request,
    db: Session,
    raw_data: schemas.PostMealPlanRecipes,
):
    meal_plan_id: Union[int, float] = raw_data.meal_plan_id
    recipe_id: Union[int, float] = raw_data.recipe_id
    day_of_week: Union[int, float] = raw_data.day_of_week
    meal_type: str = raw_data.meal_type

    record_to_be_added = {
        "meal_type": meal_type,
        "recipe_id": recipe_id,
        "day_of_week": day_of_week,
        "meal_plan_id": meal_plan_id,
    }
    new_meal_plan_recipes = models.MealPlanRecipes(**record_to_be_added)
    db.add(new_meal_plan_recipes)
    db.commit()
    # db.refresh(new_meal_plan_recipes)
    meal_plan_recipes_inserted_record = new_meal_plan_recipes.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "meal_plan_recipes_inserted_record": meal_plan_recipes_inserted_record
        },
    }
    return res


async def post_meal_plans(
    request: Request,
    db: Session,
    raw_data: schemas.PostMealPlans,
):
    user_id: Union[int, float] = raw_data.user_id
    plan_name: str = raw_data.plan_name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "plan_name": plan_name,
        "created_at_dt": created_at_dt,
    }
    new_meal_plans = models.MealPlans(**record_to_be_added)
    db.add(new_meal_plans)
    db.commit()
    # db.refresh(new_meal_plans)
    meal_plans_inserted_record = new_meal_plans.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plans_inserted_record": meal_plans_inserted_record},
    }
    return res


async def post_food_logs(
    request: Request,
    db: Session,
    raw_data: schemas.PostFoodLogs,
):
    user_id: Union[int, float] = raw_data.user_id
    food_name: str = raw_data.food_name
    calories: Union[int, float] = raw_data.calories
    meal_type: str = raw_data.meal_type
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "calories": calories,
        "food_name": food_name,
        "meal_type": meal_type,
        "created_at_dt": created_at_dt,
    }
    new_food_logs = models.FoodLogs(**record_to_be_added)
    db.add(new_food_logs)
    db.commit()
    # db.refresh(new_food_logs)
    food_logs_inserted_record = new_food_logs.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_logs_inserted_record": food_logs_inserted_record},
    }
    return res


async def post_recipes(
    request: Request,
    db: Session,
    raw_data: schemas.PostRecipes,
):
    user_id: Union[int, float] = raw_data.user_id
    title: str = raw_data.title
    calories: Union[int, float] = raw_data.calories
    is_public: Union[int, float] = raw_data.is_public
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "title": title,
        "user_id": user_id,
        "calories": calories,
        "is_public": is_public,
        "created_at_dt": created_at_dt,
    }
    new_recipes = models.Recipes(**record_to_be_added)
    db.add(new_recipes)
    db.commit()
    # db.refresh(new_recipes)
    recipes_inserted_record = new_recipes.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_inserted_record": recipes_inserted_record},
    }
    return res


async def put_meal_plan_recipes_meal_plan_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutMealPlanRecipesMealPlanId,
):
    meal_plan_id: Union[int, float] = raw_data.meal_plan_id
    recipe_id: Union[int, float] = raw_data.recipe_id
    day_of_week: Union[int, float] = raw_data.day_of_week
    meal_type: str = raw_data.meal_type

    query = db.query(models.MealPlanRecipes)
    query = query.filter(and_(models.MealPlanRecipes.meal_plan_id == meal_plan_id))
    meal_plan_recipes_edited_record = query.first()

    if meal_plan_recipes_edited_record:
        for key, value in {
            "meal_type": meal_type,
            "recipe_id": recipe_id,
            "day_of_week": day_of_week,
            "meal_plan_id": meal_plan_id,
        }.items():
            setattr(meal_plan_recipes_edited_record, key, value)

        db.commit()

        # db.refresh(meal_plan_recipes_edited_record)

        meal_plan_recipes_edited_record = (
            meal_plan_recipes_edited_record.to_dict()
            if hasattr(meal_plan_recipes_edited_record, "to_dict")
            else vars(meal_plan_recipes_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plan_recipes_edited_record": meal_plan_recipes_edited_record},
    }
    return res


async def put_meal_plans_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutMealPlansId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    plan_name: str = raw_data.plan_name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.MealPlans)
    query = query.filter(and_(models.MealPlans.id == id))
    meal_plans_edited_record = query.first()

    if meal_plans_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "plan_name": plan_name,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(meal_plans_edited_record, key, value)

        db.commit()

        # db.refresh(meal_plans_edited_record)

        meal_plans_edited_record = (
            meal_plans_edited_record.to_dict()
            if hasattr(meal_plans_edited_record, "to_dict")
            else vars(meal_plans_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plans_edited_record": meal_plans_edited_record},
    }
    return res


async def put_recipes_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutRecipesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    title: str = raw_data.title
    calories: Union[int, float] = raw_data.calories
    is_public: Union[int, float] = raw_data.is_public
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Recipes)
    query = query.filter(and_(models.Recipes.id == id))
    recipes_edited_record = query.first()

    if recipes_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "user_id": user_id,
            "calories": calories,
            "is_public": is_public,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(recipes_edited_record, key, value)

        db.commit()

        # db.refresh(recipes_edited_record)

        recipes_edited_record = (
            recipes_edited_record.to_dict()
            if hasattr(recipes_edited_record, "to_dict")
            else vars(recipes_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_edited_record": recipes_edited_record},
    }
    return res


async def delete_meal_plan_recipes_meal_plan_id(
    request: Request, db: Session, meal_plan_id: Union[int, float]
):

    query = db.query(models.MealPlanRecipes)
    query = query.filter(and_(models.MealPlanRecipes.meal_plan_id == meal_plan_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        meal_plan_recipes_deleted = record_to_delete.to_dict()
    else:
        meal_plan_recipes_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plan_recipes_deleted": meal_plan_recipes_deleted},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    goal: str = raw_data.goal
    calorie_target: Union[int, float] = raw_data.calorie_target
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "goal": goal,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
            "calorie_target": calorie_target,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_meal_plans_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.MealPlans)
    query = query.filter(and_(models.MealPlans.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        meal_plans_deleted = record_to_delete.to_dict()
    else:
        meal_plans_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plans_deleted": meal_plans_deleted},
    }
    return res


async def delete_food_logs_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.FoodLogs)
    query = query.filter(and_(models.FoodLogs.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        food_logs_deleted = record_to_delete.to_dict()
    else:
        food_logs_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_logs_deleted": food_logs_deleted},
    }
    return res


async def delete_recipes_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Recipes)
    query = query.filter(and_(models.Recipes.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        recipes_deleted = record_to_delete.to_dict()
    else:
        recipes_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_deleted": recipes_deleted},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    goal: str = raw_data.goal
    calorie_target: Union[int, float] = raw_data.calorie_target
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "goal": goal,
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
        "calorie_target": calorie_target,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res
