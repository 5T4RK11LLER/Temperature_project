import ssl
import paho.mqtt.client as mqtt

client_HIVEMQ = {
    "CLIENT_ID": "Temperature_subscriber",
    "URL_BROKER": "cac783c4c830414e8f9d428ffe405933.s1.eu.hivemq.cloud",
    "PORT": 8883,
    "USER": "Teresa",
    "PASSWORD": "4t4l4Tete*6"
}

def on_connect(client, userdata, flags, reason_code, properties):
    if reason_code == 0:
        print("Conectado exitosamente")
        client.subscribe("sensor/#")
    else:
        print("Error de conexion: {}".format(reason_code))

def on_message(client, userdata, message):
    print("Topic: {} ".format(message.topic))
    print("Mensaje: {}ºC".format(message.payload.decode()))

def define_client_user_url_port():
    #Definicion del cliente y la version de la API
    client = mqtt.Client(
        client_id=client_HIVEMQ["CLIENT_ID"],
        callback_api_version=mqtt.CallbackAPIVersion.VERSION2
    )
    #Definicion del usuario y su contraseña de acceso en HiveMQ (Los privilegios se setean en la pagina de HiveMq)
    client.username_pw_set(client_HIVEMQ["USER"], client_HIVEMQ["PASSWORD"])

    #Definicion de la url del broker y el puerto
    client.connect(client_HIVEMQ["URL_BROKER"], client_HIVEMQ["PORT"])
    return client

def conect_client(client):
    #Definicion del protocolo
    client.tls_set(tls_version=ssl.PROTOCOL_TLS)

    #Definicion del estado de conexion y el mensaje a recibir
    client.on_connect = on_connect
    client.on_message = on_message

    client.loop_forever()

def main():
    client = define_client_user_url_port()
    conect_client(client)

if __name__ == "__main__":
    main()