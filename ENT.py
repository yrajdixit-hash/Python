def max_visted_speciality(patient_medical_speciality_list,medical_speciality):
    speciality_count = {}

    for i in range(1,len(patient_medical_speciality_list),2):
        speciality = patient_medical_speciality_list[i]

        if speciality in speciality_count:
            speciality_count[speciality] +=1
        else:
            speciality_count[speciality] =1

    max_speciality = max(speciality_count,key= speciality_count)
    