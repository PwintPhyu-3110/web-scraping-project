import requests
from bs4 import BeautifulSoup
import pandas as pd
from tqdm import tqdm

web_url = "https://anycallmobilemm.com/product-category/smartphone/"

def create_page_urls (main_url):
	web_data = requests.get(web_url).text
	bsObj = BeautifulSoup(web_data,"html5lib")
	max_page_num = int(bsObj.find_all("a","page-numbers")[-2].text)
	page_url_list = []
	for i in range (1,max_page_num+1):
		page_url = main_url + "page/" +str(i)
		page_url_list.append(page_url)
	return page_url_list

web_url_list =create_page_urls(web_url)

def extract_p_info_tags(soupObj): 
    return soupObj.find_all("div", "product-element-bottom")

def extract_p_name(product_info_tag):
	product_name_tag = product_info_tag.find("h3", "wd-entities-title")
	return product_name_tag.text

def extract_p_price(product_info_tag):
	product_price_tag = product_info_tag.find("span","price")
	product_price = product_price_tag.text
				
	if "Current price is:" in product_price:
		product_price = product_price.split("Current price is:")[-1]
	elif "–" in product_price:
		product_price = product_price.split("–")[0]
	else:
		product_price = product_price
			
	product_price = product_price.replace("Ks", "").replace(",", "").replace(".", "").strip()
		
	try:
		product_price_final = int(product_price)
		return product_price_final
	except ValueError:
		return 0


name_list = []
price_list = []

for url in tqdm(web_url_list,desc="Scraping Page"):
	
	response = requests.get(url)
	bsObj = BeautifulSoup(response.text, "html5lib")
	
	product_info_tag_list = extract_p_info_tags(bsObj)
	
	for product_info_tag in product_info_tag_list:
		
	  ##Extract Product name

		product_name = extract_p_name(product_info_tag)
				
		name_list.append(product_name)
		
		###Extract product price

		product_price = extract_p_price(product_info_tag)
		price_list.append(product_price)
		
		
df = pd.DataFrame({
    "Product Name": name_list,
    "Price": price_list
	})

df.to_excel("FinalData.xlsx", index=False)

print(f"Total Products: {len(df)}")
print("Project is completed successfully!")
