### poetry

## data from: https://github.com/chinese-poetry
## downloaded at: 2023/01/25
## created at: 2023/01/25

## containing:
# JSON文件解码
# 词牌格律
# JSON文件说明
# 诗人简介
# 含指定字的诗句
# 根据标题查找诗歌
# 根据诗句查找诗歌
# 诗词接龙

import json
from copy import copy
from pypinyin import pinyin, Style
from collections import Counter
from datetime import datetime
import zhconv
import easygui
import random

### JSON文件解码 >>>

decoded = []

# 询问要解码的JSON文件
def ask_dec():
    
    # A -> All
    # E -> Except
    # O -> Of

    ask_dec_dict = {'全唐诗': 'tang',
    '全宋诗': 'song',
    '全宋词': 'ci',
    '花间集': 'hua',
    '南唐二主词': 'nan',
    '论语': 'lun',
    '诗经': 'shij',
    '幽梦影': 'you',
    '四书五经（仅《大学》《孟子》《中庸》）': 'siwu',
    '蒙学（《三字经》《百家姓》《千字文》《弟子规》《幼学琼林》《朱子家训》《千家诗》《古文观止》《唐诗三百首》《声律启蒙》《文字蒙求》《增广贤文》）': 'meng',
    '纳兰性德诗集': 'na',
    '曹操诗集': 'caocao',
    '楚辞': 'chuci',
    '元曲': 'qv',
    '全唐诗平仄': 'pzOtang',
    '全宋诗平仄': 'pzOsong',
    '全唐诗知名度': 'zmdOtang',
    '全宋诗知名度': 'zmdOsong',
    '全宋词知名度': 'zmdOci',
    '全唐诗作者': 'auOtang',
    '全宋诗作者': 'auOsong',
    '全宋词作者': 'auOci',
    '南唐二主词作者': 'auOnan',
    '南唐二主词介绍': 'introOnan',
    '唐诗三百首': 'tang300',
    '宋词三百首': 'ci300'
    }
    ask_dec_list = ['全唐诗',
    '全宋诗',
    '全宋词',
    '花间集',
    '南唐二主词',
    '论语',
    '诗经',
    '幽梦影',
    '四书五经（仅《大学》《孟子》《中庸》）',
    '蒙学（《三字经》《百家姓》《千字文》《弟子规》《幼学琼林》《朱子家训》《千家诗》《古文观止》《唐诗三百首》《声律启蒙》《文字蒙求》《增广贤文》）',
    '纳兰性德诗集',
    '曹操诗集',
    '楚辞',
    '元曲',
    '全唐诗平仄',
    '全宋诗平仄',
    '全唐诗知名度',
    '全宋诗知名度',
    '全宋词知名度',
    '全唐诗作者',
    '全宋诗作者',
    '全宋词作者',
    '南唐二主词作者',
    '南唐二主词介绍',
    '唐诗三百首',
    '宋词三百首'    
    ]

    requirelist = easygui.multchoicebox('请选择要解码的JSON文件：\nJSON文件解码需要一段时间', 'JSON文件解码', ask_dec_list, None)

    rlist = []
    if requirelist == None:
        return None
    else:
        for require in requirelist:
            rlist.append(ask_dec_dict[require])
        for r in rlist:
            eval('dec_%s()' % r)
        easygui.msgbox('JSON文件已全部解码完成。', 'JSON文件解码')

# 读取JSON文件
def read_json(path):
    
    readjs = open(path, 'r', encoding='UTF-8')
    return json.load(readjs)

# 全唐诗
def dec_tang():
    
    global tanglist
    
    if 'tang' not in decoded:
        tanglist = []
        for namenum in range(0, 57001, 1000):
            path = './chinesepoetry/json/poet.tang.%d.json' % namenum
            tanglist += read_json(path)
        decoded.append('tang')

# 全宋诗
def dec_song():
    
    global songlist
    
    if 'song' not in decoded:
        songlist = []
        for namenum in range(0, 254001, 1000):
            path = './chinesepoetry/json/poet.song.%d.json' % namenum
            songlist += read_json(path)
        decoded.append('song')

# 全宋词
def dec_ci():
    
    global cilist
    
    if 'ci' not in decoded:
        cilist = []
        for namenum in range(0, 21001, 1000):
            path = './chinesepoetry/ci/ci.song.%d.json' % namenum
            cilist += read_json(path)
        decoded.append('ci')

# 花间集
def dec_hua():
    
    global hualist
    
    if 'hua' not in decoded:
        hualist = []
        namelist = ['1', '2', '3', '4', '5', '6', '7', '8', '9', 'x']
        for name in namelist:
            path = './chinesepoetry/wudai/huajianji/huajianji-%s-juan.json' % name
            hualist += read_json(path)
        decoded.append('hua')

# 南唐二主词
def dec_nan():
    
    global nanlist
    
    if 'nan' not in decoded:
        path = './chinesepoetry/wudai/nantang/poetrys.json'
        nanlist = read_json(path)
        decoded.append('nan')

# 论语
def dec_lun():
    
    global lunlist
    
    if 'lun' not in decoded:
        path = './chinesepoetry/lunyu/lunyu.json'
        lunlist = read_json(path)
        decoded.append('lun')

# 诗经
def dec_shij():
    
    global shijlist
    
    if 'shij' not in decoded:
        path = './chinesepoetry/shijing/shijing.json'
        shijlist = read_json(path)
        decoded.append('shij')

# 幽梦影
def dec_you():
    
    global youlist
    
    if 'you' not in decoded:
        path = './chinesepoetry/youmengying/youmengying.json'
        youlist = read_json(path)
        decoded.append('you')

# 四书五经
def dec_siwu():
    
    global siwulist
    
    if 'siwu' not in decoded:
        siwulist = []
        namelist = ['daxue', 'mengzi', 'zhongyong']
        for name in namelist:
            path = './chinesepoetry/sishuwujing/%s.json' % name
            siwulist.append(read_json(path))
        decoded.append('siwu')

# 蒙学
def dec_meng():
    
    global menglist
    
    if 'meng' not in decoded:
        menglist = []
        namelist = ['sanzijing-new', 'baijiaxing', 'qianziwen', 'dizigui', 'youxueqionglin', 'zhuzijiaxun', 'qianjiashi', 'guwenguanzhi', 'tangshisanbaishou', 'shenglvqimeng', 'wenzimengqiu', 'zengguangxianwen']
        for name in namelist:
            path = './chinesepoetry/mengxue/%s.json' % name
            menglist.append(read_json(path))
        decoded.append('meng')

# 纳兰性德诗集
def dec_na():
    
    global nalist
    
    if 'na' not in decoded:
        path = './chinesepoetry/nalanxingde/纳兰性德诗集.json'
        nalist = read_json(path)
        decoded.append('na')

# 曹操诗集
def dec_caocao():
    
    global caocaolist
    
    if 'caocao' not in decoded:
        path = './chinesepoetry/caocaoshiji/caocao.json'
        caocaolist = read_json(path)
        decoded.append('caocao')

# 楚辞
def dec_chuci():
    
    global chucilist
    
    if 'chuci' not in decoded:
        path = './chinesepoetry/chuci/chuci.json'
        chucilist = read_json(path)
        decoded.append('chuci')

# 元曲
def dec_qv():
    
    global qvlist
    
    if 'qv' not in decoded:
        qvlist = []
        path = './chinesepoetry/yuanqu/yuanqu.json'
        qvlist = read_json(path)
        decoded.append('qv')

# 全唐诗平仄
def dec_pzOtang():
    
    global pzOtanglist
    
    if 'pzOtang' not in decoded:
        pzOtanglist = []
        for namenum in range(0, 57001, 1000):
            path = './chinesepoetry/strains/json/poet.tang.%d.json' % namenum
            pzOtanglist += read_json(path)
        decoded.append('pzOtang')

# 全宋诗平仄
def dec_pzOsong():
    
    global pzOsonglist
    
    if 'pzOsong' not in decoded:
        pzOsonglist = []
        for namenum in range(0, 254001, 1000):
            path = './chinesepoetry/strains/json/poet.song.%d.json' % namenum
            pzOsonglist += read_json(path)
        decoded.append('pzOsong')

# 全唐诗知名度
def dec_zmdOtang():
    
    global zmdOtanglist
    
    if 'zmdOtang' not in decoded:
        zmdOtanglist = []
        for namenum in range(0, 57001, 1000):
            path = './chinesepoetry/rank/poet/poet.tang.rank.%d.json' % namenum
            zmdOtanglist += read_json(path)
        decoded.append('zmdOtang')

# 全宋诗知名度
def dec_zmdOsong():
    
    global zmdOsonglist
    
    if 'zmdOsong' not in decoded:
        zmdOsonglist = []
        for namenum in range(0, 254001, 1000):
            path = 'poetry/chinesepoetry/rank/poet/poet.song.rank.%d.json' % namenum
            zmdOsonglist += read_json(path)
        decoded.append('zmdOsong')

# 全宋词知名度
def dec_zmdOci():
    
    global zmdOcilist
    
    if 'zmdOci' not in decoded:
        zmdOcilist = []
        for namenum in range(0, 21001, 1000):
            path = './chinesepoetry/rank/ci/ci.song.rank.%d.json' % namenum
            zmdOcilist += read_json(path)
        decoded.append('zmdOci')

# 全唐诗作者
def dec_auOtang():
    
    global auOtanglist
    
    if 'auOtang' not in decoded:
        path = './chinesepoetry/json/authors.tang.json'
        auOtanglist = read_json(path)
        decoded.append('auOtang')

# 全宋诗作者
def dec_auOsong():
    
    global auOsonglist
    
    if 'auOsong' not in decoded:
        path = './chinesepoetry/json/authors.song.json'
        auOsonglist = read_json(path)
        decoded.append('auOsong')

# 全宋词作者
def dec_auOci():
    
    global auOcilist
    
    if 'auOci' not in decoded:
        path = './chinesepoetry/ci/author.song.json'
        auOcilist = read_json(path)
        decoded.append('auOci')

# 南唐二主词作者
def dec_auOnan():
    
    global auOnanlist
    
    if 'auOnan' not in decoded:
        path = './chinesepoetry/wudai/nantang/authors.json'
        auOnanlist = read_json(path)
        decoded.append('auOnan')

# 南唐二主词介绍
def dec_introOnan():
    
    global introOnanlist
    
    if 'introOnan' not in decoded:
        path = './chinesepoetry/wudai/nantang/intro.json'
        introOnanlist = read_json(path)
        decoded.append('introOnan')

# 唐诗三百首
def dec_tang300():
    
    global tang300list
    
    if 'tang300' not in decoded:
        path = './chinesepoetry/json/唐诗三百首.json'
        tang300list = read_json(path)
        decoded.append('tang300')

# 宋词三百首
def dec_ci300():
    
    global ci300list
    
    if 'ci300' not in decoded:
        path = './chinesepoetry/ci/宋词三百首.json'
        ci300list = read_json(path)
        decoded.append('ci300')

### <<< JSON文件解码

### 词牌格律 >>>

# 获取单个词牌名
def get_tune_title(cidict):
    
    title = cidict['rhythmic']
    
    if '・' in title:
        tune_title = ''
        for title1 in title:
            if title1 != '・':
                tune_title += title1
            else:
                return tune_title
    
    else:
        return title

# 获取所有词牌名
def get_all_tune_titles():
    
    global all_tune_titles_dict
    
    dec_ci()
    
    all_tune_titles_dict = {}
    for cidictx in range(len(cilist)):
        cidict = cilist[cidictx]
        tune_title = get_tune_title(cidict)
        
        if tune_title in all_tune_titles_dict:
            all_tune_titles_dict[tune_title].append(cidictx)
        else:
            all_tune_titles_dict[tune_title] = [cidictx]

marktuple = ('，', '。', '？', '！', '；') # 句末标点符号

# 获取一首词中所有句末字的索引-韵母和平仄的字典
def vowelpz(paras):
    
    charax_vowelpz_dict = {}
    for charax in range(len(paras)-2):
        if paras[charax+1] in marktuple:
            py = pinyin(paras[charax], style=Style.FINALS_TONE3, neutral_tone_with_five=True)[0][0]
            if int(py[-1]) <= 2:
                py = py[:-1] + '△'
            else:
                py = py[:-1] + '▲'
            charax_vowelpz_dict[charax] = py
    
    return charax_vowelpz_dict

# 获取一首词韵脚平韵或仄韵与索引的列表
def get_a_vowelpz(paras):
    
    charax_vowelpz_dict = vowelpz(paras)
    count_vowelpz = Counter(charax_vowelpz_dict.values())
    most_common_vowelpz = count_vowelpz.most_common(1)[0][0]
    vowelpz_name = most_common_vowelpz[-1]
    vowelpzx_list = []
    for charax in charax_vowelpz_dict:
        if charax_vowelpz_dict[charax] == most_common_vowelpz:
            vowelpzx_list.append(charax)
    
    return [vowelpz_name, vowelpzx_list]

# 获取单个词牌名韵脚平韵或仄韵与索引的列表
def get_atunetitle_vowelpz(cix_paras_dict):
    
    # 得到该词牌名词数
    cinum = len(cix_paras_dict)
    
    # 得到平韵或仄韵的列表和韵脚索引的列表
    vowelpz_name_list = []
    vowelpzx_list = []
    for cix in cix_paras_dict:
        paras = cix_paras_dict[cix]
        vowelpz_name_vowelpzx_list = get_a_vowelpz(paras)
        vowelpz_name_list.append(vowelpz_name_vowelpzx_list[0])
        vowelpzx_list += vowelpz_name_vowelpzx_list[1]
    
    # 得到平韵或仄韵
    count_vowelpz_name = Counter(vowelpz_name_list)
    most_common_vowelpz_name = count_vowelpz_name.most_common(1)[0][0]
    
    # 得到韵脚索引
    common_vowelpzx_list = []
    count_vowelpzx = Counter(vowelpzx_list)
    for vowelpzx in count_vowelpzx:
        if count_vowelpzx[vowelpzx] / cinum >= 0.4: # 含该韵脚索引的词数目占该词牌名词总数之比
            common_vowelpzx_list.append(vowelpzx)
    
    return [most_common_vowelpz_name, common_vowelpzx_list]

missedwords = ('□', '︽', 'め', 'ど', 'け', '》', 'ホ', 'え')

# 获取指定单个词牌格律
def get_a_gelv(tune_title):

    if tune_title in all_tune_titles_dict:
        cixlist = all_tune_titles_dict[tune_title]
    else:
        return None
    
    # 索引-词的字典
    cix_paras_dict = {}
    for cix in cixlist:
        cix_paras_dict[cix] = ''.join(cilist[cix]['paragraphs'])
    
    # 获取字数
    paras_len_list = []
    for cix in cix_paras_dict:
        paras_len = len(cix_paras_dict[cix])
        paras_len_list.append(paras_len)
    count_paras_len = Counter(paras_len_list)
    most_common_len = count_paras_len.most_common(1)[0][0]
    
    # 排除总字数不统一的词和缺字的词
    cix_paras_dict_copy = copy(cix_paras_dict)
    for cix in cix_paras_dict:
        paras = cix_paras_dict[cix]
        paras_len = len(paras)
        isneeded = True
        for noneedword in missedwords:
            if noneedword in paras:
                isneeded = False
        if paras_len != most_common_len or isneeded == False:
            del cix_paras_dict_copy[cix]
    cix_paras_dict = copy(cix_paras_dict_copy)
    
    # 平韵或仄韵和韵脚索引的列表
    vowelpz_name_vowelpzx_list = get_atunetitle_vowelpz(cix_paras_dict)
    vowelpz_name = vowelpz_name_vowelpzx_list[0]
    vowelpzx_list = vowelpz_name_vowelpzx_list[1]
    
    # 索引-格律的字典
    cix_gelv_dict = {}
    for cix in cix_paras_dict:
        para = cix_paras_dict[cix]
        pylist = pinyin(para, style=Style.TONE3, neutral_tone_with_five=True)
        tonepara = ''
        for pyx in range(len(pylist)):
            if pyx in vowelpzx_list:
                tonepara += vowelpz_name
            else:
                py = pylist[pyx]
                tonenum = py[0][-1] # 声调标识
                if tonenum.isdigit():
                    if int(tonenum) <= 2: # 阴平或阳平
                        tonepara += '○'
                    else: # 上声或去声
                        tonepara += '●'
                else: # 标点符号
                    tonepara += tonenum
            cix_gelv_dict[cix] = tonepara
    
    # 索引-同一位置的字的平仄的列表的字典
    chara_gelv_dict = {}
    for charax in range(most_common_len):
        chara_gelv_list = []
        try:
            for cix in cix_gelv_dict:
                chara_gelv = cix_gelv_dict[cix][charax]
                chara_gelv_list.append(chara_gelv)
        except IndexError:
            pass
        chara_gelv_dict[charax] = chara_gelv_list
    
    # 得到格律
    universal_gelv = ''
    for charax in chara_gelv_dict:
        chara_gelvlist = chara_gelv_dict[charax]
        count_chara_gelv = Counter(chara_gelvlist)
        chara_gelv_withweight_list = count_chara_gelv.most_common(2)
        if len(chara_gelv_withweight_list) == 1:
            if chara_gelv_withweight_list[0][1] == '○':
                chara_gelv_withweight_list.append(('●', 0))
            elif chara_gelv_withweight_list[0][1] == '●':
                chara_gelv_withweight_list.append(('○', 0))
            else:
                chara_gelv_withweight_list.append((0, 0))
        elif len(chara_gelv_withweight_list) == 0:
            continue
        highername = chara_gelv_withweight_list[0][0]
        lowername = chara_gelv_withweight_list[1][0]
        higherweight = chara_gelv_withweight_list[0][1]
        lowerweight = chara_gelv_withweight_list[1][1]
        weight_scale = higherweight / (higherweight + lowerweight)
        if highername in ('○', '●', '△', '▲'):
            if weight_scale >= 0.8: # 所有词中该位置的字平、仄中较多者数量占总数之比
                chara_gelv = highername
            else:
                chara_gelv = '⊙'
        else:
            chara_gelv = highername
        universal_gelv += chara_gelv
    
    return universal_gelv

# 获取一首诗或词的知名度
def get_a_zmd(zmdcidict):
    
    return zmdcidict['baidu'] + zmdcidict['so360'] + zmdcidict['google'] + zmdcidict['bing']

# 获取单个词牌名词中知名度最大者的索引
def get_max_zmd(tune_title):
    
    cixlist = all_tune_titles_dict[tune_title]
    zmd_list = []
    for cix in cixlist:
        zmdcidict = zmdOcilist[cix]
        zmd_list.append(get_a_zmd(zmdcidict))
    
    max_zmd = max(zmd_list)
    return zmd_list.index(max_zmd)

# 按句分行
def separate_para(para):
    
    return_para = ''
    
    # 句末添加换行符
    for chara in para:
        return_para += chara
        if chara in marktuple:
            return_para += '\n'
    
    return return_para

# 获取全部词牌格律并保存为txt文件
def cigelv():
    
    get_all_tune_titles()
    
    gelvfile = open('词牌格律.txt', 'w', encoding='UTF-8')
    ask_cipaigelv = easygui.msgbox('词牌格律.txt已创建。\n写入文件需要一段时间。', '得到全部词牌格律', '开始写入')
    if ask_cipaigelv == None:
        return None
    
    donenum = 0
    
    dec_zmdOci()
    
    now = datetime.now()
    nowymd = (now.year, now.month, now.day)
    
    gelvfile.write('词牌格律\n')
    gelvfile.write('制作者：少陵野小Tommy\n')
    gelvfile.write('数据来源：https://github.com/chinese-poetry/\n')
    gelvfile.write('制作日期：%d/%d/%d\n\n' % nowymd)
    
    for tune_title in all_tune_titles_dict:
        try:
            gelvfile.write('%s\n' % tune_title)
            gelvfile.write(separate_para(get_a_gelv(tune_title)))
            example_cix = all_tune_titles_dict[tune_title][get_max_zmd(tune_title)]
            example_ci_dict = cilist[example_cix]
            example_ci = ''.join(example_ci_dict['paragraphs'])
            example_ci_author = example_ci_dict['author']
            example_ci_title = example_ci_dict['rhythmic']
            gelvfile.write('%s（%s《%s》）\n\n' % (separate_para(example_ci), example_ci_author, example_ci_title))
        except IndexError:
            gelvfile.write('【暂失】\n\n')
            continue
        donenum += 1
        
    gelvfile.close()
    easygui.msgbox('词牌格律.txt写入完成。', '得到全部词牌格律')

# 询问、获取并打印单个词牌格律
def ask_for_a_gelv():
    
    tune_title = easygui.enterbox('输入词牌名：', '得到指定单个词牌格律')
    get_all_tune_titles()
    gelv = get_a_gelv(tune_title)
    if gelv == None:
        easygui.msgbox('该词牌名未收录。', '得到指定单个词牌')
    else:
        easygui.textbox(tune_title + ' 格律对照', '得到指定单个词牌', separate_para(gelv))

### <<< 词牌格律

### JSON文件说明 >>>

# 询问需要说明的JSON文件
def ask_intro_require():
    
    # A -> All
    # W -> With
    # O -> Of

    ask_intro_dict = {'全唐诗、全宋诗及其作者': 'tsWau',
    '全宋词及其作者': 'ciWau',
    '花间集': 'hua',
    '南唐二主词及其作者和介绍': 'nanWai',
    '论语': 'lun',
    '诗经': 'shij',
    '幽梦影': 'you',
    '四书五经（仅《大学》《孟子》《中庸》）': 'siwu',
    '蒙学（《三字经》《百家姓》《千字文》《弟子规》《幼学琼林》《朱子家训》《千家诗》《古文观止》《唐诗三百首》《声律启蒙》《文字蒙求》《增广贤文》）': 'meng',
    '纳兰性德诗集': 'na',
    '曹操诗集': 'caocao',
    '全唐诗、全宋诗平仄': 'pzOts',
    '全唐诗、全宋诗、全宋词知名度': 'zmdOtsc'
    }
    ask_intro_list = ['全唐诗、全宋诗及其作者',
    '全宋词及其作者',
    '花间集',
    '南唐二主词及其作者和介绍',
    '论语',
    '诗经',
    '幽梦影',
    '四书五经（仅《大学》《孟子》《中庸》）',
    '蒙学（《三字经》《百家姓》《千字文》《弟子规》《幼学琼林》《朱子家训》《千家诗》《古文观止》《唐诗三百首》《声律启蒙》《文字蒙求》《增广贤文》）',
    '纳兰性德诗集',
    '曹操诗集',
    '全唐诗、全宋诗平仄',
    '全唐诗、全宋诗、全宋词知名度'
    ]
    
    requirelist = easygui.multchoicebox('请选择需要的JSON文件说明：', 'JSON文件说明', ask_intro_list, None)

    rlist = []
    if requirelist == None:
        return None
    else:
        for require in requirelist:
            rlist.append(ask_intro_dict[require])
        return rlist

# 获取说明文件路径
def intropath(rlist):
    
    pathdict = {
    'tsWau': 'json',
    'ciWau': 'ci',
    'hua': 'wudai/huajianji',
    'nanWai': 'wudai/nantang',
    'lun': 'lunyu',
    'shij': 'shijing',
    'you': 'youmengying',
    'siwu': 'sishuwujing',
    'meng': 'mengxue',
    'na': 'nalanxingde',
    'caocao': 'caocaoshiji',
    'pzOts': 'strains',
    'zmdOtsc': 'rank'
    }
    
    pathlist = []
    for r in rlist:
        rpath = './chinesepoetry/%s/README.md' % pathdict[r]
        pathlist.append(rpath)
    
    return pathlist

# 打开说明文件并打印
def openintro(pathlist):
    
    introtext = ''
    for path in pathlist:
        with open(path, 'r', encoding='UTF-8') as f:
            lines = f.readlines()
        introtext += '\n'
        for line in lines:
            if line != '\n':
                introtext += line
    return introtext

# 获取指定JSON文件说明
def intro():
    
    rlist = ask_intro_require()
    if rlist != None:
        pathlist = intropath(rlist)
        introtext = openintro(pathlist)
        easygui.textbox('JSON文件说明', 'JSON文件说明', introtext)

### <<< JSON文件说明

### 诗人简介 >>>

# 获取指定诗人的简介
def desc(name):
    
    for audict in aulist:
        if zhconv.convert(audict['name'], 'zh-cn') == name:
            if 'desc' in audict:
                return audict['desc']
            else:
                return audict['short_description']

# 指定诗人的诗的索引的列表
def poemx(name):
    
    poemxlist = []
    for poemdictx in range(len(poemlist)):
        poemdict = poemlist[poemdictx]
        if zhconv.convert(poemdict['author'], 'zh-cn') == name:
            poemxlist.append(poemdictx)
    return poemxlist

# 获取诗的索引的列表中不超过十首知名度最大的诗的索引的列表
def toppoemx(poemxlist):
    
    if len(poemxlist) <= 10:
        return poemxlist
    else:
        toppoemxlist = []
        for time in range(10):
            topx = max(poemxlist, key=lambda poemx: get_a_zmd(zmdlist[poemx]))
            toppoemxlist.append(poemxlist.index(topx))
            poemxlist.remove(topx)
        return toppoemxlist

# 获取指定单个诗人简介
def poet(name):
    
    poetintro = '姓名：%s\n' % name

    description = desc(name)
    if description == None:
        poetintro += '简介：【暂无】\n'
    else:
        poetintro += '简介：%s\n' % zhconv.convert(desc(name), 'zh-cn')
    
    poetintro += '代表作：\n'
    toppoemxlist = toppoemx(poemx(name))
    if 'title' in poemlist[0]:
        titlekey = 'title'
    else:
        titlekey = 'rhythmic'
    for topx in range(len(toppoemxlist)):
        toppoemdictx = toppoemxlist[topx]
        toppoemdict = poemlist[toppoemdictx]
        title = zhconv.convert(toppoemdict[titlekey], 'zh-cn')
        paras = zhconv.convert('\n'.join(toppoemdict['paragraphs']), 'zh-cn')
        poetintro += '《' + title + '》\n' + paras + '\n'
    
    return poetintro

# 打印指定单个诗人简介
def ask_for_a_poet():
    
    global poemlist, aulist, zmdlist
    
    name = easygui.enterbox('输入诗人或词人简体姓名：', '得到指定单个诗人简介')
    d = easygui.choicebox('选择诗人所属分类：', '得到指定单个诗人简介', ['唐朝诗人', '宋朝诗人', '宋朝词人'])
    
    if d == '唐朝诗人':
        dec_tang()
        dec_auOtang()
        dec_zmdOtang()
        poemlist = tanglist
        aulist = auOtanglist
        zmdlist = zmdOtanglist
    elif d == '宋朝诗人':
        dec_song()
        dec_auOsong()
        dec_zmdOsong()
        poemlist = songlist
        aulist = auOsonglist
        zmdlist = zmdOsonglist
    elif d == '宋朝词人':
        dec_ci()
        dec_auOci()
        dec_zmdOci()
        poemlist = cilist
        aulist = auOcilist
        zmdlist = zmdOcilist
    
    easygui.textbox(name + ' 简介', '得到指定单个诗人简介', poet(name))

# 获取所有诗人简介并保存为txt文件
def poets():
    
    global poemlist, aulist, zmdlist

    poets_require = easygui.multchoicebox('选择需要获取的诗人（词人）简介：\n不同类别的诗人将保存在不同的txt文件中。\n写入文件需要较长时间。', '得到所有诗人简介', ['唐朝诗人', '宋朝诗人', '宋朝词人'], None)

    if poets_require == None:
        return None
    
    now = datetime.now()
    nowymd = (now.year, now.month, now.day)
    afterfiletitle = '\n制作者：少陵野小Tommy\n数据来源：https://github.com/chinese-poetry/\n制作日期：%d/%d/%d' % nowymd
    
    if '唐朝诗人' in poets_require:
        dec_tang()
        dec_auOtang()
        dec_zmdOtang()
        tangpoetfile = open('./chinesepoetry/唐朝诗人.txt', 'w', encoding='UTF-8')
        poemlist = tanglist
        aulist = auOtanglist
        zmdlist = zmdOtanglist
        donenum = 0
        tangpoetfile.write('唐朝诗人简介' + afterfiletitle)
        for audict in aulist:
            if 'author' in audict:
                name = zhconv.convert(audict['author'], 'zh-cn')
            else:
                name = zhconv.convert(audict['name'], 'zh-cn')
            poetintro = poet(name)
            tangpoetfile.write('\n\n' + poetintro)
            donenum += 1
        tangpoetfile.close()
        easygui.msgbox('唐朝诗人.txt写入完成。', '得到所有诗人简介')
    
    if '宋朝诗人' in poets_require:
        dec_song()
        dec_auOsong()
        dec_zmdOsong()
        songpoetfile = open('./chinesepoetry/宋朝诗人.txt', 'w', encoding='UTF-8')
        poemlist = songlist
        aulist = auOsonglist
        zmdlist = zmdOsonglist
        donenum = 0
        songpoetfile.write('宋朝诗人简介' + afterfiletitle)
        for audict in aulist:
            name = zhconv.convert(audict['name'], 'zh-cn')
            poetintro = poet(name)
            songpoetfile.write('\n\n' + poetintro)
            donenum += 1
        songpoetfile.close()
        easygui.msgbox('宋朝诗人.txt写入完成。', '得到所有诗人简介')
    
    if '宋朝词人' in poets_require:
        dec_ci()
        dec_auOci()
        dec_zmdOci()
        cipoetfile = open('./chinesepoetry/宋朝词人.txt', 'w', encoding='UTF-8')
        poemlist = cilist
        aulist = auOcilist
        zmdlist = zmdOcilist
        donenum = 0
        cipoetfile.write('宋朝词人简介' + afterfiletitle)
        for audict in aulist:
            name = zhconv.convert(audict['name'], 'zh-cn')
            poetintro = poet(name)
            cipoetfile.write('\n\n' + poetintro)
            donenum += 1
        cipoetfile.close()
        easygui.msgbox('宋朝词人.txt写入完成。', '得到所有诗人简介')

### <<< 诗人简介

### 含指定字词的诗句 >>>

# 找出含指定字词的诗句
def find_a_chara(chara, scale=['tang', 'song', 'ci', 'hua', 'nan', 'shij', 'caocao', 'qv']):

    author_title_line_list = []

    if 'tang' in scale:
        dec_tang()
        for poemdict in tanglist:
            for line in poemdict['paragraphs']:
                if chara in zhconv.convert(line, 'zh-cn'):
                    author_title_line_list.append([poemdict['author'], poemdict['title'], line])
    if 'song' in scale:
        dec_song()
        for poemdict in songlist:
            for line in poemdict['paragraphs']:
                if chara in zhconv.convert(line, 'zh-cn'):
                    author_title_line_list.append([poemdict['author'], poemdict['title'], line])
    if 'ci' in scale:
        dec_ci()
        for poemdict in cilist:
            for line in poemdict['paragraphs']:
                if chara in zhconv.convert(line, 'zh-cn'):
                    author_title_line_list.append([poemdict['author'], poemdict['rhythmic'], line])
    if 'hua' in scale:
        dec_hua()
        for poemdict in hualist:
            for line in poemdict['paragraphs']:
                if chara in zhconv.convert(line, 'zh-cn'):
                    author_title_line_list.append([poemdict['author'], poemdict['title'], line])
    if 'nan' in scale:
        dec_nan()
        for poemdict in nanlist:
            for line in poemdict['paragraphs']:
                if chara in zhconv.convert(line, 'zh-cn'):
                    author_title_line_list.append([poemdict['author'], poemdict['title'], line])
    if 'shij' in scale:
        dec_shij()
        for poemdict in shijlist:
            for line in poemdict['content']:
                if chara in zhconv.convert(line, 'zh-cn'):
                    author_title_line_list.append(['', poemdict['chapter'] + '·' + poemdict['section'] + '·' + poemdict['title'], line])
    if 'caocao' in scale:
        dec_caocao()
        for poemdict in caocaolist:
            for line in poemdict['paragraphs']:
                if chara in zhconv.convert(line, 'zh-cn'):
                    author_title_line_list.append(['曹操', poemdict['title'], line])
    if 'qv' in scale:
        dec_qv()
        for poemdict in qvlist:
            for line in poemdict['paragraphs']:
                if chara in zhconv.convert(line, 'zh-cn'):
                    author_title_line_list.append([poemdict['author'], poemdict['title'], line])

    return author_title_line_list

# 将含指定字词的诗句的列表转换为字符串并简体化
def str_a_chara(author_title_line_list):

    author_title_line_string = ''
    for author_title_line in author_title_line_list:
        author_title_line_string += author_title_line[0] + '《' + author_title_line[1] + '》：' + author_title_line[2] + '\n'
    return zhconv.convert(author_title_line_string, 'zh-cn')

# 询问并获取含指定字词的诗句并保存为txt文件
def ask_for_a_chara():

    chara = easygui.enterbox('请输入简体汉字：', '得到含指定字词的诗句')
    scaledict = {'诗': ['tang', 'song', 'caocao'],
    '词': ['ci', 'hua', 'nan'],
    '曲': ['qv'],
    '诗经': ['shij']
    }
    scalelist = easygui.multchoicebox('请选择搜索范围：', '得到含指定字词的诗句', ['诗', '词', '曲', '诗经'], None)
    scale = []
    for s in scalelist:
        scale += scaledict[s]

    author_title_line_list = find_a_chara(chara, scale)
    num = len(author_title_line_list)

    now = datetime.now()
    nowymd = (now.year, now.month, now.day)
    afterfiletitle = '\n制作者：少陵野小Tommy\n数据来源：https://github.com/chinese-poetry/\n制作日期：%d/%d/%d' % nowymd

    acharafile = open('./chinesepoetry/含“%s”的诗句.txt' % chara, 'w', encoding='UTF-8')
    ask_poemWchara = easygui.msgbox('含“%s”的诗句.txt已创建。' % chara, '得到含指定字词的诗句', '开始写入')
    
    if ask_poemWchara == None:
        return None
    
    acharafile.write('含“%s”的诗句（共' % chara + str(num) + '首）' + afterfiletitle + '\n\n')
    acharafile.write(str_a_chara(author_title_line_list))
    acharafile.close()
    easygui.msgbox('含“%s”的诗句.txt写入完成。' % chara, '得到含指定字词的诗句')

### <<< 含指定字的诗句

### >>> 根据标题查找诗歌

# 找出指定标题的诗歌
def find_poemOtitle(title):

    author_paragraphs_list = []

    for poemdict in tanglist:
        if zhconv.convert(poemdict['title'], 'zh-cn') == title:
            author_paragraphs_list.append([poemdict['author'], poemdict['paragraphs']])
    for poemdict in songlist:
        if zhconv.convert(poemdict['title'], 'zh-cn') == title:
            author_paragraphs_list.append([poemdict['author'], poemdict['paragraphs']])
    for poemdict in cilist:
        if zhconv.convert(poemdict['rhythmic'], 'zh-cn') == title:
            author_paragraphs_list.append([poemdict['author'], poemdict['paragraphs']])
    for poemdict in hualist:
        if zhconv.convert(poemdict['title'], 'zh-cn') == title:
            author_paragraphs_list.append([poemdict['author'], poemdict['paragraphs']])
    for poemdict in nanlist:
        if zhconv.convert(poemdict['title'], 'zh-cn') == title:
            author_paragraphs_list.append([poemdict['author'], poemdict['paragraphs']])
    for poemdict in shijlist:
        if zhconv.convert(poemdict['title'], 'zh-cn') == title:
            author_paragraphs_list.append(['', poemdict['content']])
    for poemdict in nalist:
        if zhconv.convert(poemdict['title'], 'zh-cn') == title:
            author_paragraphs_list.append([poemdict['author'], poemdict['para']])
    for poemdict in caocaolist:
        if zhconv.convert(poemdict['title'], 'zh-cn') == title:
            author_paragraphs_list.append(['曹操', poemdict['paragraphs']])
    for poemdict in chucilist:
        if zhconv.convert(poemdict['title'], 'zh-cn') == title:
            author_paragraphs_list.append([poemdict['author'], poemdict['content']])
    for poemdict in qvlist:
        if zhconv.convert(poemdict['title'], 'zh-cn') == title:
            author_paragraphs_list.append([poemdict['author'], poemdict['paragraphs']])

    return author_paragraphs_list

# 将指定标题的诗歌的列表转换为字符串并简体化
def str_poemOtitle(title, author_paragraphs_list):

    author_paragraphs_string = ''
    for author_paragraphs in author_paragraphs_list:
        author_paragraphs_string += '\n' + author_paragraphs[0] + '《' + title + '》\n' + '\n'.join(author_paragraphs[1]) + '\n'
    return zhconv.convert(author_paragraphs_string, 'zh-cn')

# 询问诗歌标题并查找和打印
def ask_for_poemOtitle():

    dec_tang()
    dec_song()
    dec_ci()
    dec_hua()
    dec_nan()
    dec_shij()
    dec_na()
    dec_caocao()
    dec_chuci()
    dec_qv()

    title = easygui.enterbox('请输入简体诗歌标题：\n词牌名、曲牌名和词、曲名之间用“·”隔开。\n《诗经》《楚辞》中诗歌只需本诗名称即可。', '根据标题查找诗歌')
    author_paragraphs_list = find_poemOtitle(title)
    if len(author_paragraphs_list) == 0:
        easygui.msgbox('该标题的诗歌未收录。', '根据标题查找诗歌')
    else:
        easygui.textbox(title + ' 共%s首' % len(author_paragraphs_list), '根据标题查找诗歌', str_poemOtitle(title, author_paragraphs_list))

### <<< 根据标题查找诗歌

### >>> 根据诗句查找诗歌

# 将一段诗句按句末标点符号分割
def sep_poemOline(line):

    line_list = []

    is_chara = False
    startx = 0
    for charax in range(len(line)):
        if line[charax] in marktuple:
            is_chara = False
            line_list.append(line[startx:charax])
        elif is_chara == False:
            is_chara = True
            startx = charax

    return line_list

# 找出含指定诗句的诗歌
def find_poemOline(line):

    author_title_paragraphs_list = []

    for poemdict in tanglist:
        for poemline in poemdict['paragraphs']:
            if line in sep_poemOline(zhconv.convert(poemline, 'zh-cn')):
                author_title_paragraphs_list.append([poemdict['author'], poemdict['title'], poemdict['paragraphs']])
    for poemdict in songlist:
        for poemline in poemdict['paragraphs']:
            if line in sep_poemOline(zhconv.convert(poemline, 'zh-cn')):
                author_title_paragraphs_list.append([poemdict['author'], poemdict['title'], poemdict['paragraphs']])
    for poemdict in cilist:
        for poemline in poemdict['paragraphs']:
            if line in sep_poemOline(zhconv.convert(poemline, 'zh-cn')):
                author_title_paragraphs_list.append([poemdict['author'], poemdict['rhythmic'], poemdict['paragraphs']])
    for poemdict in hualist:
        for poemline in poemdict['paragraphs']:
            if line in sep_poemOline(zhconv.convert(poemline, 'zh-cn')):
                author_title_paragraphs_list.append([poemdict['author'], poemdict['title'], poemdict['paragraphs']])
    for poemdict in nanlist:
        for poemline in poemdict['paragraphs']:
            if line in sep_poemOline(zhconv.convert(poemline, 'zh-cn')):
                author_title_paragraphs_list.append([poemdict['author'], poemdict['title'], poemdict['paragraphs']])
    for poemdict in shijlist:
        for poemline in poemdict['content']:
            if line in sep_poemOline(zhconv.convert(poemline, 'zh-cn')):
                author_title_paragraphs_list.append(['', poemdict['title'], poemdict['content']])
    for poemdict in nalist:
        for poemline in poemdict['para']:
            if line in sep_poemOline(zhconv.convert(poemline, 'zh-cn')):
                author_title_paragraphs_list.append([poemdict['author'], poemdict['title'], poemdict['para']])
    for poemdict in caocaolist:
        for poemline in poemdict['paragraphs']:
            if line in sep_poemOline(zhconv.convert(poemline, 'zh-cn')):
                author_title_paragraphs_list.append(['曹操', poemdict['title'], poemdict['paragraphs']])
    for poemdict in chucilist:
        for poemline in poemdict['content']:
            if line in sep_poemOline(zhconv.convert(poemline, 'zh-cn')):
                author_title_paragraphs_list.append([poemdict['author'], poemdict['title'], poemdict['content']])
    for poemdict in qvlist:
        for poemline in poemdict['paragraphs']:
            if line in sep_poemOline(zhconv.convert(poemline, 'zh-cn')):
                author_title_paragraphs_list.append([poemdict['author'], poemdict['title'], poemdict['paragraphs']])
    
    return author_title_paragraphs_list

# 将含指定诗句的诗歌的列表转换为字符串并简体化
def str_poemOline(author_title_paragraphs_list):

    author_title_paragraphs_string = ''
    for author_title_paragraphs in author_title_paragraphs_list:
        author_title_paragraphs_string += '\n' + author_title_paragraphs[0] + '《' + author_title_paragraphs[1] + '》\n' + '\n'.join(author_title_paragraphs[2]) + '\n'
    return zhconv.convert(author_title_paragraphs_string, 'zh-cn')

# 询问诗句并查找和打印
def ask_for_poemOline():

    dec_tang()
    dec_song()
    dec_ci()
    dec_hua()
    dec_nan()
    dec_shij()
    dec_na()
    dec_caocao()
    dec_chuci()
    dec_qv()

    line = easygui.enterbox('请输入简体诗句：', '根据诗句查找诗歌')
    author_title_paragraphs_list = find_poemOline(line)
    if len(author_title_paragraphs_list) == 0:
        easygui.msgbox('含有该诗句的诗歌未收录。', '根据诗句查找诗歌')
    else:
        easygui.textbox(line + ' 共%s首' % len(author_title_paragraphs_list), '根据诗句查找诗歌', str_poemOline(author_title_paragraphs_list))

### <<< 根据诗句查找诗歌

### >>> 诗词接龙

# 判断两字读音是否相同
def homophone(chara1, chara2):

    for pron in chara1:
        if pron in chara2:
            return True
    return False

# 将诗歌按句末标点符号切分成单句
def __split__(paragraph):

    mark0 = marktuple[0]
    for mark in marktuple[1:]:
        paragraph = paragraph.replace(mark, mark0)
    return paragraph.split(mark0)

# 查找指定诗歌中是否存在以指定读音的字开头的诗句，如存在，返回符合条件的第一句诗，否则返回False
def find_start_chara_lineOa_poem(chara, paragraph):

    global lines

    linelist = __split__(paragraph)
    for line in linelist:
        if line not in lines and len(line) != 0 and homophone(chara, pinyin(line, style=Style.NORMAL, heteronym=True)[0]) == True:
            return line
    return None

# 查找以指定读音的字开头的一句诗
def find_start_chara_line(chara):

    global lines

    first_num = random.randint(1, 10)
    num = first_num

    while True:
        if num == 1:
            for poemdict in tanglist:
                paragraph = ''.join(poemdict['paragraphs'])
                paragraph = zhconv.convert(paragraph, 'zh-cn')
                line = find_start_chara_lineOa_poem(chara, paragraph)
                if line not in lines and line != None:
                    return [line, poemdict['author'], poemdict['title']]
            num = 2
        elif num == 2:
            for poemdict in songlist:
                paragraph = ''.join(poemdict['paragraphs'])
                paragraph = zhconv.convert(paragraph, 'zh-cn')
                line = find_start_chara_lineOa_poem(chara, paragraph)
                if line not in lines and line != None:
                    return [line, poemdict['author'], poemdict['title']]
            num = 3
        elif num == 3:
            for poemdict in cilist:
                paragraph = ''.join(poemdict['paragraphs'])
                paragraph = zhconv.convert(paragraph, 'zh-cn')
                line = find_start_chara_lineOa_poem(chara, paragraph)
                if line not in lines and line != None:
                    return [line, poemdict['author'], poemdict['rhythmic']]
            num = 4
        elif num == 4:
            for poemdict in hualist:
                paragraph = ''.join(poemdict['paragraphs'])
                paragraph = zhconv.convert(paragraph, 'zh-cn')
                line = find_start_chara_lineOa_poem(chara, paragraph)
                if line not in lines and line != None:
                    return [line, poemdict['author'], poemdict['title']]
            num = 5
        elif num == 5:
            for poemdict in nanlist:
                paragraph = ''.join(poemdict['paragraphs'])
                paragraph = zhconv.convert(paragraph, 'zh-cn')
                line = find_start_chara_lineOa_poem(chara, paragraph)
                if line not in lines and line != None:
                    return [line, poemdict['author'], poemdict['title']]
            num = 6
        elif num == 6:
            for poemdict in shijlist:
                paragraph = ''.join(poemdict['content'])
                paragraph = zhconv.convert(paragraph, 'zh-cn')
                line = find_start_chara_lineOa_poem(chara, paragraph)
                if line not in lines and line != None:
                    return [line, '', poemdict['title']]
            num = 7
        elif num == 7:
            for poemdict in nalist:
                paragraph = ''.join(poemdict['para'])
                paragraph = zhconv.convert(paragraph, 'zh-cn')
                line = find_start_chara_lineOa_poem(chara, paragraph)
                if line not in lines and line != None:
                    return [line, poemdict['author'], poemdict['title']]
            num = 8
        elif num == 8:
            for poemdict in caocaolist:
                paragraph = ''.join(poemdict['paragraphs'])
                paragraph = zhconv.convert(paragraph, 'zh-cn')
                line = find_start_chara_lineOa_poem(chara, paragraph)
                if line not in lines and line != None:
                    return [line, '曹操', poemdict['title']]
            num = 9
        elif num == 9:
            for poemdict in chucilist:
                paragraph = ''.join(poemdict['content'])
                paragraph = zhconv.convert(paragraph, 'zh-cn')
                line = find_start_chara_lineOa_poem(chara, paragraph)
                if line not in lines and line != None:
                    return [line, poemdict['author'], poemdict['title']]
            num = 10
        elif num == 10:
            for poemdict in qvlist:
                paragraph = ''.join(poemdict['paragraphs'])
                paragraph = zhconv.convert(paragraph, 'zh-cn')
                line = find_start_chara_lineOa_poem(chara, paragraph)
                if line not in lines and line != None:
                    return [line, poemdict['author'], poemdict['title']]
            num = 1

        if num == first_num:
            break

    return None

# 诗词接龙主函数
def poetry_chain():

    global lines

    dec_tang()
    dec_song()
    dec_ci()
    dec_hua()
    dec_nan()
    dec_shij()
    dec_na()
    dec_caocao()
    dec_chuci()
    dec_qv()

    lines = []
    easygui.msgbox('由用户先发起接龙，随后程序在古诗词数据库中找相应诗句来对接。接龙时，前句的末字和后句的首字的读音要相同，声调可以不同。\n已经接龙过的诗句不得再重复。\n当程序在古诗词数据库中找不到合适的诗句来接龙时，程序失败，用户胜利；当用户在一次输入中没有输入任何诗句时，程序停止，即默认用户失败，程序胜利。', '诗词接龙：规则说明')
    chara = []
    
    while True:

        if len(lines) == 0:
            ask = easygui.enterbox('请输入：', '诗词接龙')
        else:
            ask = easygui.enterbox('接“%s（%s）”字，请输入：' % (answerline, '/'.join(chara)), '诗词接龙')
        
        if ask == None:
            easygui.msgbox('已结束。本轮共接了%s句诗。' % len(lines), '诗词接龙')
            break

        start_chara = pinyin(ask, style=Style.NORMAL, heteronym=True)[0]
        
        if ask in lines:
            easygui.msgbox('本句已接过。', '诗词接龙')
        elif len(chara) != 0 and not homophone(chara, start_chara):
            easygui.msgbox('首字不正确。', '诗词接龙')
        elif len(find_poemOline(ask)) == 0:
            easygui.msgbox('该诗句似乎有误。', '诗词接龙')
        else:
            lines.append(ask)
            chara = pinyin(ask, style=Style.NORMAL, heteronym=True)[-1]
            answer = find_start_chara_line(chara)
            if answer == None:
                easygui.msgbox('我已黔驴技穷，你赢了！本轮共接了%s句诗。' % len(lines), '诗词接龙')
                break
            else:
                answerline = answer[0]
                easygui.msgbox(zhconv.convert(answerline + '（' + answer[1] + '《' + answer[2] + '》）', 'zh-cn'), '诗词接龙')
                lines.append(answerline)
                chara = pinyin(answerline, style=Style.NORMAL, heteronym=True)[-1]

### <<< 诗词接龙

if __name__ == '__main__':
    
    need_dict = {
    '得到全部词牌格律并保存为txt文件': 'cigelv()',
    '得到指定单个词牌格律': 'ask_for_a_gelv()',
    'JSON文件解码': 'ask_dec()',
    '得到JSON文件说明': 'intro()',
    '得到全部诗人简介并保存为txt文件': 'poets()',
    '得到指定单个诗人简介': 'ask_for_a_poet()',
    '得到含指定字词的诗句并保存为txt文件': 'ask_for_a_chara()',
    '得到指定标题的诗歌': 'ask_for_poemOtitle()',
    '得到含指定诗句的诗歌': 'ask_for_poemOline()',
    '诗词接龙': 'poetry_chain()'
    }
    need_list = ['得到全部词牌格律并保存为txt文件',
    '得到指定单个词牌格律',
    'JSON文件解码',
    '得到JSON文件说明',
    '得到全部诗人简介并保存为txt文件',
    '得到指定单个诗人简介',
    '得到含指定字词的诗句并保存为txt文件',
    '得到指定标题的诗歌',
    '得到含指定诗句的诗歌',
    '诗词接龙'
    ]
    needs = easygui.multchoicebox('请选择需要的指令：', '少陵野小Tommy Python古诗词数据库', need_list, None)
    if needs != None:
        for need in needs:
            eval(need_dict[need])
