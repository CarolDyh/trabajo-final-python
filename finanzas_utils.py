
# finanzas_utils.py

def calcular_retorno_diario(precio_actual,precio_anterior):
  retorno = ((precio_actual - precio_anterior) / precio_anterior)*100
  return retorno

def categorizar_volatilidad(desviacion_estandar):
  if desviacion_estandar < 2:
    return "Baja"
  elif desviacion_estandar <= 5:
    return "Media"
  else:
    return "Alta"
