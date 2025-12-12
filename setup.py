from setuptools import find_packages,setup
from typing import List

HYPHEN_E='-e .'
def get_requirements(file_path:str) -> List[str]:
        '''
        this funtion will return the requirements
        '''
        requirements=[]
        with open(file_path) as file_obj:
                requirements=file_obj.readlines()
                requirements=[req.replace("\n","") for req in requirements]

                if HYPHEN_E in requirements:
                        requirements.remove(HYPHEN_E)

        return requirements


setup(
name='churn_prediction',
version='0.0.1',
author='sreevathsava',
author_email='20cs01010@iitbbs.ac.in',
packages=find_packages(),
install_requires=get_requirements('requirements.txt'),



)