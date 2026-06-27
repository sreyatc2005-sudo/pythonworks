class Notification:
    def send(self,message):
        print("sending notification",message)
class Email(Notification):
    def send(self,message):
        print("sending notification via email",message)
class WatsApp(Notification):
    def send(self,message):
        print("sending notification via watsapp",message)
mail_instance = Email()
mail_instance.send("you have an interview tomorrow")
w_instance = WatsApp()
w_instance.send("you have an interview tomorrow")


