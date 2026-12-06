# modules used
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
import time
from Jarvis import speak
from Jarvis import listen

# function to retrieve account info
def account_info():
    with open('account_info.txt', 'r') as f:
        info = f.read().split()
        email = info[0]
        password = info[1]
    return email, password

email, password = account_info()

speak("What should i post?")
twitter_post = listen().lower()
tweet = twitter_post

options = Options()
options.add_argument("start-maximized")
driver = webdriver.Chrome(options=options)
# to open twitter
driver.get("https://twitter.com/login")

email_xpath = '//*[@id="layers"]/div/div/div/div/div/div/div[2]/div[2]/div/div/div[2]/div[2]/div/div/div/div[5]/label/div/div[2]/div/input'
next_xpath = '//*[@id="layers"]/div/div/div/div/div/div/div[2]/div[2]/div/div/div[2]/div[2]/div/div/div/div[6]/div'
verify_xpath = '//*[@id="layers"]/div/div/div/div/div/div/div[2]/div[2]/div/div/div[2]/div[2]/div[1]/div/div[2]/label/div/div[2]/div/input'
go_xpath = '//*[@id="layers"]/div/div/div/div/div/div/div[2]/div[2]/div/div/div[2]/div[2]/div[2]/div/div/div/div/div'
password_xpath = '//*[@id="layers"]/div/div/div/div/div/div/div[2]/div[2]/div/div/div[2]/div[2]/div[1]/div/div/div[3]/div/label/div/div[2]/div[1]/input'
login_xpath = '//*[@id="layers"]/div/div/div/div/div/div/div[2]/div[2]/div/div/div[2]/div[2]/div[2]/div/div[1]/div/div/div/div'

time.sleep(15)
# to login
driver.find_element('xpath', email_xpath).send_keys(email)
time.sleep(1)
driver.find_element('xpath', next_xpath).click()
time.sleep(2)
driver.find_element('xpath', verify_xpath).send_keys('JarvisRudra')
time.sleep(1)
driver.find_element('xpath', go_xpath).click()
time.sleep(2)
driver.find_element('xpath', password_xpath).send_keys(password)
time.sleep(1)
driver.find_element('xpath', login_xpath).click()
# to tweet
tweet_xpath = '//*[@id="react-root"]/div/div/div[2]/header/div/div/div/div[1]/div[3]/a/div'
message_xpath = '//*[@id="layers"]/div[2]/div/div/div/div/div/div[2]/div[2]/div/div/div/div[3]/div[2]/div[1]/div/div/div/div/div[2]/div[1]/div/div/div/div/div/div[2]/div/div/div/div/label/div[1]/div/div/div/div/div/div[2]/div/div/div/div'
post_xpath = '//*[@id="layers"]/div[2]/div/div/div/div/div/div[2]/div[2]/div/div/div/div[3]/div[2]/div[1]/div/div/div/div/div[2]/div[3]/div/div/div[2]/div[4]/div'

time.sleep(15)
driver.find_element('xpath', tweet_xpath).click()
time.sleep(1)
driver.find_element('xpath', message_xpath).send_keys(tweet)
time.sleep(3)
driver.find_element('xpath', post_xpath).click()
# to keep twitter open
# while True:
#    pass
