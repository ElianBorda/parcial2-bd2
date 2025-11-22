eliminar_promedio_muy_bajo = {
    "promedio_academico": { "$lt": 4.0 }
}

eliminar_estudiantes_inactivos = {
    "materias_aprobadas": 0
}

eliminar_tecnicatura_completada = {
    "carrera": "Tecnicatura en Informatica",
    "materias_aprobadas": { "$gte": 40 }
}

eliminar_sin_beca_bajo_rendimiento = {
    "beca": False,
    "promedio_academico": { "$lt": 5.0 },
    "materias_aprobadas": { "$lt": 10 }
}

eliminar_datos_inconsistentes = {
    "$or": [
        { "promedio_academico": { "$gt": 10.0 } },
        { "materias_aprobadas": { "$lt": 0 } },
        { "carrera": { "$exists": False } }
    ]
}

eliminar_estudiantes_antiguos = {
    "materias_aprobadas": { "$gt": 50 }
}

eliminar_biotecnologia_sin_beca = {
    "carrera": "Licenciatura en Biotecnologia",
    "beca": False,
    "promedio_academico": { "$lt": 6.0 }
}

