import pandas as pd
import numpy as np

data = {
    "UserID": range(1, 101),
    "PageViews": np.random.randint(1, 20, 100),
    "SessionDuration": np.random.randint(1, 60, 100),
    "PagesVisited": np.random.randint(1, 10, 100),
    "DropOff": np.random.choice(["Yes", "No"], 100)
}

df = pd.DataFrame(data)

df.to_excel("website_traffic.xlsx", index=False)

print("Website traffic dataset created successfully")