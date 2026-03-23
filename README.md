# Proyecto de Automatas: Simulacion de Epidemias

Repositorio con dos implementaciones de una simulacion epidemiologica basada en automatas celulares.

La idea general del proyecto es modelar la propagacion de una enfermedad sobre una cuadricula. Cada celda representa un estado de la poblacion y evoluciona segun reglas locales de contagio, recuperacion, mortalidad y movilidad.

## Contenido

- `tkinter_version/`: version interactiva con tablero editable y controles manuales.
- `matplotlib_version/`: version visual con sliders para modificar parametros de la simulacion.

## Estados del modelo

Dependiendo de la version, las celdas pueden representar:

- vacio
- sano
- infectado
- inmune o recuperado
- muerto
- refugio o cuarentena

## Version 1: Tkinter

Archivo principal: [tkinter_version/main.py](./tkinter_version/main.py)

Esta version permite:

- editar el tablero haciendo clic sobre las celdas
- iniciar, pausar, limpiar y avanzar paso a paso
- observar la evolucion de la epidemia en una cuadricula pequena

Caracteristica importante:

- no trae un escenario inicial automatico; el tablero se construye manualmente con clics antes de iniciar la simulacion

## Version 2: Matplotlib

Archivo principal: [matplotlib_version/main.py](./matplotlib_version/main.py)

Esta version incluye:

- una visualizacion mas elaborada
- sliders para modificar probabilidad de infeccion
- sliders para mortalidad, recuperacion, numero de iteraciones y cuarentena
- opcion para habilitar reinfeccion

Es una version mas adecuada para experimentar con parametros y observar distintos comportamientos del modelo.

## Requisitos

Este proyecto usa Python 3 y las siguientes librerias:

- `numpy`
- `matplotlib`

`tkinter` normalmente viene incluido con la instalacion de Python en Windows.

## Instalacion

```bash
pip install -r requirements.txt
```

## Ejecucion

Version Tkinter:

```bash
python tkinter_version/main.py
```

Version Matplotlib:

```bash
python matplotlib_version/main.py
```

## Contexto

Este repositorio corresponde a la reorganizacion de un proyecto academico de la materia de Automatas, conservando dos variantes de simulacion del mismo problema.

## Posibles mejoras

- agregar un estado inicial predeterminado en la version Tkinter
- unificar nombres de variables y estados entre ambas versiones
- separar la logica del automata de la interfaz grafica
- documentar mejor las reglas de transicion
