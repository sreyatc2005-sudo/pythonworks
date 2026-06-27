movie = {
    "kgf":10,
    "arm":9,
    "abcd":7,
    "bahubali":9,
    "vazha1":8,
    "vazha2":10
}

rating =  [k for k,v in movie.items() if v>8]
print(rating)
