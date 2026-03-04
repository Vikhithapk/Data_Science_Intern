import numpy as np
import plotly.graph_objects as go
x = np.arange(5)
y = np.random.randint(1, 10, 5)
fig = go.Figure(data=go.Bar(x=x, y=y))
fig.show()