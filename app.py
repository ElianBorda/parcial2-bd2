from flask import Flask, jsonify 
import aggregates as aggr
import mongodbconfig as mdb

app = Flask(__name__) 

@app.route('/estudiantes', methods=['GET'])
def get_estudiantes(): 
    estudiantes = mdb.get_all_documents("unqestudiantes", "estudiantes")   
    return jsonify(estudiantes) 

@app.route('/estudiantes/analisis', methods=['GET'])
def get_analisis():
    analisis = mdb.get_documents("unqestudiantes", "estudiantes", aggr.analisis_carreras)   
    return jsonify(analisis)

@app.route('/estudiantes/top', methods=['GET'])
def get_top_estudiantes():
    top_estudiantes = mdb.get_documents("unqestudiantes", "estudiantes", aggr.top_por_carrera)
    return jsonify(top_estudiantes)

@app.route('/estudiantes/riesgo', methods=['GET'])
def get_estudiantes_riesgo():
    estudiantes_riesgo = mdb.get_documents("unqestudiantes", "estudiantes", aggr.estudiantes_riesgo)
    return jsonify(estudiantes_riesgo, "application/json; charset=utf-8")

@app.route('/estudiantes/rangos', methods=['GET'])
def get_rangos_promedio():
    rangos_promedio = mdb.get_documents("unqestudiantes", "estudiantes", aggr.rangos_promedio)
    return jsonify(rangos_promedio)

@app.route('/estudiantes/becas', methods=['GET'])
def get_comparacion_becas():
    comparacion_becas = mdb.get_documents("unqestudiantes", "estudiantes", aggr.comparacion_becas)
    return jsonify(comparacion_becas)


if __name__ == '__main__': 
    app.run(debug=True) 
    