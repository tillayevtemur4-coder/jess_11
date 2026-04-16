def doira_yuzi(R):
    Pi = 3.1415
    return Pi * (R**2)

# 3 ta doira uchun sinov
radiuslar = [3, 5, 10]
for r in radiuslar:
    print(f"R={r} bo'lganda yuzi: {doira_yuzi(r)}")