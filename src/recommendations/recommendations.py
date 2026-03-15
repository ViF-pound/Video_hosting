import random
import time
import numpy as np

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session, sessionmaker
from sqlalchemy import ForeignKey, create_engine, select, func

from src.db import get_session
from src.models.reaction_video_model import ReactionVideo
from src.models.user_model import User
from src.models.video_model import Video


def get_matrix(session: AsyncSession = Depends(get_session)):

    reaction = session.scalars(select(ReactionVideo))
    count_users = session.execute(select(func.count(User.id))).scalar()
    count_video = session.execute(select(func.count(Video.id))).scalar()
    matrix = np.zeros((count_users, count_video), dtype=np.int8)

    for i in reaction:
        matrix[i.user_id-1][i.video_id-1] = i.reaction

    return matrix


class Recomendation:

    def cosine_similarity(self, A, B):

        dot_product = np.dot(A, B)
        norm_a = np.linalg.norm(A)
        norm_b = np.linalg.norm(B)

        if norm_a == 0 or norm_b == 0:
            return 0
        
        return dot_product / (norm_a * norm_b)
    
    def recommend(self, matrix, target_idx, n):

        target_user = matrix[target_idx]
        similarities = []

        for i, other_user in enumerate(matrix):
            if i == target_idx:
                continue

            sim = self.cosine_similarity(target_user, other_user)
            similarities.append((i, sim))

        bst_match_idx, _ = max(similarities, key=lambda x: x[1])
        sims = sorted(similarities, key = lambda x: x[1], reverse=True)

        recommendations = set()
        for sim in sims:

            for idx, rating in enumerate(matrix[sim[0]]):
                if target_user[idx] == 0 and rating == 1:
                    recommendations.add(idx)
            
            if len(recommendations) >= n:
                return recommendations
            
        return recommendations