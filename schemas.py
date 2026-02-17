from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    goal: Optional[str]=None
    calorie_target: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    goal: Optional[str]=None
    calorie_target: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class FoodLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    food_name: Optional[str]=None
    calories: Optional[Union[int, float]]=None
    meal_type: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadFoodLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    food_name: Optional[str]=None
    calories: Optional[Union[int, float]]=None
    meal_type: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Recipes(BaseModel):
    user_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    calories: Optional[Union[int, float]]=None
    is_public: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadRecipes(BaseModel):
    user_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    calories: Optional[Union[int, float]]=None
    is_public: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class MealPlans(BaseModel):
    user_id: Optional[Union[int, float]]=None
    plan_name: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadMealPlans(BaseModel):
    user_id: Optional[Union[int, float]]=None
    plan_name: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class MealPlanRecipes(BaseModel):
    meal_plan_id: int
    recipe_id: int
    day_of_week: Optional[Union[int, float]]=None
    meal_type: Optional[str]=None


class ReadMealPlanRecipes(BaseModel):
    meal_plan_id: int
    recipe_id: int
    day_of_week: Optional[Union[int, float]]=None
    meal_type: Optional[str]=None
    class Config:
        from_attributes = True




class PutFoodLogsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    food_name: Optional[str]=None
    calories: Optional[Union[int, float]]=None
    meal_type: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMealPlanRecipes(BaseModel):
    meal_plan_id: Union[int, float] = Field(...)
    recipe_id: Union[int, float] = Field(...)
    day_of_week: Optional[Union[int, float]]=None
    meal_type: Optional[str]=None

    class Config:
        from_attributes = True



class PostMealPlans(BaseModel):
    user_id: Optional[Union[int, float]]=None
    plan_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostFoodLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    food_name: Optional[str]=None
    calories: Optional[Union[int, float]]=None
    meal_type: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostRecipes(BaseModel):
    user_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    calories: Optional[Union[int, float]]=None
    is_public: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMealPlanRecipesMealPlanId(BaseModel):
    meal_plan_id: Union[int, float] = Field(...)
    recipe_id: Union[int, float] = Field(...)
    day_of_week: Optional[Union[int, float]]=None
    meal_type: Optional[str]=None

    class Config:
        from_attributes = True



class PutMealPlansId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    plan_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutRecipesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    calories: Optional[Union[int, float]]=None
    is_public: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    goal: Optional[str]=None
    calorie_target: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    goal: Optional[str]=None
    calorie_target: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetMealPlanRecipesMealPlanIdQueryParams(BaseModel):
    """Query parameter validation for get_meal_plan_recipes_meal_plan_id"""
    meal_plan_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class GetFoodLogsIdQueryParams(BaseModel):
    """Query parameter validation for get_food_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMealPlansIdQueryParams(BaseModel):
    """Query parameter validation for get_meal_plans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRecipesIdQueryParams(BaseModel):
    """Query parameter validation for get_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMealPlanRecipesMealPlanIdQueryParams(BaseModel):
    """Query parameter validation for delete_meal_plan_recipes_meal_plan_id"""
    meal_plan_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteMealPlansIdQueryParams(BaseModel):
    """Query parameter validation for delete_meal_plans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFoodLogsIdQueryParams(BaseModel):
    """Query parameter validation for delete_food_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRecipesIdQueryParams(BaseModel):
    """Query parameter validation for delete_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
