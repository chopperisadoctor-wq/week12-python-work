stall=("Pickle Stall", "Block A", 5)
stall_list=list(stall)
stall_list[1]="Block C"
update_list=tuple(stall_list)
print(update_list)