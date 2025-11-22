actualizar_beca =  { 
    "$set": { "beca": True }
} 

incrementar_promedio = { 
    "$inc": { "promedio_academico": 0.3 }
}

hacer_regular_estudiantes = { 
    "$set": { 
      "promedio_academico": 6.0,
      "materias_aprobadas": { "$min": [10, "$materias_aprobadas"] }
    }
}

cambiar_carrera = {
    "$set": { "carrera": "Licenciatura en Informatica" }
}

incrementar_materias_aprobadas = {
    "$inc": { "materias_aprobadas": 2 }
}