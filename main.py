import mongodbconfig as mdb
import queryfilters as qf
import querysupdate as qup
import querysupdatefilters as qupf
import querysdelete as qud
import generatordata as gd
import aggregates as aggr
import datapandas as dp

##iniciar


def config():
    print(mdb.list_databases())
    print(mdb.get_database("unqestudiantes"))
    print(mdb.get_collection("unqestudiantes", "estudiantes"))
    print(mdb.get_all_documents("unqestudiantes", "estudiantes"))
    
def querys(): 
    print(mdb.get_documents("unqestudiantes", "estudiantes", aggr.analisis_carreras)) 
    print(mdb.get_documents("unqestudiantes", "estudiantes", aggr.rangos_promedio))
    print(mdb.get_documents("unqestudiantes", "estudiantes", aggr.top_por_carrera))
    print(mdb.get_documents("unqestudiantes", "estudiantes", aggr.estudiantes_riesgo))
    print(mdb.get_documents("unqestudiantes", "estudiantes", aggr.comparacion_becas))

def filters(): 
    mdb.clean_print(mdb.get_documents("unqestudiantes", "estudiantes", qf.mejor_promedio))
    mdb.clean_print(mdb.get_documents("unqestudiantes", "estudiantes", qf.mejor_promedio_informatica))
    mdb.clean_print(mdb.get_documents("unqestudiantes", "estudiantes", qf.sin_becas))
    mdb.clean_print(mdb.get_documents("unqestudiantes", "estudiantes", qf.estudiantes_con_beca_de_una_carrera))
    mdb.clean_print(mdb.get_documents("unqestudiantes", "estudiantes", qf.estudiantes_de_una_carrera))
    mdb.clean_print(mdb.get_documents("unqestudiantes", "estudiantes", qf.estudiantes_de_una_carrera_sin_beca_y_con_promedio_menor_a_5))
    mdb.clean_print(mdb.get_documents("unqestudiantes", "estudiantes", qf.estudiantes_con_beca_con_promedio_mayor_a_7_y_materias_menor_a_20))

def updates(): 
    
    print(mdb.update_documents("unqestudiantes", "estudiantes", qupf.mejor_promedio_general, qup.actualizar_beca)) 
    print(mdb.update_documents("unqestudiantes", "estudiantes", qupf.mejores_promedios_en_tecnicatura, qup.incrementar_promedio)) 
    print(mdb.update_documents("unqestudiantes", "estudiantes", qupf.estudiantes_promedio_bajo_tecnicatura, qup.hacer_regular_estudiantes))
    print(mdb.update_documents("unqestudiantes", "estudiantes", qupf.estudiantes_destacados_tecnicatura, qup.incrementar_materias_aprobadas))
    print(mdb.update_documents("unqestudiantes", "estudiantes", qupf.estudiantes_tecnicatura, qup.cambiar_carrera))
    print(mdb.update_documents("unqestudiantes", "estudiantes", qupf.estudiantes_promedio_bajo_tecnicatura, qup.actualizar_beca))
    print(mdb.update_documents("unqestudiantes", "estudiantes", qupf.estudiantes_buen_promedio_pocas_materias, qup.incrementar_materias_aprobadas))
    
    
def deletes():
    print(mdb.delete_documents("unqestudiantes", "estudiantes", qud.eliminar_promedio_muy_bajo))
    print(mdb.delete_documents("unqestudiantes", "estudiantes", qud.eliminar_estudiantes_inactivos))
    print(mdb.delete_documents("unqestudiantes", "estudiantes", qud.eliminar_tecnicatura_completada))
    print(mdb.delete_documents("unqestudiantes", "estudiantes", qud.eliminar_sin_beca_bajo_rendimiento))
    print(mdb.delete_documents("unqestudiantes", "estudiantes", qud.eliminar_datos_inconsistentes))
    print(mdb.delete_documents("unqestudiantes", "estudiantes", qud.eliminar_estudiantes_antiguos))
    print(mdb.delete_documents("unqestudiantes", "estudiantes", qud.eliminar_biotecnologia_sin_beca))

def generate_and_import():
    gd.generate_dataset(1000)
    mdb.import_dataset("unqestudiantes", "estudiantes", "estudiantesunq.json")

if __name__ == "__main__":
    
    print (dp.get_grouped_by_career(mdb.get_all_documents("unqestudiantes", "estudiantes"), "promedio_academico"))
    
    # dp.load_data(mdb.get_all_documents("unqestudiantes", "estudiantes"))
    
    
    
    # mdb.clean_print(mdb.get_all_documents("unqestudiantes", "estudiantes"))
    # mdb.delete_all_documents("unqestudiantes", "estudiantes")
    # config()
    # filters()
    # updates()
    # deletes()
    # generate_and_import()
    # querys()
    # dp.load_data(mdb.get_documents_no_serialized("unqestudiantes", "estudiantes", []))
    
      
    
    # gd.generate_dataset(100)