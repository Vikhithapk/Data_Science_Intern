import numpy as np
import plotly.express as px

x=np.random.randn(100)
y=np.random.randn(100)

fig=px.scatter(x=x,y=y,title="Random scatter plot")
fig.show()