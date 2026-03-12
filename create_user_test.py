import sender_stand_request
import data

def get_user_body(first_name):
    current_body = data.user_body.copy()
    current_body["firstName"] = first_name
    return current_body



def possitive_assert(first_name):
    user_body = get_user_body(first_name)
    user_response = sender_stand_request.post_new_user(user_body)
    print(user_response.json())
    assert user_response.status_code == 201
    assert user_response.json()["authToken"] != ""
    # assert (user_response.json()["message"] == 'No se han aprobado todos los parámetros requeridos')
    #assert user_response.json()["message"] == 'Has introducido un nombre de usuario no válido. ' \
                                              #'El nombre solo puede contener letras del alfabeto latino, ' \
                                              #'la longitud debe ser de 2 a 15 caracteres.'
def negative_assert_symbol(first_name):
    user_body = get_user_body(first_name)
    user_response = sender_stand_request.post_new_user(user_body)
    print(user_response.json())
    assert user_response.status_code == 400
    # assert (user_response.json()["message"] == 'No se han aprobado todos los parámetros requeridos')
    assert user_response.json()["message"] == 'Has introducido un nombre de usuario no válido. ' \
                                              'El nombre solo puede contener letras del alfabeto latino, ' \
                                              'la longitud debe ser de 2 a 15 caracteres.'

def negative_assert_no_firstname(first_name):
    user_body = get_user_body(first_name)
    user_response = sender_stand_request.post_new_user(user_body)
    print(user_response.json())
    assert user_response.status_code == 400
    #assert (user_response.json()["message"] == 'No se han aprobado todos los parámetros requeridos')
    #assert user_response.json()["message"] == 'Has introducido un nombre de usuario no válido. '\
                                              #'El nombre solo puede contener letras del alfabeto latino, '\
                                              #'la longitud debe ser de 2 a 15 caracteres.'
    #assert user_response.status_code == 400
    #assert user_response.json()["code"] == 400
    #assert user_response.json()["message"] == "Has introducido un nombre de usuario no válido. " \
                                         #"El nombre solo puede contener letras del alfabeto latino, " \
                                         #"la longitud debe ser de 2 a 15 caracteres."

    #users_table_response = sender_stand_request.get_users_table()
    #str_body = user_body['firstName'] + "," + user_body['phone'] + "," \
    #+ user_body['address'] + ",,," + user_body['authToken']
    #assert users_table_response.text.count(str_body) == 1

def test_create_user_15_letter_in_first_name_get_success_response():
    print("Ejecutando prueba 1")
    possitive_assert("Aaaaaaaaaaaaaaa")
    print("prueba 1 ejecutada exitosamente!")

def test_create_user_2_letter_in_first_name_get_success_response():
    print("Ejecutando prueba 2")
    possitive_assert("Aa")
    print("prueba 2 ejecutada exitosamente!")

def test_create_user_1_letter_in_first_name_get_error_response():
    print("Ejecutando prueba 3")
    negative_assert_symbol("A")
    print("prueba 3 ejecutada exitosamente!")

def test_create_user_16_letter_in_first_name_get_error_response():
    print("Ejecutando prueba 4")
    negative_assert_symbol("Aaaaaaaaaaaaaaaa")
    print("prueba 4 ejecutada exitosamente!")

def test_create_user_has_space_in_first_name_get_error_response():
    print("Ejecutando prueba 5")
    negative_assert_symbol("A aa")
    print("prueba 5 ejecutada exitosamente!")

def test_create_user_has_special_symbol_in_first_name_get_error_response():
    print("Ejecutando prueba 6")
    negative_assert_symbol("//")
    print("prueba 6 ejecutada exitosamente!")

def test_create_user_has_number_in_first_name_get_error_response():
    print("Ejecutando prueba 7")
    negative_assert_symbol("123")
    print("prueba 7 ejecutada exitosamente!")

def test_create_user_no_first_name_get_error_response():
    print("Ejecutando prueba 8")
    negative_assert_no_firstname()
    print("prueba 8 ejecutada exitosamente!")

def test_create_user_empty_first_name_get_error_response():
    print("Ejecutando prueba 9")
    negative_assert_no_firstname("")
    print("prueba 9 ejecutada exitosamente!")

def test_create_user_number_type_first_name_get_error_response():
    print("Ejecutando prueba 10")
    negative_assert_no_firstname(12)
    print("prueba 10 ejecutada exitosamente!")