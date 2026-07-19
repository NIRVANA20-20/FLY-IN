data = "walid : 23 ans [jobe:none, City:Meknes]"

colon_index = data.index(":")
index_left_bracket = data.index("[")
index_right_bracket = data.rindex("]")
index_right_bracket = 0

print(data[:colon_index])
