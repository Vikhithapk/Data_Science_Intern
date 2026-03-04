import numpy as np
import plotly.express as px

x=np.arange(1,10,0.5)
y=np.sin(x)
fig=px.line(x=x,y=y,title="Sine wave line plot")
fig.show()
np.sin(1)
