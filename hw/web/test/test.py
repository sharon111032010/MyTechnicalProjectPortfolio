import urllib.request
def getHtml(url):
    html = urllib.request.urlopen(url).read()
    return html

def saveHtml(file_name, file_content):

    #    注意windows文件命名的禁用符，比如 /

    with open(file_name.replace('/', '_') + ".html", "wb") as f:

        #   写文件用bytes而不是str，所以要转码

        f.write(file_content)
#aurl = "http://c24834568.blog.fc2.com/blog-entry-14323.html"
#aurl = "http://www.view.sdu.edu.cn/info/1003/75240.htm"
aurl = "http://c24834568.blog.fc2.com/blog-entry-18756.html"
html = getHtml(aurl)
saveHtml("omega妻子守則 某朵-  ABO", html)
print("下載成功")
