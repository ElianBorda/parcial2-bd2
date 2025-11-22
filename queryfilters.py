mejor_promedio = [
    {
        '$sort': {
            'promedio_academico': -1
        }
    }, {
        '$limit': 1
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
    }
]

## sin beca

sin_becas = [
    {
        '$match': {
            'beca': False
        }
    }
]

estudiantes_con_beca_de_una_carrera = [
    {
        '$match': {
            'beca': True,
            'carrera': 'Tecnicatura en Informatica'
        }
    }
]

estudiantes_de_una_carrera = [
    {
        '$match': {
            'carrera': 'Tecnicatura en Informatica'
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
    }
]