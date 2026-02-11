from .llm_call import make_api_call, make_api_call_genai
from .exceptions import PipelineFailedError
from .utils import save_to_json, get_jd
import pandas as pd
from .config_reader import system_prompt
from .schema import ResumeScreener

def resume_screening_pipeline(client,
                              res_df, 
                              jd_df, 
                              jd_id,
                              output_path,
                              llm_output):
    try:
        if res_df.empty or jd_df.empty:
            raise PipelineFailedError('Empty Dataframes')
        
        all_results=[]
        for row in res_df.itertuples():
            try:
                res_id=row.resume_id
                res_detail=row.resume_detail
                jd=get_jd(jd_df=jd_df, jd_id=jd_id)
                
                print(f'Resume_id- {res_id} has started')
                result=make_api_call(client,
                                    system_prompt=system_prompt,
                                    py_class=ResumeScreener,
                                    resume=res_detail,
                                    job=jd)
                
                result_per_resume={'resume_id':res_id}
                result_per_resume.update(result)
                all_results.append(result_per_resume)
                
                llm_res_file=llm_output / f"{res_id}.json"
                print(f'Json output is saved for Resume_id- {res_id}')
                print('-----------------------------------------------\n')
                save_to_json(llm_res_file, result_per_resume)

            except Exception as e:
                print(f'Resume_id- {res_id} got some error- {e}')

        final_df=pd.DataFrame(all_results)
        print('Final Data Frame is created')

        final_df.to_excel(output_path / "resume_screening_results.xlsx", index=False)
        print('Results are saved to the Excel file!')
    except Exception as e:
        raise PipelineFailedError('Pipeline Failed') from e