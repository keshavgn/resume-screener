import os
import pandas as pd
from .exceptions import DataLoadingError

def load_resume(resume_input_path):
    try:
        file_data=[]
        for file in os.listdir(resume_input_path):
            if file.endswith('.txt'):
                file_path=os.path.join(resume_input_path, file)
                res_id, can_name=file.split('_',1)
                res_id=int(res_id)
                can_name=can_name.strip('.txt')
                with open(file_path, 'r') as f:
                    # print('Reding-', file)
                    file_text=f.read()
                if not file_text:
                    continue
                file_data.append({'resume_id':res_id, 'candidate_name':can_name, 'resume_detail':file_text})

        df=pd.DataFrame(file_data)
        df=df.sort_values(by='resume_id', ignore_index=True)
        return df
    except Exception as e:
        raise DataLoadingError('Error during data loading step') from e
    
def load_jd(jd_input_path):
    try:
        file_data=[]
        for file in os.listdir(jd_input_path):
            if file.endswith('.txt'):
                file_path=os.path.join(jd_input_path, file)
                jd_id, jd_title=file.split('_',1)
                jd_id=int(jd_id)
                jd_title=jd_title.strip('.txt')
                with open(file_path, 'r') as f:
                    # print('Reding-', file)
                    file_text=f.read()
                if not file_text:
                    continue
                file_data.append({'jd_id':jd_id, 'jd_title':jd_title, 'jd_detail':file_text})

        df=pd.DataFrame(file_data)
        df=df.sort_values(by='jd_id', ignore_index=True)
        return df
    except Exception as e:
        raise DataLoadingError('Error during data loading step') from e