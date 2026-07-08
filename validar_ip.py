def es_ip_valida(ip):
    """
    Verifica si una cadena de texto es una dirección IPv4 válida.
    """
    # Separa la cadena por los puntos
    partes = ip.split('.')
    
    # Una dirección IPv4 debe tener exactamente 4 octetos
    if len(partes) != 4:
        return False
        
    for parte in partes:
        # Verifica que solo sean números y que no esté vacío
        if not parte.isdigit():
            return False
            
        # Controla los ceros a la izquierda (ej. "01" es inválido, pero "0" es válido)
        if len(parte) > 1 and parte.startswith('0'):
            return False
            
        # Valida que el valor entero esté en el rango de 0 a 255
        if int(parte) < 0 or int(parte) > 255:
            return False
            
    return True