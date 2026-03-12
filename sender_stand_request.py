import requests
import configuration
import data

def get_users_table():
    return requests.get(configuration.url + configuration.USERS_TABLE_PATH)

def post_new_user(body):
    print(body)
    return requests.post(configuration.url + configuration.CREATE_USER_PATH,  # inserta la dirección URL completa
                         json=body,  # inserta el cuerpo de solicitud
                         headers=data.headers)  # inserta los encabezados



#def post_products_kids(product_ids):
    #return requests.post(configuration.url + configuration.PRODUCTS_KITS_PATH, json=product_ids, headers=data.headers)
#response = post_products_kids(data.product_ids)
#print(response.status_code)
#print(response.json())



