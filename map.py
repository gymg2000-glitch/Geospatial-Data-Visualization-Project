from pyecharts import options as opts
from pyecharts.charts import Map
from pyecharts.faker import Faker
import pandas as pd

data=pd.read_excel("政策数目.xlsx",engine="openpyxl")
re=[list(z) for z in zip(data["省"], data["数目"])]

c = (
    Map()
    .add("政策数目分布", re, "china")
    .set_global_opts(
        title_opts=opts.TitleOpts(title="全国出台相关政策数目"),
        visualmap_opts=opts.VisualMapOpts(max_=55, is_piecewise=False),
    )
    .render("政策数目分布-连续型.html")
)
