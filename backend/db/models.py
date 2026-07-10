from sqlalchemy import Column, Integer, String, Text
from db.database import Base

class Interaction(Base):
    __tablename__ = "interactions"

    id = Column(Integer, primary_key=True, index=True)

    hcpName = Column(String)
    interactionType = Column(String)

    topicsDiscussed = Column(Text)

    sentiment = Column(String)

    outcomes = Column(Text)

    followUpActions = Column(Text)