import os
from .exceptions import LLMCallFailedError
from openai import OpenAI
from google import genai
from .config_reader import openai_model, genai_model

def make_api_call(client, job, system_prompt, py_class, resume):
    if client == 'openai':
        return make_api_call_openai(job, system_prompt, py_class, resume, openai_model)
    elif client == 'genai':
        return make_api_call_genai(job, system_prompt, py_class, resume, genai_model)
    else:
        raise LLMCallFailedError('Invalid client')

def _get_openai_client():
    """Get OpenAI client (lazy initialization)"""
    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key:
        raise LLMCallFailedError('OPENAI_API_KEY environment variable is not set')
    return OpenAI(api_key=api_key)


def _get_genai_client():
    """Get Google GenAI client (lazy initialization)"""
    api_key = os.getenv('GOOGLE_API_KEY')
    if not api_key:
        raise LLMCallFailedError('GOOGLE_API_KEY environment variable is not set')
    return genai.Client(api_key=api_key)


def make_api_call_openai(job, system_prompt, py_class, resume, model):
    """Make API call using OpenAI"""
    try:
        client = _get_openai_client()
        response = client.chat.completions.parse(
            model=model,
            messages=[
                {'role': 'system', 'content': system_prompt},
                {'role': 'user', 'content': f'''Screen the given resume against the given job description.
                        RESUME: {resume}
                        JOB DESCRIPTION: {job}'''}
            ],
            response_format=py_class
        )
        return response.choices[0].message.parsed.model_dump()
    except Exception as e:
        raise LLMCallFailedError('OpenAI LLM call failed') from e


def make_api_call_genai(job, system_prompt, py_class, resume, model):
    """Make API call using Google GenAI"""
    try:
        client = _get_genai_client()
        user_prompt = f'''Screen the given resume against the given job description.
                        RESUME: {resume}
                        JOB DESCRIPTION: {job}'''
        
        response = client.models.generate_content(
            model=model,
            contents=user_prompt,
            config={
                'system_instruction': system_prompt,
                'response_mime_type': 'application/json',
                'response_schema': py_class
            }
        )
        return py_class.model_validate_json(response.text).model_dump()
    except Exception as e:
        raise LLMCallFailedError('Google GenAI LLM call failed') from e