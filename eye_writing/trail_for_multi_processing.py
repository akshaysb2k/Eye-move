x='on'
myVars = {'x':x}
exec(open('process_to_communicate.py').read(), myVars)
print('after calling the function')