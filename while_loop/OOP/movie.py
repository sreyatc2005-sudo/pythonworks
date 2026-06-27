class Movie :
    name : str
    language : str
    director : str
    run_time : int
    genre : str

    def set_attrs(self,name,language,director,runtime,genre):
        self.name = name
        self.language = language
        self.director = director
        self.runtime = runtime
        self.genre = genre
    def display_attrs(self):
        print(self.name,self.language,self.director,self.runtime,self.genre)


movie1 = Movie()
movie2 = Movie()

movie1.set_attrs("Emily in Paris","English","Andrew Fleming",2,"romantic comedy - workplace dramedy")
movie2.set_attrs("Made in Korea","korean","Ra.Karthik",2,"coming-of-age-comedy drama")

movie1.display_attrs()





# class Movie :
#     name : str
#     language : str
#     director : str
#     run_time : int
#     genre : str

#     def __init__(self,name,language,director,runtime,genre):
#         self.name = name
#         self.language = language
#         self.director = director
#         self.runtime = runtime
#         self.genre = genre
#     def display_attrs(self):
#         print(self.name,self.language,self.director,self.runtime,self.genre)




# movie1 = Movie("Emily in Paris","English","Andrew Fleming",2,"romantic comedy - workplace dramedy")
# movie2 = Movie("Made in Korea","korean","Ra.Karthik",2,"coming-of-age-comedy drama")

# movie1.display_attrs()
# movie2.display_attrs()





