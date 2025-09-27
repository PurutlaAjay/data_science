suv_1={'Emp_5','Emp_1','Emp_3'}
suv_2={'Emp_1','Emp_4','Emp_6'}
print(suv_1.union(suv_2))#union
print(suv_1.intersection(suv_2))#intersection
print(suv_1.isdisjoint(suv_2))#check disjoint or not
print(suv_1.issubset(suv_2))#check if subset or not
print(suv_1.issuperset(suv_2))#check if superset or not
print(suv_1.symmetric_difference(suv_2))#ont common
print(list(suv_1))
print(list(suv_2))
