import numpy as np
import plotly.express as px
data=np.random.rand(10,10)
fig=px.imshow(data,title="Heatmap analysis")
fig.show()