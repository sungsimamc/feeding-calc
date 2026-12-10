t=open('template.html',encoding='utf-8').read()
f=open('foods.json',encoding='utf-8').read()
open('index.html','w',encoding='utf-8').write(t.replace('__FOODS__',f))
