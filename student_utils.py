def get_grade(pass_marks,avg):
  if avg<pass_marks:
    return "F"
  elif avg>pass_marks and avg<=50:
    return "E"
  elif avg>50 and avg<=60:
    return "D"
  elif avg>60 and avg<=70:
    return "C"
  elif avg>70 and avg<=80:
    return "B"
  elif avg>80 and avg<90:
    return "A"
  else:
    return "O"
  

def calculate_average(*marks):
  avg = sum(marks)//len(marks)
  return avg