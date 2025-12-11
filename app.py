from flask import Flask,render_template
import random
def all_gift_wishes():
    gift_wishes=["工作顺利","身体健康","万事如意""平安喜乐","财源滚滚","岁岁无忧""好运爆棚！"
        ,"天天开心","平安健康","顺顺利利","以自己为中心","财源广进","未来可期","好好爱自己","明媚自信",
        "自由自在","拥有想要的一切","长寿","好好吃饭","无忧无虑","必须要爱自己","不被拘束","想睡多久睡多久",
        "热爱生活","未来可期","笑口常开","永远18岁","不内耗","有主见","勇敢做决定","坚持自己的想法"
        "天天开心","快快乐乐","神采奕奕","笑口常开","顺风顺水","一定要爱自己","情绪稳定"]
    return gift_wishes
app = Flask(__name__)
@app.route('/')
def index():
    wishes=all_gift_wishes()
    return render_template("gift.html",wishes=wishes)
if __name__=='__main__':
    app.run(host="0.0.0.0",port=8000,debug=True)