import requests
import urllib.parse

route_url = "https://graphhopper.com/api/1/route?"

key = "668cae31-befc-4d51-a5d2-2c5833003cdf"


def geocoding(location, key):
    while location == "":
        location = input("Enter the location again: ")

    geocode_url = "https://graphhopper.com/api/1/geocode?"
    url = geocode_url + urllib.parse.urlencode({"q": location, "limit": "1", "key": key, "locale": "es"})

    replydata   = requests.get(url)
    json_data   = replydata.json()
    json_status = replydata.status_code

    if json_status == 200 and len(json_data["hits"]) != 0:
        json_data = requests.get(url).json()
        lat   = json_data["hits"][0]["point"]["lat"]
        lng   = json_data["hits"][0]["point"]["lng"]
        name  = json_data["hits"][0]["name"]
        value = json_data["hits"][0]["osm_value"]

        country = json_data["hits"][0]["country"] if "country" in json_data["hits"][0] else ""
        state   = json_data["hits"][0]["state"]   if "state"   in json_data["hits"][0] else ""

        if len(state) != 0 and len(country) != 0:
            new_loc = name + ", " + state + ", " + country
        elif len(state) != 0:
            new_loc = name + ", " + country
        else:
            new_loc = name

        print("Geocoding API URL for " + new_loc + " (Location Type: " + value + ")\n" + url)

    else:
        lat     = "null"
        lng     = "null"
        new_loc = location
        if json_status != 200:
            print("Geocode API status: " + str(json_status) + "\nError message: " + json_data["message"])

    return json_status, lat, lng, new_loc


while True:
    print("\n+++++++++++++++++++++++++++++++++++++++++++++")
    print("Perfiles de vehículos disponibles en Graphhopper:")
    print("+++++++++++++++++++++++++++++++++++++++++++++")
    print("car (auto), bike (bicicleta), foot (a pie)")
    print("+++++++++++++++++++++++++++++++++++++++++++++")

    profile = ["car", "bike", "foot"]
    #profile = ["auto", "bicicleta", "Caminando"]
    vehicle = input("Ingrese un perfil de vehículo de la lista de arriba (o 'salir'): ")

    if vehicle == "quit" or vehicle == "s" or vehicle == "salir":
        break
    elif vehicle in profile:
        vehicle = vehicle
    else:
        vehicle = "auto"
        print("No se ingresó un perfil de vehículo válido. Usando el perfil de auto (car).")
        #print("No valid vehicle profile was entered. Using the car profile.")

    loc1 = input("Ubicación de inicio (o 'salir'): ")
    #loc1 = input("Starting Location: ")
    if loc1 == "quit" or vehicle == "s" or vehicle == "salir":
        break

    orig = geocoding(loc1, key)

    loc2 = input("Destino (o 'salir'): ")
    #loc2 = input("Destination: ")
    if loc2 == "quit" or vehicle == "s" or vehicle == "salir":
        break

    dest = geocoding(loc2, key)

    print("=================================================")

    if orig[0] == 200 and dest[0] == 200:
        op = "&point=" + str(orig[1]) + "%2C" + str(orig[2])
        dp = "&point=" + str(dest[1]) + "%2C" + str(dest[2])

        paths_url    = route_url + urllib.parse.urlencode({"key": key, "vehicle": vehicle, "locale": "es"}) + op + dp
        paths_status = requests.get(paths_url).status_code
        paths_data   = requests.get(paths_url).json()

        #print("Routing API Status: " + str(paths_status) + "\nRouting API URL:\n" + paths_url)
        print("Estado de la API de Enrutamiento: " + str(paths_status) + "\nURL de la API de Enrutamiento:\n" + paths_url)
        print("=================================================")
        print("Indicaciones desde " + orig[3] + " a " + dest[3] + " en " + vehicle)
        #print("Directions from " + orig[3] + " to " + dest[3] + " by " + vehicle)
        print("=================================================")

        if paths_status == 200:
            miles = (paths_data["paths"][0]["distance"]) / 1000 / 1.61
            km    = (paths_data["paths"][0]["distance"]) / 1000
            sec   = int(paths_data["paths"][0]["time"] / 1000 % 60)
            min   = int(paths_data["paths"][0]["time"] / 1000 / 60 % 60)
            hr    = int(paths_data["paths"][0]["time"] / 1000 / 60 / 60)

            print("Distancia recorrida {0:.1f} miles / {1:.1f} km".format(miles, km))
            print("Duración del viaje: {0:02d}:{1:02d}:{2:02d}".format(hr, min, sec))
            print("=================================================")

            for each in range(len(paths_data["paths"][0]["instructions"])):
                path     = paths_data["paths"][0]["instructions"][each]["text"]
                distance = paths_data["paths"][0]["instructions"][each]["distance"]
                print("{0} ( {1:.1f} km / {2:.1f} miles )".format(
                    path, distance / 1000, distance / 1000 / 1.61))

            print("=================================================")

        else:
            print("Mensaje de error: " + paths_data["message"])            
            #print("Error message: " + paths_data["message"])
            print("*************************************************")

