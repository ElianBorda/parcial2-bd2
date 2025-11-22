mejor_promedio_general = { 
    "promedio_academico": { "$gte": 9.5 }
}

mejores_promedios_en_tecnicatura = { 
    "carrera": "Tecnicatura en Informatica",
    "promedio_academico": { "$gte": 8.5 }
}

estudiantes_sin_beca_buen_rendimiento = { 
    "beca": False,
    "promedio_academico": { "$gt": 8.0 },
    "materias_aprobadas": { "$gt": 15 }
}

estudiantes_promedio_bajo_tecnicatura = { 
    "carrera": "Tecnicatura en Informatica",
    "beca": False,
    "promedio_academico": { "$lt": 5 }
}

estudiantes_buen_promedio_pocas_materias = { 
    "beca": False,
    "promedio_academico": { "$gt": 7 },
    "materias_aprobadas": { "$lt": 20 }
}

estudiantes_destacados_tecnicatura = { 
    "carrera": "Tecnicatura en Informatica",
    "promedio_academico": { "$gt": 8.5 },
    "materias_aprobadas": { "$gt": 25 }
}

estudiantes_tecnicatura = { 
    "carrera": "Tecnicatura en Informatica"
}
