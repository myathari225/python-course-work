from abc import ABC, abstractmethod
class Social_media(ABC):
    @abstractmethod
    def calls(self):
        pass
    @abstractmethod
    def msgs(self):
        pass
    @abstractmethod
    \
    def settings(self):
        pass
class whatsapp(Social_media):
    def calls(self):
        print("whatsapp calls")
    def msgs(self):
        print("whatsapp msgs")
    def settings(self):
        print("whatsapp settings")
    def community(self):
        print("whatsapp community")
class insta(Social_media):
    def calls(self):
        print("insta calls")
    def msgs(self):
        print("insta msgs")
    def status(self):
        print("insta story")
    def settings(self):
        print("insta settings")
    def reels(self):
        print("insta reels")
    def posts(self):
        print("insta posts")
    def followers(self):
        print("insta followers")
whatsapp=whatsapp()
insta=insta()
whatsapp.calls()
insta.msgs()
insta.followers()        


