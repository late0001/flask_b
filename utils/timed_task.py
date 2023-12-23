from pathlib import Path
import requests


def my_job():
    print("开始执行爬虫任务...")
    url = 'https://cn.bing.com/hp/api/model?mkt=zh-cn'
    response = requests.get(url=url)
    imgs = response.json()['MediaContents'][0]['ImageContent']['Image']['Url']
    ur = 'https://cn.bing.com'
    urls = ur + imgs
    # 获取图片的二进制内容
    bing_bg_img = requests.get(urls).content
    # 获取当前项目的根
    base_dir = Path(__file__).resolve().parent.parent
    # 保存图片
    with open(base_dir.joinpath(f'app/blog/static/imgs/R-C1.png'), 'wb') as f:
        f.write(bing_bg_img)
    print("任务完成")
