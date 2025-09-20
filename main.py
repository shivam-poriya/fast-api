from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def test():
    return {'data':{'name':'shivam','phone':'5555'}}
