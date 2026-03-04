import numpy as np
import plotly.express as px
x = np.arange(0, 10)
y = np.random.randint(1, 20, 10)
fig = px.area(x=x, y=y, title="Area Plot")
fig.show()