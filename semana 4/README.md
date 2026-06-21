# Sistema de Gestión de Restaurante
**Asignatura:** Programación Orientada a Objetos – Semana 4  
**Estudiante:** CESAR JOEL SANTI GUATATUCA  
**Fecha:** 21 de junio de 2026

---

## 📌 Descripción del sistema
Se trata de un sistema básico desarrollado en Python que permite registrar, almacenar y visualizar información de **productos** (platos, bebidas, artículos disponibles) y **clientes** que visitan el restaurante. Está construido aplicando los principios de la Programación Orientada a Objetos, con el objetivo principal de demostrar la correcta organización modular del código, el uso de clases, objetos, constructores, métodos y la comunicación entre archivos mediante importaciones. No cuenta con menús interactivos ni funcionalidades complejas, ya que su propósito es académico y centrado en la estructura y separación de responsabilidades.

---

## 📁 Estructura del proyecto y explicación
El proyecto sigue la organización obligatoria solicitada, dividida en carpetas y archivos con funciones específicas:
restaurante_app/
├── modelos/│ 
    ├── producto.py│ 
    └── cliente.py
├── servicios/│ 
    └── restaurante.py
├── main.
    pyREADME.md

### ¿Qué hace cada parte?
- **`modelos/`**: Carpeta que contiene las clases que representan las entidades o elementos del negocio:
  - `producto.py`: Define la clase `Producto`, con sus atributos (nombre, categoría, precio) y métodos para mostrar su información. Representa cualquier artículo que se vende en el restaurante.
  - `cliente.py`: Define la clase `Cliente`, con sus datos de identificación (nombre, correo) y métodos para representar su información.
  *En esta carpeta solo se define **qué son** los objetos y qué datos tienen.*

- **`servicios/`**: Carpeta que contiene la lógica y gestión del sistema:
  - `restaurante.py`: Clase `Restaurante`, encargada de administrar las listas de productos y clientes. Aquí están los métodos para agregar nuevos elementos y para mostrar toda la información registrada.
  *Aquí se define **cómo funcionan** las operaciones del sistema.*

- **`main.py`**: Archivo principal y punto de inicio del programa. Se encarga de importar las clases necesarias, crear objetos de prueba, ejecutar las acciones (agregar, mostrar) y coordinar todo el flujo para que se vea el resultado en la consola.

- **`README.md`**: Documentación del proyecto, que explica su funcionamiento, estructura y objetivos.

---

## 🧠 Reflexión: Importancia de modularizar el software y separar responsabilidades
Modularizar un programa significa dividirlo en archivos o módulos pequeños, independientes y organizados, donde cada uno cumple una única función específica. Separar responsabilidades quiere decir que cada parte del sistema se dedica solo a lo que le corresponde: los modelos solo guardan datos, los servicios solo gestionan operaciones, y el archivo principal solo coordina.

Esto es fundamental en el desarrollo de software por varias razones:
1.  **Mantenimiento sencillo:** Si hay un error o se quiere cambiar algo, solo se modifica el archivo correspondiente sin afectar el resto del sistema.
2.  **Claridad y orden:** El código es mucho más fácil de leer, entender y revisar, tanto para quien lo escribe como para otros desarrolladores.
3.  **Reutilización:** Las clases o módulos creados se pueden usar en otros proyectos o partes del sistema sin tener que volver a escribirlos.
4.  **Escalabilidad:** Permite agregar nuevas funciones o ampliar el sistema sin desordenar lo que ya funciona correctamente.

En resumen, modularizar y separar responsabilidades no es solo una regla académica, sino una buena práctica profesional que hace que el software sea limpio, robusto, fácil de mejorar y de calidad.
