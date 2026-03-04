import numpy as np
import plotly.express as px

Transport=["Bus","Car","Bike","Auto"]
values=np.random.randint(50,100,4)

fig=px.bar(x=Transport,y=values,title="Count of transportation")
fig.show()
