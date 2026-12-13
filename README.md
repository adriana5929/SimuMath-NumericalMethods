# SimuMath - Numerical Methods

![Python](https://img.shields.io/badge/Python-3.x-blue)
![CustomTkinter](https://img.shields.io/badge/GUI-CustomTkinter-2563EB)
![SymPy](https://img.shields.io/badge/Symbolic-SymPy-green)
![Matplotlib](https://img.shields.io/badge/Graphs-Matplotlib-orange)
![Estado](https://img.shields.io/badge/Estado-En_desarrollo-yellow)

## Descripción

SimuMath es una aplicación de escritorio desarrollada
en Python para facilitar el aprendizaje, la aplicación
y el análisis de métodos numéricos.

El sistema permite resolver problemas matemáticos
mediante algoritmos numéricos, mostrando los
procedimientos realizados, tablas de resultados,
errores de aproximación y representaciones gráficas.

Este proyecto se desarrolla en el marco de la
asignatura Simulación y Computación Numérica del
programa de Ingeniería de Sistemas de la
Universidad del Valle.

## Objetivo general

Desarrollar una herramienta computacional interactiva
que permita aplicar y comprender diferentes métodos
numéricos mediante la visualización de procedimientos,
resultados y errores de aproximación.

## Objetivos específicos

- Implementar algoritmos de cálculo numérico.
- Facilitar la comprensión de los procedimientos
  matemáticos mediante tablas y explicaciones.
- Representar gráficamente funciones, polinomios
  y aproximaciones.
- Analizar los errores asociados a los métodos
  numéricos.
- Proporcionar una interfaz gráfica intuitiva.
- Aplicar una arquitectura modular que facilite
  el mantenimiento y la ampliación del sistema.

## Funcionalidades

### 1. Teoría del error

- Error absoluto.
- Error relativo.
- Error porcentual.
- Procedimiento matemático detallado.

### 2. Conversión binaria

- Conversión decimal a binario.
- Conversión binario a decimal.
- Conversión de números con parte fraccionaria.
- Configuración de la precisión.
- Tablas de divisiones y multiplicaciones sucesivas.

### 3. Series de Taylor

- Construcción de polinomios de Taylor.
- Configuración del centro de expansión.
- Selección del grado del polinomio.
- Evaluación en un punto específico.
- Cálculo de errores de aproximación.
- Cota del residuo de Lagrange, cuando está disponible.
- Gráfica comparativa entre la función original
  y el polinomio.

### 4. Búsqueda de raíces

Métodos implementados:

- Bisección.
- Newton-Raphson.
- Secante.
- Falsa posición.

Características:

- Configuración de aproximaciones iniciales.
- Configuración de tolerancia.
- Número máximo de iteraciones.
- Tablas de iteraciones.
- Análisis de convergencia.
- Representación gráfica de los métodos.

### 5. Interpolación polinómica

Métodos implementados:

- Interpolación de Lagrange.
- Diferencias divididas de Newton.

Características previstas:

- Interpolación mediante funciones conocidas.
- Interpolación mediante tablas de datos.
- Generación dinámica de nodos.
- Construcción del polinomio interpolante.
- Tablas del procedimiento matemático.
- Análisis del error de interpolación.
- Representación gráfica de los nodos.
- Identificación de extrapolación.

## Tecnologías utilizadas

| Tecnología | Propósito |
|---|---|
| Python | Lenguaje de programación |
| CustomTkinter | Interfaz gráfica |
| Tkinter | Componentes gráficos |
| NumPy | Operaciones numéricas |
| SymPy | Cálculo simbólico |
| Matplotlib | Representación gráfica |
| Pandas | Manipulación de datos tabulares |
| Git | Control de versiones |
| GitHub | Repositorio del proyecto |
| Visual Studio Code | Entorno de desarrollo |

## Estructura del proyecto

```text
SimuMath/
│
├── interfaz/
│   ├── __init__.py
│   ├── estilos.py
│   ├── componentes.py
│   ├── componentes_graficos.py
│   ├── ventana_principal.py
│   ├── vista_inicio.py
│   ├── vista_errores.py
│   ├── vista_binarios.py
│   ├── vista_taylor.py
│   ├── vista_raices.py
│   └── vista_interpolacion.py
│
├── metodos/
│   ├── __init__.py
│   ├── errores.py
│   ├── binarios.py
│   ├── taylor.py
│   ├── biseccion.py
│   ├── newton_raphson.py
│   ├── secante.py
│   ├── falsa_posicion.py
│   ├── lagrange.py
│   └── diferencias_divididas.py
│
├── utilidades/
│   ├── __init__.py
│   ├── funciones.py
│   ├── validaciones.py
│   └── graficas.py
│
├── pruebas/
│   ├── pruebas_consola.py
│   └── prueba_graficas.py
│
├── .gitignore
├── main.py
├── requirements.txt
└── README.md
```

## Arquitectura del sistema

SimuMath utiliza una arquitectura modular que separa
la interfaz gráfica de la lógica matemática.

- interfaz: presentación, navegación y captura de datos.
- metodos: implementación de los algoritmos numéricos.
- utilidades: validaciones, funciones matemáticas
  y generación de gráficas.
- pruebas: comprobación del funcionamiento del sistema.
- main.py: punto de entrada de la aplicación.

## Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/adriana5929/SimuMath-NumericalMethods.git
```

### 2. Ingresar a la carpeta

```bash
cd SimuMath-NumericalMethods
```

### 3. Instalar las dependencias

```bash
python -m pip install -r requirements.txt
```

### 4. Ejecutar la aplicación

```bash
python main.py
```

## Ejecución de pruebas

Pruebas matemáticas en consola:

```bash
python -m pruebas.pruebas_consola
```

Pruebas de representación gráfica:

```bash
python -m pruebas.prueba_graficas
```

## Sintaxis de las funciones matemáticas

El usuario puede ingresar expresiones como:

| Expresión | Sintaxis |
|---|---|
| Potencia | x^2 |
| Seno | sin(x) |
| Coseno | cos(x) |
| Tangente | tan(x) |
| Exponencial | exp(x) |
| Logaritmo natural | ln(x) |
| Raíz cuadrada | sqrt(x) |
| Multiplicación | 2*x |

Los ángulos de las funciones trigonométricas
se expresan en radianes.

## Estado del proyecto

Actualmente se encuentran implementados los cinco
módulos principales de la aplicación.

Actividades pendientes:

- [ ] Verificar la tabla de diferencias divididas.
- [ ] Corregir la gráfica de interpolación de Newton.
- [ ] Revisar el cálculo de las cotas del error.
- [ ] Realizar pruebas integrales.
- [ ] Incorporar capturas de pantalla.
- [ ] Elaborar el manual de usuario.
- [ ] Validar los requisitos finales de la asignatura.

## Autores

Proyecto desarrollado por estudiantes del programa
de Ingeniería de Sistemas.

-Adriana Milena Noscue Dagua
-Karen Sofia Lopez Botero

Universidad del Valle.

Asignatura: Simulación y Computación Numérica.

## Consideraciones

Los resultados obtenidos mediante métodos numéricos
pueden presentar errores de redondeo, truncamiento
y aproximación.

La convergencia y precisión de los métodos dependen
de las características de las funciones, los datos
iniciales y las condiciones matemáticas de cada
algoritmo.

SimuMath es una herramienta con fines académicos
y educativos.
