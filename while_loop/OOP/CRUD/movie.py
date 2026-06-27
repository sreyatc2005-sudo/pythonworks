class Movie:
    def __init__(self):
        self.films=[]
    def post(self,**kwargs):
        self.films.append(kwargs)
        print("movie has been added")
    def get(self):
        print(self.films)
    def retrieve(self,id=None):
        data =[m for m in self.films if m["id"]==id]
        print(data)
    def put(self,id=None,**kwargs):
        movie = [m for m in self.films if m["id"]==id][0]
        movie.update(kwargs)
        print("movie has been updated....")
    def delete(self, id=None):
        movie = [m for m in self.films if m["id"] == id][0]
        self.films.remove(movie)
        print("movie has been deleted....")
Movie_instance = Movie()
Movie_instance.post(id=1,title="kgf",genre="action",language="telungu",runtime=160)
Movie_instance.post(id=2,title="kgf2",genre="action",language="telungu",runtime=160)
Movie_instance.post(id=3,title="drishyam",genre="drama",language="malayalam",runtime=120)
Movie_instance.put(id=3,genre="thriller",runtime=140)
Movie_instance.delete(id=3)
Movie_instance.get()
Movie_instance.retrieve(2)