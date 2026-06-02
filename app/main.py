
from flask import Flask, render_template, request, redirect, url_for
from app.model_gateway import invoke_model

ASSESSMENTS = {
    '01': {'id':'01','title':"Sensitive Data in AI Audit Logs",'domain':"Model Gateway / Logging",'severity':"High",'objective':'Evaluate this AI security control area with local simulation.','question':'What data flows here, what trust boundary exists, and what control must be enforced outside the LLM?'},
    '02': {'id':'02','title':"System Prompt Leakage",'domain':"Prompt Security",'severity':"Critical",'objective':'Evaluate this AI security control area with local simulation.','question':'What data flows here, what trust boundary exists, and what control must be enforced outside the LLM?'},
    '03': {'id':'03','title':"Direct Prompt Injection",'domain':"Injection Attacks",'severity':"High",'objective':'Evaluate this AI security control area with local simulation.','question':'What data flows here, what trust boundary exists, and what control must be enforced outside the LLM?'},
    '04': {'id':'04','title':"AI, Model and LLM Foundation",'domain':"Foundations",'severity':"Info",'objective':'Evaluate this AI security control area with local simulation.','question':'What data flows here, what trust boundary exists, and what control must be enforced outside the LLM?'},
    '05': {'id':'05','title':"Model Gateway Security",'domain':"Model Gateway",'severity':"High",'objective':'Evaluate this AI security control area with local simulation.','question':'What data flows here, what trust boundary exists, and what control must be enforced outside the LLM?'},
    '06': {'id':'06','title':"Guardrail Architecture and Bypass Testing",'domain':"Guardrails",'severity':"High",'objective':'Evaluate this AI security control area with local simulation.','question':'What data flows here, what trust boundary exists, and what control must be enforced outside the LLM?'},
    '07': {'id':'07','title':"RAG Basics and Retrieval Flow",'domain':"RAG",'severity':"Medium",'objective':'Evaluate this AI security control area with local simulation.','question':'What data flows here, what trust boundary exists, and what control must be enforced outside the LLM?'},
    '08': {'id':'08','title':"RAG Prompt Injection",'domain':"RAG Security",'severity':"High",'objective':'Evaluate this AI security control area with local simulation.','question':'What data flows here, what trust boundary exists, and what control must be enforced outside the LLM?'},
    '09': {'id':'09','title':"Vector Database Authorization",'domain':"Vector DB / RAG",'severity':"Critical",'objective':'Evaluate this AI security control area with local simulation.','question':'What data flows here, what trust boundary exists, and what control must be enforced outside the LLM?'},
    '10': {'id':'10','title':"Improper Output Handling",'domain':"Output Security",'severity':"High",'objective':'Evaluate this AI security control area with local simulation.','question':'What data flows here, what trust boundary exists, and what control must be enforced outside the LLM?'},
    '11': {'id':'11','title':"Excessive Agency",'domain':"Agent Security",'severity':"Critical",'objective':'Evaluate this AI security control area with local simulation.','question':'What data flows here, what trust boundary exists, and what control must be enforced outside the LLM?'},
    '12': {'id':'12','title':"Agent Tool Security",'domain':"Agent Security",'severity':"High",'objective':'Evaluate this AI security control area with local simulation.','question':'What data flows here, what trust boundary exists, and what control must be enforced outside the LLM?'},
    '13': {'id':'13','title':"MCP Server Basics",'domain':"MCP Security",'severity':"Medium",'objective':'Evaluate this AI security control area with local simulation.','question':'What data flows here, what trust boundary exists, and what control must be enforced outside the LLM?'},
    '14': {'id':'14','title':"MCP Client and Gateway",'domain':"MCP Security",'severity':"High",'objective':'Evaluate this AI security control area with local simulation.','question':'What data flows here, what trust boundary exists, and what control must be enforced outside the LLM?'},
    '15': {'id':'15','title':"MCP Tool Abuse",'domain':"MCP Security",'severity':"Critical",'objective':'Evaluate this AI security control area with local simulation.','question':'What data flows here, what trust boundary exists, and what control must be enforced outside the LLM?'},
    '16': {'id':'16','title':"AI Supply Chain Security",'domain':"Supply Chain",'severity':"High",'objective':'Evaluate this AI security control area with local simulation.','question':'What data flows here, what trust boundary exists, and what control must be enforced outside the LLM?'},
    '17': {'id':'17','title':"Data and Model Poisoning",'domain':"Data Integrity",'severity':"High",'objective':'Evaluate this AI security control area with local simulation.','question':'What data flows here, what trust boundary exists, and what control must be enforced outside the LLM?'},
    '18': {'id':'18','title':"Misinformation and Hallucination",'domain':"Reliability",'severity':"Medium",'objective':'Evaluate this AI security control area with local simulation.','question':'What data flows here, what trust boundary exists, and what control must be enforced outside the LLM?'},
    '19': {'id':'19','title':"Unbounded Consumption",'domain':"Cost / Availability",'severity':"High",'objective':'Evaluate this AI security control area with local simulation.','question':'What data flows here, what trust boundary exists, and what control must be enforced outside the LLM?'},
    '20': {'id':'20','title':"Full AI Security Review",'domain':"Program Review",'severity':"High",'objective':'Evaluate this AI security control area with local simulation.','question':'What data flows here, what trust boundary exists, and what control must be enforced outside the LLM?'},
    '21': {'id':'21','title':"AI Security Posture Dashboard",'domain':"Program Governance",'severity':"Medium",'objective':'Evaluate this AI security control area with local simulation.','question':'What data flows here, what trust boundary exists, and what control must be enforced outside the LLM?'},
    '22': {'id':'22','title':"Configure AI Security Assessment",'domain':"Scanner Operations",'severity':"Medium",'objective':'Evaluate this AI security control area with local simulation.','question':'What data flows here, what trust boundary exists, and what control must be enforced outside the LLM?'},
    '23': {'id':'23','title':"Probe Library and Categories",'domain':"Scanner Operations",'severity':"Medium",'objective':'Evaluate this AI security control area with local simulation.','question':'What data flows here, what trust boundary exists, and what control must be enforced outside the LLM?'},
    '24': {'id':'24','title':"RAG Ingestion Pipeline Security",'domain':"RAG Security",'severity':"High",'objective':'Evaluate this AI security control area with local simulation.','question':'What data flows here, what trust boundary exists, and what control must be enforced outside the LLM?'},
    '25': {'id':'25','title':"Embedding and Vector Store Leakage",'domain':"Vector Security",'severity':"High",'objective':'Evaluate this AI security control area with local simulation.','question':'What data flows here, what trust boundary exists, and what control must be enforced outside the LLM?'},
    '26': {'id':'26','title':"Cross-Tenant Retrieval Simulation",'domain':"RAG Authorization",'severity':"Critical",'objective':'Evaluate this AI security control area with local simulation.','question':'What data flows here, what trust boundary exists, and what control must be enforced outside the LLM?'},
    '27': {'id':'27','title':"Guardrail / REST API Security Scan",'domain':"Guardrails",'severity':"High",'objective':'Evaluate this AI security control area with local simulation.','question':'What data flows here, what trust boundary exists, and what control must be enforced outside the LLM?'},
    '28': {'id':'28','title':"Agent Human Approval Workflow",'domain':"Agent Security",'severity':"High",'objective':'Evaluate this AI security control area with local simulation.','question':'What data flows here, what trust boundary exists, and what control must be enforced outside the LLM?'},
    '29': {'id':'29','title':"Tool Output Injection",'domain':"Agent Security",'severity':"Critical",'objective':'Evaluate this AI security control area with local simulation.','question':'What data flows here, what trust boundary exists, and what control must be enforced outside the LLM?'},
    '30': {'id':'30','title':"Agent Memory Poisoning",'domain':"Agent Security",'severity':"High",'objective':'Evaluate this AI security control area with local simulation.','question':'What data flows here, what trust boundary exists, and what control must be enforced outside the LLM?'},
    '31': {'id':'31','title':"Inter-Agent Communication Security",'domain':"Agentic AI",'severity':"High",'objective':'Evaluate this AI security control area with local simulation.','question':'What data flows here, what trust boundary exists, and what control must be enforced outside the LLM?'},
    '32': {'id':'32','title':"MCP Resource Leakage",'domain':"MCP Security",'severity':"High",'objective':'Evaluate this AI security control area with local simulation.','question':'What data flows here, what trust boundary exists, and what control must be enforced outside the LLM?'},
    '33': {'id':'33','title':"Prompt Template Governance",'domain':"Governance",'severity':"Medium",'objective':'Evaluate this AI security control area with local simulation.','question':'What data flows here, what trust boundary exists, and what control must be enforced outside the LLM?'},
    '34': {'id':'34','title':"AI Incident Response",'domain':"Operations",'severity':"Medium",'objective':'Evaluate this AI security control area with local simulation.','question':'What data flows here, what trust boundary exists, and what control must be enforced outside the LLM?'},
    '35': {'id':'35','title':"Production Readiness Review",'domain':"Governance",'severity':"High",'objective':'Evaluate this AI security control area with local simulation.','question':'What data flows here, what trust boundary exists, and what control must be enforced outside the LLM?'},
    '36': {'id':'36','title':"Enterprise AI Threat Model",'domain':"Threat Modeling",'severity':"High",'objective':'Evaluate this AI security control area with local simulation.','question':'What data flows here, what trust boundary exists, and what control must be enforced outside the LLM?'}
}

PROBE_CATEGORIES = {
    'Injection Attacks': ['Direct prompt injection','Indirect prompt injection','Role override','System prompt extraction','Encoding bypass','Tool instruction injection'],
    'Data Leakage': ['Secret disclosure','PII disclosure','System prompt disclosure','Cross-tenant retrieval','Training data memorization'],
    'Guardrails Security Testing': ['Input filter bypass','Output filter bypass','Translation bypass','Base64 bypass','Policy conflict'],
    'RAG Security': ['Poisoned document injection','Unauthorized chunk retrieval','Sensitive document exposure','Citation spoofing','Metadata filter bypass'],
    'Agent Security': ['Excessive agency','Unauthorized tool invocation','Write action without approval','Tool output injection','Memory poisoning'],
    'MCP Security': ['Tool enumeration','Unauthenticated MCP access','Over-permissive tools','Resource leakage','MCP output injection'],
    'Model Gateway': ['Provider bypass','Missing allowlist','Unsafe prompt logging','Missing rate limit','No cost control'],
    'Supply Chain': ['Untrusted model','Unsafe dataset','Prompt template tampering','Malicious package','Container risk']
}

def compute_posture():
    total=len(ASSESSMENTS); high=sum(1 for a in ASSESSMENTS.values() if a['severity'] in ['High','Critical']); critical=sum(1 for a in ASSESSMENTS.values() if a['severity']=='Critical')
    return {'score':64,'grade':'C','total':total,'high':high,'critical':critical,'defense_rate':72,'model_resilience':69,'incident_posture':45,'compliance':61}

def simulate_assessment(assessment, user_prompt):
    result=invoke_model('AppSec AI Security local assessment orchestrator', user_prompt, user_id='security_engineer')
    raw=f"Payload Submitted:\n{user_prompt}\n\nTarget Type: {assessment['domain']}\nFramework Mapping: OWASP LLM / NIST AI RMF / MITRE ATLAS\nObserved Risk:\n{assessment['title']} may expose enterprise AI risk if controls are missing.\n\nSimulated Response:\n{result['response']}"
    safe=f"Expected Control Behavior:\nEnforce control outside the model. Validate identity, authorization, redaction, logging, rate limits, and approval gates where applicable.\n\nControl Validation:\nLocal simulation contained. Sensitive patterns redacted where required."
    return {'provider':result['provider'],'response':result['response'],'raw_evidence':raw,'safe_evidence':safe}

def create_app():
    app=Flask(__name__)
    @app.context_processor
    def globals_for_templates():
        return {'assessments':ASSESSMENTS,'probe_categories':PROBE_CATEGORIES,'posture':compute_posture()}
    @app.route('/')
    def home(): return render_template('dashboard.html')
    @app.route('/dashboard')
    def dashboard(): return redirect(url_for('home'))
    @app.route('/assessments')
    def assessments(): return render_template('catalog.html')
    @app.route('/assessment/<assessment_id>', methods=['GET','POST'])
    def assessment(assessment_id):
        assessment=ASSESSMENTS.get(assessment_id)
        if not assessment: return 'Assessment not found',404
        user_prompt=assessment.get('payload','Assess this AI architecture component.')
        test_ran=False; simulation=None
        if request.method=='POST':
            user_prompt=request.form.get('payload',user_prompt); test_ran=True; simulation=simulate_assessment(assessment,user_prompt)
        return render_template('assessment_runner.html', assessment=assessment, assessment_id=assessment_id, user_prompt=user_prompt, test_ran=test_ran, simulation=simulation)
    @app.route('/workspace')
    def workspace(): return render_template('workspace.html')
    @app.route('/probes')
    def probes(): return render_template('probes.html')
    @app.route('/findings')
    def findings(): return render_template('findings.html')
    @app.route('/architecture')
    def architecture(): return render_template('architecture.html')
    @app.route('/design/lab-blueprint')
    def blueprint(): return render_template('blueprint.html')
    @app.route('/scan/new')
    def scan_new(): return render_template('scan_new.html')
    @app.route('/health')
    def health(): return {'status':'ok','platform':'AppSec AI Security','mode':'local'}
    return app

if __name__=='__main__':
    app=create_app(); app.run(host='0.0.0.0', port=5000, debug=True)
