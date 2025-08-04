# from flask import request
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from src.exception import CustomException
# from bs4 import BeautifulSoup as bs
# import pandas as pd
# import os, sys
# import time
# from selenium.webdriver.chrome.options import Options
# from urllib.parse import quote


# class ScrapeReviews:
#     def __init__(self,
#                  product_name:str,
#                  no_of_products:int):
#         options = Options()
#         # options.add_argument("--no-sandbox")
#         # options.add_argument("--disable-dev-shm-usage")
#         # options.add_argument('--headless')
        
#         # Start a new Chrome browser session
#         self.driver = webdriver.Chrome(options=options)

#         self.product_name = product_name
#         self.no_of_products = no_of_products

#     def scrape_product_urls(self, product_name):
#         try:
#             search_string = product_name.replace(" ","-")
#             # no_of_products = int(self.request.form['prod_no'])

#             encoded_query = quote(search_string)
#             # Navigate to the URL
#             self.driver.get(
#                 f"https://www.myntra.com/{search_string}?rawQuery={encoded_query}"
#             )
#             myntra_text = self.driver.page_source
#             myntra_html = bs(myntra_text, "html.parser")
#             pclass = myntra_html.findAll("ul", {"class": "results-base"})

#             product_urls = []
#             for i in pclass:
#                 href = i.find_all("a", href=True)

#                 for product_no in range(len(href)):
#                     t = href[product_no]["href"]
#                     product_urls.append(t)

#             return product_urls

#         except Exception as e:
#             raise CustomException(e, sys)

#     def extract_reviews(self, product_link):
#         try:
#             productLink = "https://www.myntra.com/" + product_link
#             self.driver.get(productLink)
#             prodRes = self.driver.page_source
#             prodRes_html = bs(prodRes, "html.parser")
#             title_h = prodRes_html.findAll("title")

#             self.product_title = title_h[0].text

#             overallRating = prodRes_html.findAll(
#                 "div", {"class": "index-overallRating"}
#             )
#             for i in overallRating:
#                 self.product_rating_value = i.find("div").text
#             price = prodRes_html.findAll("span", {"class": "pdp-price"})
#             for i in price:
#                 self.product_price = i.text
#             product_reviews = prodRes_html.find(
#                 "a", {"class": "detailed-reviews-allReviews"}
#             )

#             if not product_reviews:
#                 return None
#             return product_reviews
#         except Exception as e:
#             raise CustomException(e, sys)
        
#     def scroll_to_load_reviews(self):
#         # Change the window size to load more data
#         self.driver.set_window_size(1920, 1080)  # Example window size, adjust as needed

#         # Get the initial height of the page
#         last_height = self.driver.execute_script("return document.body.scrollHeight")
        
#         # Scroll in smaller increments, waiting between scrolls
#         while True:
#             # Scroll down by a small amount
#             self.driver.execute_script("window.scrollBy(0, 1000);")
#             time.sleep(3)  # Adjust this delay if needed
            
#             # Calculate the new height after scrolling
#             new_height = self.driver.execute_script("return document.body.scrollHeight")
            
#             # Break the loop if no new content is loaded after scrolling
#             if new_height == last_height:
#                 break
            
#             # Update the last height for the next iteration
#             last_height = new_height



#     def extract_products(self, product_reviews: list):
#         try:
#             t2 = product_reviews["href"]
#             Review_link = "https://www.myntra.com" + t2
#             self.driver.get(Review_link)
            
#             self.scroll_to_load_reviews()
            
#             review_page = self.driver.page_source

#             review_html = bs(review_page, "html.parser")
#             review = review_html.findAll(
#                 "div", {"class": "detailed-reviews-userReviewsContainer"}
#             )

#             for i in review:
#                 user_rating = i.findAll(
#                     "div", {"class": "user-review-main user-review-showRating"}
#                 )
#                 user_comment = i.findAll(
#                     "div", {"class": "user-review-reviewTextWrapper"}
#                 )
#                 user_name = i.findAll("div", {"class": "user-review-left"})

#             reviews = []
#             for i in range(len(user_rating)):
#                 try:
#                     rating = (
#                         user_rating[i]
#                         .find("span", class_="user-review-starRating")
#                         .get_text()
#                         .strip()
#                     )
#                 except:
#                     rating = "No rating Given"
#                 try:
#                     comment = user_comment[i].text
#                 except:
#                     comment = "No comment Given"
#                 try:
#                     name = user_name[i].find("span").text
#                 except:
#                     name = "No Name given"
#                 try:
#                     date = user_name[i].find_all("span")[1].text
#                 except:
#                     date = "No Date given"

#                 mydict = {
#                     "Product Name": self.product_title,
#                     "Over_All_Rating": self.product_rating_value,
#                     "Price": self.product_price,
#                     "Date": date,
#                     "Rating": rating,
#                     "Name": name,
#                     "Comment": comment,
#                 }
#                 reviews.append(mydict)  #  a list of all dictionary elements

#             review_data = pd.DataFrame(
#                 reviews,
#                 columns=[
#                     "Product Name",
#                     "Over_All_Rating",
#                     "Price",
#                     "Date",
#                     "Rating",
#                     "Name",
#                     "Comment",
#                 ],
#             )

#             return review_data

#         except Exception as e:
#             raise CustomException(e, sys)
        
    
#     def skip_products(self, search_string, no_of_products, skip_index):
#         product_urls: list = self.scrape_product_urls(search_string, no_of_products + 1)

#         product_urls.pop(skip_index)

#     def get_review_data(self) -> pd.DataFrame:
#         try:
#             # search_string = self.request.form["content"].replace(" ", "-")
#             # no_of_products = int(self.request.form["prod_no"])

#             product_urls = self.scrape_product_urls(product_name=self.product_name)

#             product_details = []

#             review_len = 0


#             while review_len < self.no_of_products:
#                 product_url = product_urls[review_len]
#                 review = self.extract_reviews(product_url)

#                 if review:
#                     product_detail = self.extract_products(review)
#                     product_details.append(product_detail)

#                     review_len += 1
#                 else:
#                     product_urls.pop(review_len)

#             self.driver.quit()

#             data = pd.concat(product_details, axis=0)
            
#             data.to_csv("data.csv", index=False)
            
#             return data   # For running Streamlit app, you can return the data as dataframe directly
                
#             # For running Flask app, you can return the columns and values separately. Uncomment the following lines:

#             # columns = data.columns

#             # values = [[data.loc[i, col] for col in data.columns ] for i in range(len(data)) ]
            
#             # return columns, values
        
    

#         except Exception as e:
#             raise CustomException(e, sys)

from flask import request
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from bs4 import BeautifulSoup as bs
import pandas as pd
import os, sys, time
from urllib.parse import quote
from src.exception import CustomException


class ScrapeReviews:
    def __init__(self, product_name: str, no_of_products: int):
        options = Options()
        # options.add_argument('--headless')  # Enable for deployment
        self.driver = webdriver.Chrome(options=options)
        self.product_name = product_name
        self.no_of_products = no_of_products

    def scrape_product_urls(self, product_name):
        try:
            search_string = product_name.replace(" ", "-")
            encoded_query = quote(search_string)
            self.driver.get(f"https://www.myntra.com/{search_string}?rawQuery={encoded_query}")
            html = bs(self.driver.page_source, "html.parser")
            pclass = html.findAll("ul", {"class": "results-base"})

            product_urls = []
            for ul in pclass:
                hrefs = ul.find_all("a", href=True)
                for h in hrefs:
                    product_urls.append(h["href"])

            return product_urls
        except Exception as e:
            raise CustomException(e, sys)

    def extract_reviews(self, product_link):
        try:
            full_link = "https://www.myntra.com/" + product_link
            self.driver.get(full_link)
            html = bs(self.driver.page_source, "html.parser")

            title_h = html.findAll("title")
            if not title_h:
                raise CustomException("Title not found", sys)
            self.product_title = title_h[0].text

            rating_div = html.find("div", class_="index-overallRating")
            self.product_rating_value = rating_div.find("div").text if rating_div else "N/A"

            price_div = html.find("span", class_="pdp-price")
            self.product_price = price_div.text if price_div else "N/A"

            reviews_link = html.find("a", class_="detailed-reviews-allReviews")
            return reviews_link
        except Exception as e:
            raise CustomException(e, sys)

    def scroll_to_load_reviews(self):
        self.driver.set_window_size(1920, 1080)
        last_height = self.driver.execute_script("return document.body.scrollHeight")

        while True:
            self.driver.execute_script("window.scrollBy(0, 1000);")
            time.sleep(2)
            new_height = self.driver.execute_script("return document.body.scrollHeight")
            if new_height == last_height:
                break
            last_height = new_height

    def extract_products(self, product_reviews):
        try:
            review_link = "https://www.myntra.com" + product_reviews["href"]
            self.driver.get(review_link)
            self.scroll_to_load_reviews()
            html = bs(self.driver.page_source, "html.parser")

            reviews_raw = html.findAll("div", class_="detailed-reviews-userReviewsContainer")
            reviews = []

            for review in reviews_raw:
                user_rating = review.find("div", class_="user-review-main user-review-showRating")
                user_comment = review.find("div", class_="user-review-reviewTextWrapper")
                user_name_div = review.find("div", class_="user-review-left")

                rating = user_rating.find("span", class_="user-review-starRating").text.strip() if user_rating else "No Rating"
                comment = user_comment.text.strip() if user_comment else "No Comment"
                name = user_name_div.find("span").text if user_name_div and user_name_div.find("span") else "No Name"
                date = user_name_div.find_all("span")[1].text if user_name_div and len(user_name_div.find_all("span")) > 1 else "No Date"

                reviews.append({
                    "Product Name": self.product_title,
                    "Over_All_Rating": self.product_rating_value,
                    "Price": self.product_price,
                    "Date": date,
                    "Rating": rating,
                    "Name": name,
                    "Comment": comment,
                })

            return pd.DataFrame(reviews)
        except Exception as e:
            raise CustomException(e, sys)

    def get_review_data(self) -> pd.DataFrame:
        try:
            product_urls = self.scrape_product_urls(self.product_name)
            product_details = []
            collected = 0
            index = 0

            while collected < self.no_of_products and index < len(product_urls):
                try:
                    review = self.extract_reviews(product_urls[index])
                    if review:
                        detail = self.extract_products(review)
                        product_details.append(detail)
                        collected += 1
                except Exception as e:
                    print(f"Skipping product at index {index}: {e}")
                index += 1

            self.driver.quit()

            if not product_details:
                raise CustomException("No product reviews found.", sys)

            df = pd.concat(product_details, axis=0)
            df.to_csv("data.csv", index=False)
            return df
        except Exception as e:
            raise CustomException(e, sys)
