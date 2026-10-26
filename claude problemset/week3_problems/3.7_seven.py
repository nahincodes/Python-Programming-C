name = "mohammad abdul karim"
words = name.split()              # ['mohammad', 'abdul', 'karim']
initials = ".".join([w[0].upper() for w in words])
print(initials)   # Output: M.A.K
# Turn a full name like "mohammad abdul karim" into initials M.A.K.