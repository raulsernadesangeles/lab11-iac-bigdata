1. ¿Por qué crear el Glue Job con Terraform es preferible a aws glue create-job en este curso?
Porque Terraform permite definir y administrar la infraestructura mediante código, facilitando su reproducción y control.

2. ¿Qué diferencia existe entre un Glue Job y un Glue JobRun?
Glue Job es el trabajo configurado; Glue JobRun es una ejecución específica de ese trabajo.

3. ¿Por qué SUCCEEDED en Floci no demuestra que PySpark transformó los datos?
Porque solo indica que la operación fue aceptada o finalizada por Floci, no necesariamente que PySpark procesó correctamente los datos.

4. ¿Qué responsabilidad cumple script_location dentro del Job?
Indica la ubicación del archivo Python que contiene el código que ejecutará el Glue Job.

5. ¿Qué evidencia demuestra que Terraform administra el Glue Job?
El archivo .tf que define el Job y el resultado de terraform plan o terraform apply.

6. ¿Cuál es la diferencia entre un archivo Parquet y una tabla Iceberg?
Parquet es un formato de almacenamiento de datos; Iceberg es un formato de tabla que administra archivos, metadatos e historial de cambios.

7. ¿Qué papel cumplen metadata.json, manifest list y manifest file?
Organizan los metadatos de Iceberg: metadata.json describe la tabla, manifest list identifica los manifiestos y manifest file registra los archivos de datos.

8. ¿Por qué metadata_location puede cambiar después de un nuevo commit Iceberg?
Porque cada nuevo commit genera una nueva versión de los metadatos de la tabla.

9. ¿Por qué no conviene tratar metadata_location como un valor Terraform permanente en este diseño?
Porque cambia con las actualizaciones de Iceberg y Terraform podría mantener una referencia desactualizada.

10. ¿Cuál es la diferencia entre historial de consultas Athena e historial/snapshots Iceberg?
Athena registra las consultas ejecutadas; Iceberg registra las versiones y cambios realizados en los datos de la tabla.

11. ¿Qué cambiaría si este laboratorio se ejecutara sobre AWS real?
Se utilizarían los servicios reales de AWS, con permisos IAM, costos, configuración de red y recursos en la nube.

12. ¿Cómo conecta este laboratorio IaC, operación y consumo en el trabajo de un Data Engineer?
IaC permite crear la infraestructura, la operación ejecuta los procesos de transformación y el consumo permite consultar y analizar los datos mediante Athena.