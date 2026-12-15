import pytest
from survey import Annonymous_Survey
@pytest.fixture
def language_survey():
    question = "what language first did you learn to speak"
    language_survey = Annonymous_Survey(question)
    return language_survey

def test_store_single_rsponse(language_survey):
    language_survey.store_response('English')
    assert 'English' in language_survey.response

def test_store_multiple_response(language_survey):
    responses = ['hindi','english','telugu']
    for response in responses:
        language_survey.store_response(response)

    for respon in responses:
        assert respon in language_survey.response