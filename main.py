import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np

# ---------------- DATA ----------------
data = pd.DataFrame({
    "x": np.random.randn(100),
    "y": np.random.randn(100),
    "category": np.random.choice(["A", "B", "C"], 100)
})

# Built-in dataset
tips = px.data.tips()

# ---------------- BASIC PLOTS (PLOTLY EXPRESS) ----------------

# Scatter (interactive)
fig1 = px.scatter(data, x="x", y="y", color="category",
                 title="Scatter Plot")
# Line
fig2 = px.line(data, x="x", y="y", title="Line Plot")

# Histogram
fig3 = px.histogram(data, x="x", nbins=20, title="Histogram")

# Boxplot
fig4 = px.box(tips, x="day", y="total_bill", title="Boxplot")

# 3D Scatter
fig5 = px.scatter_3d(data, x="x", y="y", z="x", color="category")

# Distribution
fig6 = px.density_contour(data, x="x", y="y")

# Heatmap
corr = data.corr(numeric_only=True)
fig7 = px.imshow(corr, text_auto=True, title="Heatmap")



# ---------------- GRAPH OBJECTS ----------------

fig = go.Figure()

fig.add_trace(go.Scatter(
     x=data["x"],
     y=data["y"],
     mode="markers",
     name="Points"
))

fig.update_layout(title="Custom Graph")

# ---------------- CUSTOMIZATION ----------------

fig.update_layout(
    title="Plotly Demo",
    xaxis_title="X axis",
    yaxis_title="Y axis",
    template="plotly_white"   # themes: plotly, plotly_dark, ggplot2, seaborn
)

# ---------------- SHOW ----------------
fig.show()
fig2.show()
fig3.show()
fig4.show()
fig5.show()
fig6.show()
fig7.show()
