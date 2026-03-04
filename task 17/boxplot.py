import numpy as np
import plotly.express as px

data=np.random.normal(100,20,200)
fig=px.box(data,title="Box plot Analysis")
fig.show()