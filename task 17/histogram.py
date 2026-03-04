import numpy as np
import plotly.express as px


data=np.random.normal(25,5,500)
fig=px.histogram(data,title="Normal data distribution analysis")
fig.show()