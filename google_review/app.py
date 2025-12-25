import time
import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException
import pandas as pd



def get_data(driver,url):
    """
    This function gets main text, score, and name for each review
    """
    print('Getting data...')
        
    # Find elements containing the reviews
    try:
        review_elements = WebDriverWait(driver, 20).until(
             EC.presence_of_all_elements_located((By.CSS_SELECTOR, '.jftiEf.fontBodyMedium'))
        )
    except Exception as e:
        print(f"Error finding review elements: {e}")
        return []
    
    lst_data = []
    
    print(str(len(review_elements)) + ' records scraped for ' + ' ' + url)
    
    for review in review_elements:
        try:
            name = review.find_element(By.CSS_SELECTOR, '.d4r55').text or 'No name'
            score = review.find_element(By.CSS_SELECTOR, '.kvMYJc').get_attribute("aria-label") or '-'
            text = review.find_element(By.CSS_SELECTOR, '.wiI7pd').text or 'No text'
            park_name = extract_park_name(url)
            #print(park_name)
            
            lst_data.append([park_name, name, text, score[0]])
        except Exception as e:
            print(f"Error extracting data from review: {e}")

    return lst_data

def ifGDRPNotice(driver):
    if 'consent.google.com' in driver.current_url:
        driver.execute_script('document.getElementsByTagName("form")[0].submit()')
    return

def ifPageIsFullyLoaded(driver):
    return driver.execute_script('return document.readyState') != 'complete'

def counter():
    dataStructreType = 1
    try:
        xpath = '//*[@id="QA0Szd"]/div/div/div[1]/div[2]/div/div[1]/div/div/div[2]/div/div[1]/div[2]/div/div[1]/div[2]/span[2]/span/span'
        result = driver.find_element(By.XPATH, xpath).text
    except:
        dataStructreType = 2
        xpath = '//body/div[2]/div[3]/div[8]/div[9]/div/div/div[1]/div[2]/div/div[1]/div/div/div[2]/div/div[1]/div[2]/div/div[1]/div[2]/span[2]/span/span'
        result = driver.find_element(By.XPATH, xpath).text
        
    result = result.replace('(', '').replace(')', '').replace(',', '')
    return int(int(result) / 10) + 1, dataStructreType

def scrolling(counter,driver):
    print('scrolling...')
    xpath = '//body/div[2]/div[3]/div[8]/div[9]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[1]/div[2]/div[last()]'
    scrollable_div = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, xpath)))
    for i in range(counter):
        print('scrolling ' + str(i+1) + ' times' )
        scrollable_div = driver.find_element(By.XPATH, xpath)
        driver.execute_script(
            """
            var xpathResult = document.evaluate('//body/div[2]/div[3]/div[8]/div[9]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[1]/div[2]', document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null);
            var element = xpathResult.singleNodeValue;
            element.scrollTop = element.scrollHeight;
            """,
            scrollable_div
        )
        time.sleep(3)    
        click_all_more_buttons(driver) 

              
def write_to_xlsx(data):
    print('Writing to Excel...')
    cols = ["park name", "name", "comment", "rating"]
    df = pd.DataFrame(data, columns=cols)
    
    file_path = 'output.xlsx'
    
    if os.path.exists(file_path):
        # Append to the existing file
        existing_df = pd.read_excel(file_path, index_col=0)
        new_df = pd.concat([existing_df, df], ignore_index=True)
        new_df.to_excel(file_path)
    else:
        # Write to a new file
        df.to_excel(file_path)
        
    
def click_all_more_buttons(driver):
    try:
        # Check if "More" buttons are present
        more_buttons = WebDriverWait(driver, 20).until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, 'button.w8nwRe.kyuRq'))
        )
        if more_buttons:
            # Loop through each button and click it
            for button in more_buttons:
                try:
                    driver.execute_script("arguments[0].click();", button)
                    print("Clicked a 'More' button")
                except Exception as e:
                    print(f"Error clicking 'More' button: {e}")
        else:
            print("No 'More' buttons found")
    except Exception as e:
        print(f"Error finding 'More' buttons: {e}")

    # Continue with the rest of your code after handling errors
    finally:
        print("Completed checking 'More' buttons, continuing with the rest of the code.")


        
       
def click_more_reviews(driver):
    # Find the element by XPath and click it
    xpath = '//*[@id="QA0Szd"]/div/div/div[1]/div[2]/div/div[1]/div/div/div[62]/div/button/div/span'
    element = driver.find_element(By.XPATH, xpath)
    element.click()

    
    
def extract_reviews(driver):
    # Wait for review elements to be present
    review_elements = WebDriverWait(driver, 20).until(
        EC.presence_of_all_elements_located((By.CSS_SELECTOR, '.jftiEf.fontBodyMedium'))
    )
    
    reviews = []
    
    for review in review_elements:
        try:
            name = review.find_element(By.CSS_SELECTOR, '.d4r55').text or 'No name'
            score = review.find_element(By.CSS_SELECTOR, '.kvMYJc').get_attribute("aria-label") or '-'
            text = review.find_element(By.CSS_SELECTOR, '.wiI7pd').text or 'No text'
            
            reviews.append({
                'name': name,
                'score': score,
                'text': text
            })
        except Exception as e:
            print(f"Error extracting data from review: {e}")
    
    return reviews


def get_review_records_from_url(url):
  
    print('getting records from ' + url)
    driver.get(url)
    
    time.sleep(5)
    
    # Get the HTML content of the page
    #html_content = driver.page_source

    # Save the HTML content to a file
    #with open('page_content.html', 'w', encoding='utf-8') as file:
        #file.write(html_content)
    
    while ifPageIsFullyLoaded(driver):
        time.sleep(5)
        
    ifGDRPNotice(driver)
    
    while ifPageIsFullyLoaded(driver):
        time.sleep(5)
        

    #counter_val, dataStructreType = counter()
    
    
    time.sleep(5)
    
    click_more_reviews(driver)
    
    #scrolling(counter_val,driver)  # Scroll enough to load all reviews
    scrolling(36,driver) #google map now only allow scroll bar to show 360 records
     
    #scrolling(2,driver)  # Scroll enough to load all reviews
    
    #click_all_more_buttons(driver)
    
    # Find elements by class name and print their text content
    #elements = WebDriverWait(driver, 20).until(
    #    EC.presence_of_all_elements_located((By.CSS_SELECTOR, '.jftiEf.fontBodyMedium'))
    #)
    #for element in elements:
    #print(element.text)
        
    #reviews_data = extract_reviews(driver)

    #for review in reviews_data:
        #print(f"Name: {review['name']}")
        #print(f"Score: {review['score']}")
        #print(f"Comment: {review['text']}\n")
    
    data = get_data(driver,url)  
    
    # Get the HTML content of the page
    #html_content = driver.page_source

    # Save the HTML content to a file
    #with open('page_content.html', 'w', encoding='utf-8') as file:
        #file.write(html_content)
    write_to_xlsx(data)
    #clean_driver_session(driver)
    time.sleep(10)
     
    print('Done!')
    
def extract_park_name(url):
    base_url = "https://www.google.com/maps/search/"
    if url.startswith(base_url) and url.endswith("reviews/"):
        park_name = url[len(base_url):-len("reviews/")].replace('+', ' ')
        return park_name
    else:
        return 
        

def clean_driver_session(driver):
    # Delete all cookies
    driver.delete_all_cookies()
    
    # Clear local storage
    driver.execute_script("window.localStorage.clear();")
    
    # Clear session storage
    driver.execute_script("window.sessionStorage.clear();")
    
if __name__ == "__main__":
    print('Starting...')
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")  # show browser or not
    options.add_argument("--lang=en-US")
    options.add_experimental_option('prefs', {'intl.accept_languages': 'en,en_US'})
    DriverPath = r'E:\google_review\Driver\chromedriver.exe'
    driver = webdriver.Chrome(service=Service(DriverPath), options=options)

    # List array with national park names
    national_parks = ["Yellowstone National Park", "Grand Canyon National Park", "Yosemite National Park"]
    #national_parks = ["Yosemite National Park"]
    #national_parks = ["Yellowstone National Park"]

    # Base URL
    base_url = "https://www.google.com/maps/search/"

    # Create URLs array
    urls = [f"{base_url}{park.replace(' ', '+')}+reviews/" for park in national_parks]

    # Print the URLs
   
    for url in urls:
       get_review_records_from_url(url)
    
    print("Completed processing all URLs.")
    # Clean the session
    clean_driver_session(driver)
    driver.quit()
   
       
    
    
