from Base.Base import Base
from selenium.webdriver.common.by import By
class Page(Base):
    home=(By.ID,'chat-textarea')




    def login(self):
        self.send_keys(self.home,'接口测试')
        self.keys(self.home)





