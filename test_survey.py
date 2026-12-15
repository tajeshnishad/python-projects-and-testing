from survey import Annonymous_Survey

def test_store_single_response():
    question = "What language did you first learn to speak?"
    language_survey = Annonymous_Survey(question)
    language_survey.store_response('English')
    assert 'English' in language_survey.response

def test_store_multiple_response():
    question = "what is the 1st language u learnt?"
    language_multiple_survey = Annonymous_Survey(question)
    responses = ['hindi','english','tamil']
    for response in responses:
        language_multiple_survey.store_response(response)

    for respon in responses:
        assert respon in language_multiple_survey.response