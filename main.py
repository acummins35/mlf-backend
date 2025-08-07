from fastapi import FastAPI
app = FastAPI()

@app.get('/')
def read_root():
    return {'msg': 'MLF Scoretracker Backend Ready'}