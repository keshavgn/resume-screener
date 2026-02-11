from pydantic import BaseModel, Field
from typing import Literal, List

class ResumeScreener(BaseModel):
    name: str=Field(description='Mention the name of the candidate given in the resume')
    summary: str= Field(description="Specify a brief summary of the candidate given in the resume.")
    total_experience: float = Field(description="""Mention the total exeprience of the candidate given in the resume.
                                    If the total exeperience is not directly mentioned then calculate it.""")
    relevant_experience: float = Field(description="""Mention the relevant exeprience as per the job description of the candidate given in the resume.
                                    If the total exeperience is not directly mentioned then calculate it.""")
    
    highest_education: str= Field(description='Specify the highest education of the candidate.')

    relevant_education: Literal['Yes', 'No']= Field(description='''Mention the relevant education of the candidate.
                                                    If the candidate has a bachelor or master degree in the following technical fields then it should be considered as relevant.
                                       B.Tech (any stream), M.Tech (Any stream), MCA, MBA, M.Sc. (Maths/Statistics) or any certificate in Data Science or AI.''')
    matching_skills: List[str]= Field(description='Mention the skills of the candidate that exactly or nearly matches with the job description.')
    missing_skills: List[str]= Field(description='Mention the missing skills of the candidate as per the given job description.')
    recommendation: Literal['Strongly Recommended', 'Recommended', 'Not Recommended']= Field(description='Give your recommendation of the candidate.')
    reasoning: str= Field(description='Provide reasoning and explanation of your answers in atleast 50 to 100 words.')
