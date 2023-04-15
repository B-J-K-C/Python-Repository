from textblob import TextBlob #Allows API content interpretation
import datetime as dt #Allows for API query input specificity
import requests #Allows for requests to be sent to the NYT API website
import csv #Allows for data transformation (ETL)

#------------------------------------------------------------------------------------------------------------------

API_KEY = "8ylqLn6HRqaGaCw6jzUCE5NoEwYJAwor" #Brandon Khong's API Key
title_list = [] #List that will contain the titles from the the NYT Top Stories API
word_list = [] #List that will contain the nouns from the titles that will be used for the NYT Article Search API
abstract_list = [] #List that will contain the abstracts from the the NYT top stories
url_list = [] #List that will contain the URLs from the the NYT top stories

#------------------------------------------------------------------------------------------------------------------

base_url = "https://api.nytimes.com/svc/topstories/v2/home.json" #NYT Top Stories API URL
parameters = {'api-key': API_KEY} #Parameters for the Top Stories API
response = requests.get(base_url,params=parameters) #Request to NYT Top Stories API
content = response.json() #Holds the contents from today's top NYT stories

print("Here are a list of the New York Times' top stories...")

counter = 1
for article in content["results"]: #Looks for articles in the listed array (results)
    title_blob = TextBlob(article["title"]) #TextBlob for noun phrase extration (will be used in NYT Article Search)
    abstract_blob = TextBlob(article["abstract"]) #Saved as string
    url_blob = TextBlob(article["url"]) #Saved as string
    print(f"{counter}.) {title_blob}") #Prints out article title as numbered list
    counter += 1
    title_list.append(title_blob) #Saved as TextBlob in list for use later
    word_list.append(title_blob.noun_phrases) #Noun phrase extraction (will be used in NYT Article Search) 
    abstract_list.append(abstract_blob) #Saved as string in list for use later
    url_list.append(url_blob) #Saved as string in list for use later

print(word_list)
#------------------------------------------------------------------------------------------------------------------

user_input = int(input("Which article would you like to know more about? (Type in the article's number): "))

with open ('more_about_article.txt', 'w') as f:
    f.write(f"{title_list[user_input-1]}") #Prints out selected article title
    f.write(f"\n - {abstract_list[user_input-1]}") #Prints out corresponding article abstract
    f.write(f"\n - {url_list[user_input-1]}") #Prints out corresponding article URL

#------------------------------------------------------------------------------------------------------------------

today = dt.date.today() #Today's date
week_ago = today - dt.timedelta(days=7) #A week ago from today's date

#------------------------------------------------------------------------------------------------------------------

base_url = "https://api.nytimes.com/svc/search/v2/articlesearch.json" #NYT Article Search API URL 
user_input = int(input(
    "What article would you like to look up similar and recent stories for? (Type the article's number): "))
query_input = word_list[user_input-1][0] #-1 for the user_input because the lists begin with 0 
parameters = {'q': query_input,'api-key': API_KEY} #Parameters of the NYT Article Search API
parameters['begin_date']= (f'{week_ago.year}{week_ago.month}{week_ago.day}') #The date about one week ago
parameters['end_date']= (f'{today.year}{today.month}{today.day}') #Today's date
response = requests.get(base_url,params=parameters) #Request to NYT Article Search API
content = response.json() #Holds the contents from the article search

search_abstract_list = [] #List that will contain the abstracts from the the NYT article search
search_url_list = [] #List that will contain the url from the the NYT article search

counter = 1 #Resets counter
for article in content["response"]["docs"]: #Looks for articles within the listed nested array (docs)
    abstract_blob = TextBlob(article["abstract"]) #Saved as string
    url_blob = TextBlob(article["web_url"]) #Saved as string
    search_abstract_list.append(abstract_blob)
    search_url_list.append(url_blob)
    counter += 1

with open ('related_articles.txt', 'w') as f:
    f.write("Here are some possible related articles based on your choice... ")
    counter = 1 #Resets counter
    for article in content["response"]["docs"]:
        f.write(f"\n{counter}.) {search_abstract_list[counter-1]}") #Prints out article abtracts as numbered list
        f.write(f"\n - {search_url_list[counter-1]}") #Prints out corresponding article URL
        counter += 1