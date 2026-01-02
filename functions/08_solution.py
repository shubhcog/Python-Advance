def print_kwargs(**kwargs):
    for k,v in kwargs.items():
        print(f"{k}: {v}")

print_kwargs(name='shaktiman', power=3)
print_kwargs(name='kiran')