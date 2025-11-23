mejor_promedio = [
    {
        '$sort': {
            'promedio_academico': -1
        }
    }, {
        '$limit': 1
    }, 
    {
        '$project': {
            '_id': {"$toString": '$_id'},
            "edad": 1,
            "genero": 1,
            "nacionalidad": 1,
            "inscripcion": 1,
            "turno": 1,
            "materias_aprobadas": 1,
            "promedio_academico": 1,
            "carrera": 1,
            "beca": 1
        }
    }
]

mejor_promedio_informatica = [
    {
        '$match': {
            'carrera': 'Tecnicatura en Informatica'
        }
    }, {
        '$sort': {
            'promedio_academico': -1
        }
    }, {
        '$limit': 1
    },
    {
        '$project': {
            '_id': {"$toString": '$_id'},
            "edad": 1,
            "genero": 1,
            "nacionalidad": 1,
            "inscripcion": 1,
            "turno": 1,
            "materias_aprobadas": 1,
            "promedio_academico": 1,
            "carrera": 1,
            "beca": 1
        }
    }
]

## sin beca

sin_becas = [
    {
        '$match': {
            'beca': False
        }
    },
    {
         '$project': {
            '_id': {"$toString": '$_id'},
            "edad": 1,
            "genero": 1,
            "nacionalidad": 1,
            "inscripcion": 1,
            "turno": 1,
            "materias_aprobadas": 1,
            "promedio_academico": 1,
            "carrera": 1,
            "beca": 1
        }
    }
]

estudiantes_con_beca_de_una_carrera = [
    {
        '$match': {
            'beca': True,
            'carrera': 'Tecnicatura en Informatica'
        }
    },
    {
        '$project': {
            '_id': {"$toString": '$_id'},
            "edad": 1,
            "genero": 1,
            "nacionalidad": 1,
            "inscripcion": 1,
            "turno": 1,
            "materias_aprobadas": 1,
            "promedio_academico": 1,
            "carrera": 1,
            "beca": 1
        }
    }
]

estudiantes_de_una_carrera = [
    {
        '$match': {
            'carrera': 'Tecnicatura en Informatica'
        }
    },
    {
       '$project': {
            '_id': {"$toString": '$_id'},
            "edad": 1,
            "genero": 1,
            "nacionalidad": 1,
            "inscripcion": 1,
            "turno": 1,
            "materias_aprobadas": 1,
            "promedio_academico": 1,
            "carrera": 1,
            "beca": 1
        }
    }
]

estudiantes_de_una_carrera_sin_beca_y_con_promedio_menor_a_5 = [
    {
        '$match': {
            'carrera': 'Tecnicatura en Informatica',
            'beca': False,
            'promedio_academico': {
                '$lt': 5
            }
        }
    },
    {
        '$project': {
            '_id': {"$toString": '$_id'},
            "edad": 1,
            "genero": 1,
            "nacionalidad": 1,
            "inscripcion": 1,
            "turno": 1,
            "materias_aprobadas": 1,
            "promedio_academico": 1,
            "carrera": 1,
            "beca": 1
        }
    }
]

estudiantes_con_beca_con_promedio_mayor_a_7_y_materias_menor_a_20 = [
    {
        '$match': {
            'beca': True,
            'promedio_academico': {
                '$gt': 7
            },
            'materias_aprobadas': {
                '$lt': 20
            }
        }
    },
    {
        '$project': {
            '_id': {"$toString": '$_id'},
            "edad": 1,
            "genero": 1,
            "nacionalidad": 1,
            "inscripcion": 1,
            "turno": 1,
            "materias_aprobadas": 1,
            "promedio_academico": 1,
            "carrera": 1,
            "beca": 1
        }
    }
]