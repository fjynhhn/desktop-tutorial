import requests
import time
import tkinter as tk
from bs4 import BeautifulSoup
url = 'https://www.199ge.com/'
headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.36'}

def get_data():
    global new_date, old_date, xiao_qu, guli_1
    response = requests.get(url, headers=headers)
    response.encoding = response.apparent_encoding
    soup = BeautifulSoup(response.text, 'html.parser')
    soup1 = soup.find('li', {'class': 'weekdays w100 fl'})
    new_date = '公历:'+soup1.text.replace('\n', '').replace('\t', '')
    #print(new_date)
    soup_yin_li = soup.find('li', {'class': 'lunarday half w100 fl'})
    old_date = '农历:'+soup_yin_li.text[2:]
    #print(old_date)
    guli = soup.find('li', {'class': 'sxity half w100 fl'})
    guli_1 = '岁次:'+guli.text[2:]
    #print(guli_1)
    #print(guli.text[-3:-1])
    xiao_qu = soup.findAll('p', {'class': 'sc2title'}) # 所在地12
get_data()
my_num = 0
my_num1 = 0
my24shijian = ''
chu_shu = 0
my_data = []
xuedao = ['公孙,内关','申脉,后溪','照海,列缺','外关,临泣','临泣,外关','照海(女内关),列缺','公孙,内关','后溪,申脉','内关,公孙','列缺,照海']
if guli_1[-3:-2] in '甲丙戊庚壬':  # 乙丁己辛癸
    chu_shu = 9
else:
    chu_shu = 6

# 日的计算
def day_num(a):
    global my_num, my_num1
    if a[0] in '甲己辰戌丑未':my_num = my_num + 10
    if a[0] in '乙庚申酉':my_num =my_num + 9
    if a[0] in '丁壬寅卯':my_num =my_num + 8
    if a[0] in '丙辛戊癸巳亥子午':my_num =my_num + 7
    if a[1] in '甲己辰戌丑未':my_num = my_num + 10
    if a[1] in '乙庚申酉':my_num = my_num + 9
    if a[1] in '丁壬寅卯':my_num = my_num + 8
    if a[1] in '丙辛戊癸巳亥子午':my_num =my_num + 8

def shi_num(a):
    global my_num, my_num1
    if a[0] in '甲己子午': my_num1 = my_num1 + 9
    if a[0] in '乙庚丑未': my_num1 = my_num1 + 8
    if a[0] in '丙辛寅申': my_num1 = my_num1 + 7
    if a[0] in '丁壬卯酉': my_num1 = my_num1 + 6
    if a[0] in '戊癸辰戌': my_num1 = my_num1 + 5
    if a[0] in '巳亥': my_num1 = my_num1 + 4
    if a[1] in '甲己子午': my_num1 = my_num1 + 9
    if a[1] in '乙庚丑未': my_num1 = my_num1 + 8
    if a[1] in '丙辛寅申': my_num1 = my_num1 + 7
    if a[1] in '丁壬卯酉': my_num1 = my_num1 + 6
    if a[1] in '戊癸辰戌': my_num1 = my_num1 + 5
    if a[1] in '巳亥': my_num1 = my_num1 + 4
day_num(guli_1[-3:-1])

for i in xiao_qu:
    my_num1 = 0
    my24shijian = i.text[0:3]+' '+i.text[8:-4]
    shi_num(my24shijian)
    # print(my24shijian,my_num,my_num1,(my_num+my_num1)%chu_shu,xuedao[(my_num+my_num1)%chu_shu])
    my_data.append([my24shijian,(my_num+my_num1)%chu_shu,xuedao[(my_num+my_num1)%chu_shu]])
    # my_num,my_num1,
# 创建窗口
window = tk.Tk()
window.title('-灵龟八法取穴程序-')
window.geometry('690x700')
window.resizable(False, False)
window.config(background='blue')

# 创建标签
label1 = tk.Label(window, text='公历:', font=('宋体', 24),bg='blue', fg='yellow')
label2 = tk.Label(window, text='农历:', font=('宋体', 24),bg='blue', fg='yellow')
label3 = tk.Label(window, text='岁次:', font=('宋体', 24),bg='blue', fg='yellow')
label4 = tk.Label(window, text='时间:', font=('宋体', 32),bg='blue', fg='yellow')
label5 = tk.Label(window, text='内黄县小学生代码编程培训 187 9089 5777', font=('黑体', 24),bg='blue', fg='yellow') #内黄县小学生代码编程培训 187 9089 5777
label6 = tk.Label(window, text='所在地:', font=('楷体', 18),bg='blue', fg='yellow', justify='left')
label1.place(x=10, y=10)
label2.place(x=10, y=50)
label3.place(x=10, y=90)
label4.place(x=480, y=30)
label5.place(x=10, y=655)
label6.place(x=10, y=560)

# 创建多行文本框
listbox = tk.Listbox(window, height=12, width=41, font=('宋体', 24),bg='blue', fg='yellow', selectbackground = 'green')
listbox.place(x=10, y=140)
label1.config(text=new_date)
label2.config(text=old_date)
label3.config(text=guli_1)

listbox.delete(0, tk.END)
for i in my_data:
    listbox.insert(tk.END, str(i).replace('[', '').replace(']', '').replace('\'', ''))
    # print(i,type(i))

def my_xue_dao():
    formatted_time = time.strftime('%H:%M:%S', time.localtime())[0:2]
    formatted_time = int((int(formatted_time)+3)/2)
    if formatted_time > 12: formatted_time = formatted_time - 12
    listbox.selection_clear(0, tk.END)
    listbox.select_set(formatted_time-1)
    #listbox.see(formatted_time)
my_xue_dao()
def my_time():
    formatted_time = time.strftime('%H:%M:%S', time.localtime())
    label4.config(text=formatted_time)
    my_xue_dao()
    window.after(1000, my_time)
my_time()
def my_yuxia():
    global guli_1
    my_yuxia_data = [
'甲子、乙丑日，诸神在地。若人求福，设醮还愿，求男乞\n女，收福十倍。皆得计都星在天上受福，若人作福，大吉之兆也。',
'丙寅日，诸神在天。若人求福还愿，祭杞山川，召魂代\n命，返受其殃。如用此日作福，大凶。',
'丁卯、戊辰、己巳日，诸神在地。若人求福，拜表祭祀，召\n魂代命，设醮求男乞女，度厄拜章，收福十倍。用此三日，大吉利。',
'庚午、辛未日，诸神在天祷，辈石下在地府。若人求福，\n祭祀还愿，奏章拜表，主人疾病，大凶。',
'壬申日，诸神在天，止於地府。若人求福祭祀，上表拜表，\n求男乞女，收福十倍，大吉利。',
'癸酉日，祭祀河泊水官，用之大吉，其余求福者凶也。',
'甲戌、乙亥日，诸神在天，不在人间地府。若人小求福，门\n首立愿，即得神下，却受其殃。其门首用辰时，则吉利。',
'丙子、丁丑、戊寅日，诸神破，天曹追上门，西河辇石，运\n砂直岸。若人求福，返诸横祸及杀人，三日大凶也。',
'己卯、庚辰日，诸神下地府。若人求福，利益子孙，荣华\n富贵。此日天择生日，得四十四日生大吉。',
'辛巳日，诸神在天问，作河运石土塔，二三日在彼，不歇\n辛苦。若人求福，即死三代，子孙穷之进散，主官事，大凶。',
'壬午、癸未日，诸神在天。若人求福，先持二年后，主人死，\n田蚤不收。又口舌官事，不可祭祀，令人落水，主风火之难，大凶。',
'甲申、乙酉日，诸神在天，降下地府人间。若人求福，祭祀\n还愿，上表拜章，答天地，祈禳灾祸，收福十倍，大吉利。',
'丙戌、丁亥日，诸神在天，降下地府人间。若人求福，祭杞\n还愿，拜表上章，此二日大吉。',
'戊子、己丑日，诸神在天问地府。若人求福祭祀，了愿酬恩，\n大吉。若咒咀天地，大凶，解释不得。',
'庚寅日，诸神在天，会算簿案。若人求福，笺奏祭祀了愿，\n令人落水，死损师人，大凶。',
'辛卯日，诸神在地府。若人小小立愿，召魂代命，设赛先\n亡，饮食小可，用之平，吉利也。',
'壬辰、癸巳日，诸神在天，系使元时，勘会生死文簿。若人\n求福祭祀，主疾病，损邻舍，杀师人，大凶。',
'甲子日，诸神普降人间。若人求福，上章进词表补，谢五土\n社官，许福表忏注生真君。其日收福，大利十倍，利益子孙，吉利。',
'乙未日，诸神在天。若人作福不得，小吉。',
'丙申、丁酉、戊戌日，诸神在天玉帝殿前，造合死文簿，注\n天上天下万民罪福善恶因缘。若人求福祭祀，大凶。',
'己亥日，诸神在天，从玉皇差降人问地府。若祭杞求福，上\n章拜表，召魂代命，主人寿长，大吉利。',
'庚子、辛丑日，诸神在天。若人求福祭祀，主见疾病瘟疫之\n灾，后杀人，十年见祸，大凶。',
'壬寅、癸卯日，记会之簿。若人求福许愿，谢天地人间六畜，\n用之百事大吉。',
'甲辰日，诸神在天宫，求福大凶。',
'乙巳日，诸神在人问地府。若人求福，祭祀了愿河泊水官，\n收福十倍，大吉。',
'丙午日，诸神在天，不在人间，求福大凶也。',
'丁未日，诸神在地府。若人求福，了愿拜章，大吉。',
'戊申日，诸神在天，不在人间地府。求福了愿者，损家长，\n杀师人，大凶。',
'己酉日，上界天赦。若人求福，进田蚕，大吉。',
'庚戌、辛亥日，诸神在天上。作福，河泊道使，小小祈福，\n半吉。如上章拜表，大凶，返受其殃，主禳祸也。',
'壬子、癸丑日，诸神在天宫。若人求福了愿，拜章上表，主\n杀人口，损田蚤，用此日，大凶。',
'甲寅、乙卯日，诸神在人间地府。求福上章，拜表酬恩，了\n愿答谢，延生度厄，大吉。',
'丙辰、丁巳、戊午、己未日，诸神在天。若人求福，祭祀人\n家招祸，损六畜，四日大凶。',
'庚申日，是五福开道，天下一应祀神降道，皆相玉帝，此日\n开天门。作福祭祀二年，神人预修水陆，上章拜表，大吉。',
'辛酉日，诸神从玉帝差降人间地府。若人求福，大凶。',
'壬戌、癸亥日，乃六神穷日。人间祈福了愿，主孤寡贫穷，大凶。']
    for i in my_yuxia_data:
        if guli_1[-3:-1] in i:
            label6.config(text='许真君玉匣记提醒您，今日:                   '+'\n'+'   '+i)
    window.after(100000, my_yuxia)
my_yuxia()

window.mainloop()