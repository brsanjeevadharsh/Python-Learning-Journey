dsi_board={"HDMI","DSI","USB"}

lvds_board={"LVDS","DSI","USB"}

#Union-Combine all unique values

print(dsi_board | lvds_board)

print(dsi_board.union(lvds_board))

#Intersection-Print Common values.

print(dsi_board & lvds_board)

print(dsi_board.intersection(lvds_board))

#Difference

print(dsi_board-lvds_board) # Items present in first set(dsi_board)only be printed.

print(lvds_board-dsi_board)# Items present in first set(lvds_board)only be printed.

#Symmetric Difference - Values present in either set but not both.

print(lvds_board^dsi_board)

print(dsi_board^lvds_board)

#Subset - <=(.issubset)

required={"USB","Ethernet"}

available={"USB","Ethernet","ADB"}

print(required.issubset(available))

print(available.issuperset(required))

#Normal sets can change where we can add/remove.

#Frozen sets cannot change where we cannot add/remove.

interfaces=frozenset(["USB","Ethernet"])

print(interfaces)



