def konversi_suhu(nilai, dari, ke):
    dari = dari.lower()
    ke = ke.lower()

    satuan_valid = ("c", "f", "k")
    if dari not in satuan_valid or ke not in satuan_valid:
        return "Error: satuan harus C/F/K"

    if dari == "k" and nilai < 0:
        return "Error: Kelvin tidak boleh negatif"

    # ubah ke Celsius dulu
    if dari == "c":
        c = nilai
    elif dari == "f":
        c = (nilai - 32) * 5/9
    elif dari == "k":
        c = nilai - 273.15

    # konversi ke tujuan
    if ke == "c":
        return c
    elif ke == "f":
        return (c * 9/5) + 32
    elif ke == "k":
        if c + 273.15 < 0:
            return "Error: Kelvin tidak boleh negatif"
        return c + 273.15

    elif ke == "f":
        return (c * 9/5) + 32
    elif ke == "k":
        if c + 273.15 < 0:
            return "Error: Kelvin tidak boleh negatif"
        return c + 273.15
