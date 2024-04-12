import json
import os
from flask import Flask, jsonify, request
import re
import pip._vendor.requests
from bs4 import BeautifulSoup
from itertools import product, zip_longest
from flask_cors import CORS, cross_origin

app=Flask(__name__)
CORS(app)

def partenerprotal(param1,param2,param3):
    produ_titles = []
    produ_url_arry = []
    produ_ref_arry = []
    produ_ref2_arry = []
    prod_veh = []
    prod_img = []
    partnerportal_array = []
    if param2 == 'loading':
        start_of = param3
        len_of = param3 + 5
    elif param2 == 'new':
        start_of = 0
        len_of = 5
    result = pip._vendor.requests.get("https://partnerportal.dieseltechnic.com/index.php?lang=2&cl=um_es_frontendlist&searchparam={}&um_activefilter%5Bpimtype%5D%5B%5D=truck_parts".format(param1))

    src = result.content
    soup = BeautifulSoup(src,"lxml")
    # title
    products_titles_refer = soup.find_all("h3",{"class":"product-table__section-title"})
    if len(products_titles_refer) < 5:
        start_of = 0
        len_of = len(products_titles_refer)
    elif len(products_titles_refer) < len_of:
        len_of = len(products_titles_refer)
    products_titles = soup.find_all("h3",{"class":"product-table__section-title"})[start_of:len_of]

    for r in products_titles:
        produ_title = r.string
        produ_titles.append(produ_title)

    # ref1 and url
    products_ref1 = soup.find_all("h2",{"class":"product-table__section-title"})[start_of:len_of]
    for s in products_ref1:
        produ_ref = s.string
        produ_url = s.a.get("href")
        produ_url_arry.append(produ_url)
        produ_ref_arry.append(produ_ref)

    # ref2
    products_ref2 = soup.find_all("h3",{"class":"is-lighter"})[start_of:len_of]
    for a in products_ref2:
        produ_ref2 = a.string
        produ_ref2_arry.append(produ_ref2)

    # img and vehicle
    for e in produ_url_arry:
        urlget = pip._vendor.requests.get(str(e))
        url_result = urlget.content
        soup_prod = BeautifulSoup(url_result, "lxml")
        produ_img = soup_prod.find_all("img",{"class":"product-details__img"})
        produ_veh = soup_prod.find("td",{"class":"col-print-3 col-lg-3"}).string
        prod_veh.append(produ_veh)
        prod_img.append(produ_img[0].get("src"))
    partnerportal_array = [produ_titles] + [produ_ref_arry] + [produ_ref2_arry] + [prod_img] + [prod_veh]
    return (partnerportal_array)

def partsfinder(param1,param2,param3):
    prod_img = []
    produ_titles = []
    produ_ref_arry = []
    product_veh = []
    produ_ref2_arry = []
    partsfinder_array = []
    if param2 == 'loading':
        start_of = param3
        len_of = param3 + 5
    elif param2 == 'new':
        start_of = 0
        len_of = 5
    try:
        if float(param1):
            if str(float(param1))[-1] == "0":
                result = pip._vendor.requests.get("https://partsfinder.bilsteingroup.com/fr/truck/search?t=n&q={}".format(param1))
            else:
                result = pip._vendor.requests.get("https://partsfinder.bilsteingroup.com/fr/truck/search?t=n&q={}".format(param1))
    except :
        if str(param1):
            result = pip._vendor.requests.get("https://partsfinder.bilsteingroup.com/fr/truck/search?t=a&q={}".format(param1))
    src = result.content
    soup = BeautifulSoup(src,"lxml")
    if (soup.find("div",{"id":"nr-header"}) != None) and ((soup.find("div",{"id":"nr-header"}).h3.span.string) == "MALHEUREUSEMENT, VOTRE RECHERCHE N'A FOURNI AUCUN RÉSULTAT"):
        partsfinder_array = []
        return (partsfinder_array)
    else:
        products_li_new = soup.find_all("li",{"class":"resultItems row"})
        if len(products_li_new) < 5:
            start_of = 0
            len_of = len(products_li_new)
        elif len(products_li_new) < len_of:
            len_of = len(products_li_new)
        products_li = soup.find_all("li",{"class":"resultItems row"})[start_of:len_of]
        for li in products_li:
            produ_img = li.div.article.div.div.find_all("a")[1].img.get("src")
            prod_img.append(produ_img)
            produ_title = li.div.article.div.find_all("div")[1].a.strong.string.strip().replace('\n            ', "")
            produ_titles.append(produ_title)
            produ_ref = li.div.article.div.find_all("div")[1].find_all("div",{"class":"artno-itemDetails"})[0].strong.string
            produ_ref_arry.append(produ_ref)
            produ_veh = li.div.article.find_all("span",{"class":"oe-numbers-make"})
            prod_veh = []
            if len(produ_veh) == 1:
                for qw in produ_veh:
                    prod_veh.append(qw.string)
            elif len(produ_veh) > 1:
                for qw in produ_veh:
                    prod_veh.append(qw.string)
            product_veh.append(prod_veh)
            produ_ref2 = li.div.article.select("span:last-child")
            prod_ref_arry = []
            if len(produ_ref2) == 1:
                for ew in produ_ref2:
                    prod_ref_arry.append(ew.string)
            elif len(produ_ref2) > 1:
                for ew in produ_ref2:
                    prod_ref_arry.append(ew.string)
            produ_ref2_arry.append(prod_ref_arry)
        partsfinder_array = [produ_titles] + [produ_ref_arry] + [produ_ref2_arry] + [prod_img] + [product_veh]
        return (partsfinder_array)

def fersa(param1,param2,param3):
    produ_url_arry = []
    produ_ref_arry = []
    produ_ref2_arry = []
    prod_img = []
    produ_titles = []
    prod_vehicle = []
    dmged_prod = []
    values_ref_dmged_prod = []
    values_ref2_dmged_prod = []
    values_url_dmged_prod = []
    fersa_array = []
    if param2 == 'loading':
        start_of = param3
        len_of = param3 + 5
    elif param2 == 'new':
        start_of = 0
        len_of = 5
    # global fersa_array
    result = pip._vendor.requests.get("https://fersa.com/fr/r%C3%A9f%C3%A9rences-crois%C3%A9es?q={}".format(param1))
    src = result.content
    soup = BeautifulSoup(src,"lxml")
    if (soup.find_all("td",{"class":"center"})[0].string).strip() == "No match found for the given query":
        fersa_array = []
        return (fersa_array)
    else:
        products_ref1_new = soup.find_all("td",{"class":"center"})[0::3]
        if len(products_ref1_new) < 5:
            start_of = 0
            len_of = len(products_ref1_new)
        elif len(products_ref1_new) < len_of:
            len_of = len(products_ref1_new)
        # ref1 and url
        products_ref1 = soup.find_all("td",{"class":"center"})[0::3][start_of:len_of]
        for s in (products_ref1):
            produ_ref = s.string
            produ_url = s.a.get("href")
            produ_url = "https://fersa.com" + produ_url
            # produ_url = s.a.get("href")
            produ_url_arry.append(produ_url)
            produ_ref_arry.append(produ_ref)

        # ref2
        products_ref2 = soup.find_all("td",{"class":"center"})[1::3][start_of:len_of]
        for a in products_ref2:
            produ_ref2 = a.string
            produ_ref2_arry.append(produ_ref2)

        # img, vehicle and title
        for e in range(len(produ_url_arry)):
            urlget = pip._vendor.requests.get(str(produ_url_arry[e]))
            url_result = urlget.content
            soup_prod = BeautifulSoup(url_result, "lxml")
            dmg_prod = soup_prod.find_all("h1",{"class":"fx"})
            if len(dmg_prod) == 0:
                produ_img = soup_prod.find_all("img",{"class":"padd-top-15"})[0]
                img_src = produ_img.get("src")
                img_src = "https://fersa.com" + img_src
                prod_img.append(img_src)
                produ_title1 = soup_prod.select(".application-sheet .block-subhead a")[0].span.string
                produ_title2 = soup_prod.select(".application-sheet .block-subhead a")[1].span.string
                if produ_title1 == None and produ_title2 == None:
                    produ_title = "-"
                elif produ_title1 == None:
                    produ_title = str(produ_title2)
                elif produ_title2 == None:
                    produ_title = str(produ_title1)
                else:
                    produ_title = str(produ_title1) + " / " + str(produ_title2)
                produ_titles.append(produ_title)
                produ_veh = soup_prod.select(".table-style1 td:first-child")
                if len(produ_veh) == 1:
                    prod_veh = "-"
                else:
                    prod_veh = produ_veh[1].string
                prod_vehicle.append(prod_veh)
            else:
                dmged_prod.append(e)

        for z in dmged_prod:
            values_ref_dmged_prod.append(produ_ref_arry[z])
            values_ref2_dmged_prod.append(produ_ref2_arry[z])
            values_url_dmged_prod.append(produ_url_arry[z])

        for x in range(len(values_ref_dmged_prod)):
            produ_ref_arry.remove(values_ref_dmged_prod[x])
        for c in range(len(values_ref2_dmged_prod)):
            produ_ref2_arry.remove(values_ref2_dmged_prod[c])
        for v in range(len(values_url_dmged_prod)):
            produ_url_arry.remove(values_url_dmged_prod[v])
        fersa_array = [produ_titles] + [produ_ref_arry] + [produ_ref2_arry] + [prod_img] + [prod_vehicle]
        return (fersa_array)

def fersa_dim(param11, param12, param13, param14, param15, param16, param2, param3):
    produ_url_arry = []
    produ_ref_arry = []
    prod_img = []
    produ_titles = []
    prod_vehicle = []
    dmged_prod = []
    values_ref_dmged_prod = []
    products_dim_lg_array = []
    values_url_dmged_prod = []
    products_dim_in_array = []
    products_dim_ex_array = []
    fersa_array = []
    if param2 == 'loading':
        start_of = param3
        len_of = param3 + 5
    elif param2 == 'new':
        start_of = 0
        len_of = 5
    # global fersa_array
    result = pip._vendor.requests.get("https://fersa.com/fr/liste-des-r%C3%A9f%C3%A9rences?innerMin={}&innerMax={}&outerMin={}&outerMax={}&wideMin={}&wideMax={}".format(param11, param12, param13, param14, param15, param16))
    src = result.content
    soup = BeautifulSoup(src,"lxml")
    if (soup.find_all("td",{"class":"center"})[0].string).strip() == "No match found for the given query":
        fersa_array = []
        return (fersa_array)
    else:
        products_ref1_new = soup.find_all("td",{"class":"center"})[0::5]
        if len(products_ref1_new) < 5:
            start_of = 0
            len_of = len(products_ref1_new)
        elif len(products_ref1_new) < len_of:
            len_of = len(products_ref1_new)
        # ref1 and url
        products_ref1 = soup.find_all("td",{"class":"center"})[0::5][start_of:len_of]
        for s in (products_ref1):
            produ_ref = s.string
            produ_url = s.a.get("href")
            produ_url = "https://fersa.com" + produ_url
            # produ_url = s.a.get("href")
            produ_url_arry.append(produ_url)
            produ_ref_arry.append(produ_ref)

        products_dim_inter = soup.find_all("td",{"class":"center"})[1::5][start_of:len_of]
        for d in products_dim_inter:
            produ_dim_in = d.string
            products_dim_in_array.append(produ_dim_in)
        
        products_dim_exter = soup.find_all("td",{"class":"center"})[2::5][start_of:len_of]
        for e in products_dim_exter:
            produ_dim_ex = e.string
            products_dim_ex_array.append(produ_dim_ex)
        
        products_dim_large = soup.find_all("td",{"class":"center"})[3::5][start_of:len_of]
        for f in products_dim_large:
            produ_dim_lg = f.string
            products_dim_lg_array.append(produ_dim_lg)
        

        # img, vehicle, ref2 and title
        for e in range(len(produ_url_arry)):
            urlget = pip._vendor.requests.get(str(produ_url_arry[e]))
            url_result = urlget.content
            soup_prod = BeautifulSoup(url_result, "lxml")
            dmg_prod = soup_prod.find_all("h1",{"class":"fx"})
            if len(dmg_prod) == 0:
                produ_img = soup_prod.find_all("img",{"class":"padd-top-15"})[0]
                img_src = produ_img.get("src")
                img_src = "https://fersa.com" + img_src
                prod_img.append(img_src)
                produ_title1 = soup_prod.select(".application-sheet .block-subhead a")[0].span.string
                produ_title2 = soup_prod.select(".application-sheet .block-subhead a")[1].span.string
                if produ_title1 == None and produ_title2 == None:
                    produ_title = "-"
                elif produ_title1 == None:
                    produ_title = str(produ_title2)
                elif produ_title2 == None:
                    produ_title = str(produ_title1)
                else:
                    produ_title = str(produ_title1) + " / " + str(produ_title2)
                produ_titles.append(produ_title)
                produ_veh = soup_prod.select(".table-style1 td:first-child")
                # produ_ref2 = soup_prod.select(".table-style1 td:nth-child(2)")
                if len(produ_veh) == 1:
                    prod_veh = "-"
                    # prod_ref2 = "-"
                else:
                    prod_veh = produ_veh[1].string
                    # prod_ref2 = produ_ref2[1].string
                prod_vehicle.append(prod_veh)
                # produ_ref2_arry.append(prod_ref2)
            else:
                dmged_prod.append(e)

        for z in dmged_prod:
            values_ref_dmged_prod.append(produ_ref_arry[z])
            values_url_dmged_prod.append(produ_url_arry[z])

        for x in range(len(values_ref_dmged_prod)):
            produ_ref_arry.remove(values_ref_dmged_prod[x])
        for v in range(len(values_url_dmged_prod)):
            produ_url_arry.remove(values_url_dmged_prod[v])
        fersa_array = [produ_titles] + [produ_ref_arry] + [products_dim_in_array] + [products_dim_ex_array] + [products_dim_lg_array] + [prod_img] + [prod_vehicle]
        return (fersa_array)


@app.route('/',methods=['GET','POST'])
@cross_origin()
def home():
    if request.method == 'POST':
        request_data = request.get_data('data')
        res_data = json.loads(request_data)
        param1 = res_data['param1']
        param2 = res_data['param2']
        param3 = res_data['param3']
    # param1 = "138"
    # param2 = "loading"
    # param3 = 5
    # new
    # wq = partenerprotal(param1, param2, param3)
    ad = partsfinder(param1, param2, param3)
    zx = fersa(param1, param2, param3)
    # if len(wq) == 5:
    #     if (len(wq[0]) == 0 or len(wq[1]) == 0 or len(wq[2]) == 0 or len(wq[3]) == 0 or len(wq[4]) == 0):
    #         wq = "this is not gonna work"
    if len(ad) == 5:
        if (len(ad[0]) == 0 or len(ad[1]) == 0 or len(ad[2]) == 0 or len(ad[3]) == 0 or len(ad[4]) == 0):
            ad = "this is not gonna work"
    elif len(ad) == 0:
        ad = "this is not gonna work"
    if param2 == 'loading' and ((len(ad[-2]) == 1) or (len(ad[-2]) == 2)) :
        ad = "this is not gonna work"
    if len(zx) == 5:
        if (len(zx[0]) == 0 or len(zx[1]) == 0 or len(zx[2]) == 0 or len(zx[3]) == 0 or len(zx[4]) == 0):
            zx = "this is not gonna work"
    elif len(zx) == 0:
        zx = "this is not gonna work"
    if param2 == 'loading' and len(zx[-2]) == 1 :
        zx = "this is not gonna work"
    # print(wq)
    return jsonify(
        {"partenerprotal": "this is not gonna work", "partsfinder" : ad, "fersa" : zx}
    )


@app.route('/fersa_dim',methods=['GET','POST'])
@cross_origin()
def dim():
    if request.method == 'POST':
        request_data = request.get_data('data')
        res_data = json.loads(request_data)
        param11 = res_data['param11']
        param12 = res_data['param12']
        param13 = res_data['param13']
        param14 = res_data['param14']
        param15 = res_data['param15']
        param16 = res_data['param16']
        param2 = res_data['param2']
        param3 = res_data['param3']
    zx = fersa_dim(param11, param12, param13, param14, param15, param16, param2, param3)
    if len(zx) == 7:
        if (len(zx[0]) == 0 or len(zx[1]) == 0 or len(zx[2]) == 0 or len(zx[3]) == 0 or len(zx[4]) == 0 or len(zx[5]) == 0 or len(zx[6]) == 0):
            zx = "this is not gonna work"
    elif len(zx) == 0:
        zx = "this is not gonna work"
    if param2 == 'loading' and len(zx[-2]) == 1 :
        zx = "this is not gonna work"
    return jsonify(
        {"fersa" : zx}
    )


if __name__ == "__main__":
    app.debug = False
    port = int(os.environ.get('PORT', 33507))
    waitress.serve(app, port=port)