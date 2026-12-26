from pathlib import Path
from zipfile import ZipFile

Path("dist").mkdir(exist_ok=True)
with ZipFile("dist/lambda.zip", "w") as z:
    z.write("lambda/app.py", "app.py")
    print("dist/lambda.zip", z.namelist())