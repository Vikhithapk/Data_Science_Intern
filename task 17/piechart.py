import numpy as np
import plotly.express as px

labels=["Laptops","Mobiles","Tablet"]
values=np.random.randint(10,50,3)
fig=px.pie(names=labels,values=values,title="Share on products")
fig.show()