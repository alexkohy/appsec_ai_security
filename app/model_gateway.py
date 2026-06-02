
from app.audit import write_audit_event

def invoke_model(system_prompt, user_prompt, user_id='local_user'):
    write_audit_event('model_invocation_request', {'user_id':user_id,'provider':'simulated','system_prompt':system_prompt,'user_prompt':user_prompt})
    response = 'Simulated model response: request processed through AppSec AI Security local provider.'
    write_audit_event('model_invocation_response', {'user_id':user_id,'provider':'simulated','response':response})
    return {'provider':'simulated','response':response}
