from define_record import Record
from file_date import fileread,txt_read,json_read
from pyecharts.charts import Bar
from pyecharts import options as opts



txt_date = txt_read(r"D:\BaiduNetdiskDownload\2011年1月销售数据.txt")
json_date = json_read(r"D:\BaiduNetdiskDownload\2011年2月销售数据JSON.txt")
txt_date_list:list[Record] = txt_date.read_file()
json_date_list:list[Record] = json_date.read_file()
all_date = txt_date_list + json_date_list

date_dict = {}
for record in all_date:
    if record.date in date_dict.keys():
        date_dict[record.date] += record.money
    else:
        date_dict[record.date] = record.money
bar = Bar(init_opts=opts.InitOpts(theme="LIGHT"))
bar.add_xaxis(list(date_dict.keys()))
bar.add_yaxis(series_name="销售额", y_axis=list(date_dict.values()), label_opts=opts.LabelOpts(is_show=False))
bar.set_global_opts(
    title_opts = opts.TitleOpts(title="每日销售额")
)
bar.render("每日营业额图.html")
