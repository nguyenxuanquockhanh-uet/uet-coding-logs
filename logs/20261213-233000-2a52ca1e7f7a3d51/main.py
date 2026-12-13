
danh_sach_chuoi = input().split()
dem_chuoi = {}
for chuoi in danh_sach_chuoi:
    if chuoi in dem_chuoi:
        dem_chuoi[chuoi] += 1  
    else:
        dem_chuoi[chuoi] = 1   
print(dem_chuoi)