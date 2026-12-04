from core import *
TITLE='Enterprise RAG with security and access control'

def docs(): return [{'id':'manual-1','tenant':'alpha','roles':['operator'],'text':'High temperature requires inspection of cooling fan.'},{'id':'secret-2','tenant':'beta','roles':['operator'],'text':'High temperature confidential beta procedure.'},{'id':'admin-3','tenant':'alpha','roles':['admin'],'text':'High temperature private admin procedure.'}]

def demo(root):
    out=retrieve(docs(),'alpha',['operator'],'high temperature'); assert out['citations']==['manual-1']; assert not retrieve(docs(),'alpha',['guest'],'temperature')['citations']; assert retrieve(docs(),'beta',['operator'],'temperature')['citations']==['secret-2']; return out
