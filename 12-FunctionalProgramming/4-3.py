final_grades=[3.0,5.0,2.0,3.5,4.0,4.0,3.5,2.0,4.0,2,0]
positive_grades=list(filter(lambda x:x>2.0, final_grades))
a_mean= list(sum(lambda y: y,positive_grades))
print(a_mean)
#COŚ ŹLE