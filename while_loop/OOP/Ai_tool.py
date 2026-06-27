class AItool:
    vendor:str
    model:str

    def chat(self):
        print("ai model chatting....")
    def image_generation(self):
        print("ai model image generation....") 
gpt = AItool()
gpt.chat()
claude = AItool()
claude.image_generation()
