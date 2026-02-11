from src.pipeline import resume_screening_pipeline
from src.data_loader import load_resume, load_jd
from src.exceptions import DataLoadingError, PipelineFailedError
from src.config_reader import output_path, resume_path, jd_path, project_name, run, jd_id, client
from pathlib import Path

try:
    output_folder=Path(output_path) / f"{project_name}_run_{run}"
    llm_folder= output_folder / "llm_response"

    output_folder.mkdir(parents=True, exist_ok=True)
    llm_folder.mkdir(parents=True, exist_ok=True)

    print('Pipeline begins...')
    res_df=load_resume(resume_input_path=resume_path)
    jd_df=load_jd(jd_input_path=jd_path)
    res_df=res_df.iloc[:2]

    print('Data is loaded successfully....')

    res_df=resume_screening_pipeline(client=client,
                                    res_df=res_df,
                                    jd_df=jd_df,
                                    jd_id=jd_id,
                                    output_path=output_folder,
                                    llm_output=llm_folder)
except DataLoadingError as e:
    print(e)
except PipelineFailedError as e:
    print(e)
except Exception as e:
    print(f'Error: {e}')
else:
    print('===============Pipeline Completed Successfully===============')
finally:
    print('=====Pipeline Ended=====')