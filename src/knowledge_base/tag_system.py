from pydantic import BaseModel, Field
from typing import List, Optional
from enum import Enum
from datetime import datetime

# 核心标签枚举
class MainTag(str, Enum):
    MODEL = "mathematical_model"
    CONCEPT = "mathematical_concept"
    ALGORITHM = "algorithm_implementation"

class SubTag(str, Enum):
    OPT_MODEL = "optimization_model"
    PROB_MODEL = "probability_model"
    STAT_MODEL = "statistical_model"
    LIN_ALG = "linear_algebra"
    OPT_ALG = "optimization_algorithm"

class ChildTag(str, Enum):
    LP = "linear_programming"
    MMS = "mms_queue"
    SVD = "svd"
    GD = "gradient_descent"
    ARIMA = "arima"
    REGRESSION = "regression"

# 知识点数据结构
class KnowledgeItem(BaseModel):
    id: str = Field(..., description="唯一ID")
    name: str = Field(..., description="知识点名称")
    main_tag: MainTag
    sub_tags: List[SubTag] = []
    child_tags: List[ChildTag] = []
    definition: str = Field(..., description="定义")
    key_formulas: List[str] = []
    conditions: List[str] = []
    steps: List[str] = []
    code_example: Optional[str] = None
    difficulty: str = "INTERMEDIATE"
    created_at: datetime = Field(default_factory=datetime.now)
