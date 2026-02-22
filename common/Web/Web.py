from playwright.sync_api import sync_playwright
import re

def get_attr(web, action_name):
         return web.action_dict.get(action_name)
     

class Web:
    def __init__(self):
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch( headless=False,  slow_mo=2000)
        self.context = self.browser.new_context()
        self.page = self.context.new_page()
        #函数字典
        self.action_dict = {
            'click': self.page.click,
            'goto': self.page.goto,
            'fill': self.page.fill
        }
            
    def close(self):
        self.browser.close()
    
    
    
    