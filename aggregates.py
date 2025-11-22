analisis_carreras = [
    {
        '$group': {
            '_id': '$carrera',
            'total': {'$sum': 1},
            'promedio': {'$avg': '$promedio_academico'},
            'con_beca': {'$sum': {'$cond': ['$beca', 1, 0]}}
        }
    },
    {
        '$sort': {'promedio': -1}
    }
]

rangos_promedio = [
    {
        '$bucket': {
            'groupBy': '$promedio_academico',
            'boundaries': [1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0, 10.1],
            'output': {
                'count': {'$sum': 1}
            }
        }
    },
    {
        '$sort': {'_id': 1}
    }
]

top_por_carrera = [
    {
        '$sort': {'carrera': 1, 'promedio_academico': -1}
    },
    {
        '$group': {
            '_id': '$carrera',
            'mejor_estudiante': {'$first': '$$ROOT'}
        }
    },
    {
        '$replaceRoot': {'newRoot': '$mejor_estudiante'}
    },
    {
        '$project': {
            '_id': {'$toString': '$_id'},
            'carrera': 1,
            'promedio_academico': 1,
            'materias_aprobadas': 1,
            'beca': 1
        }
    }
]

estudiantes_riesgo = [
    {
        '$match': {
            '$or': [
                {'promedio_academico': {'$lt': 7.0}},
                {'materias_aprobadas': {'$lt': 10}}
            ]
        }
    },
    {
        '$project': {
            '_id': {'$toString': '$_id'},
            'carrera': 1,
            'promedio_academico': 1,
            'materias_aprobadas': 1,
            'beca': 1
        }
    }
]

comparacion_becas = [
    {
        '$group': {
            '_id': '$beca',
            'total': {'$sum': 1},
            'promedio': {'$avg': '$promedio_academico'},
            'materias_promedio': {'$avg': '$materias_aprobadas'}
        }
    }
]