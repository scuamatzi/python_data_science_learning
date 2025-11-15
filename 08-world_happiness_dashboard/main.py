from flask import Flask, render_template, request
import pandas as pd
import glob
import folium

app = Flask(__name__)

archivos_csv = glob.glob("./assets/happiness-dataset/*.csv")
datos = []

renombres = {
    "Country or region": "Country",
    "Country Region": "Country",
    "Happiness Score": "Score",
    "Happiness.Score": "Score",
}

for archivo in archivos_csv:
    anio = archivo.split(".")[1].split("/")[3]
    df = pd.read_csv(archivo)

    df.rename(
        columns={k: v for k, v in renombres.items() if k in df.columns}, inplace=True
    )

    if {"Country", "Score"}.issubset(df.columns):
        df["Año"] = int(anio)
        datos.append(df)

datos = pd.concat(datos, ignore_index=True)
datos = datos.dropna(subset=["Score"])


@app.route("/", methods=["GET"])
def index():
    anio = request.args.get("anio", "2019")
    datos_filtrados = datos[datos["Año"] == int(anio)]

    columna_valor = "Score"
    titulo_leyenda = "Puntuación de felicidad"

    # Crear mapa base
    m = folium.Map(location=[20, 0], zoom_start=2)

    choropleth = folium.Choropleth(
        geo_data="./assets/world.geojson",
        name="choropleth",
        data=datos_filtrados,
        columns=["Country", columna_valor],
        key_on="feature.properties.name",
        # fill_color="YlGnBu",
        fill_color="RdYlGn",
        fill_opacity=0.7,
        line_opacity=0.4,
        # nan_fill_color="lightgray",
        nan_fill_color="black",
        nan_fill_opacity=0.6,
        legend_name=titulo_leyenda,
    ).add_to(m)

    # Etiquetes emergentes
    folium.GeoJson(
        "./assets/world.geojson",
        name="Labels",
        tooltip=folium.GeoJsonTooltip(fields=["name"], aliases=["Pais:"], sticky=False),
    ).add_to(m)

    map_html = m._repr_html_()
    return render_template("index.html", map=map_html, anio=anio)


if __name__ == "__main__":
    app.run(debug=True)
