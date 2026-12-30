# Contenido del curso. En cada pregunta la primera opción es la correcta (la app las mezcla).
def T(t, h, code=None): return dict(k="txt", t=t, h=h, code=code)
def V(t, h, code): return dict(k="ver", t=t, h=h, code=code)
def Q(q, opts, why, code=None): return dict(k="q", q=q, o=opts, w=why, code=code)
def O(q, code, w): return dict(k="ord", q=q, code=code, w=w)
def R(q, start, sol, vary=(), must=(), hint=""):
    return dict(k="reto", q=q, start=start, sol=sol, vary=[list(v) for v in vary], must=[list(m) for m in must], hint=hint)

L = []

L.append(dict(id="m1-1", t="Dar instrucciones", ind="Logística", icon="truck", min=8,
 meta="Entender qué es un programa y mostrar resultados con print.",
 pasos=[
 T("Un programa es una lista de pasos", "<p>La computadora lee tu código <b>de arriba hacia abajo</b>, una línea a la vez, y hace exactamente lo que dice. No adivina lo que quisiste decir.</p><p><code>print()</code> muestra algo en pantalla. El texto va entre comillas.</p>",
   'print("Paquete recibido")\nprint("Paquete en camino")\nprint("Paquete entregado")'),
 V("Míralo correr", "Avanza paso a paso. La línea marcada es la que se acaba de ejecutar.",
   '# Rastreo de un envío\nprint("Origen: Monterrey")\nprint("Destino: Mérida")\nprint("Días:", 3)'),
 T("Comentarios y varios datos", "<p>Lo que sigue a <code>#</code> es una nota para personas; Python la ignora.</p><p>Si separas datos con comas, <code>print</code> los muestra en la misma línea con un espacio entre ellos. Los números van sin comillas.</p>",
   '# Etiqueta de caja\nprint("Peso:", 12, "kg")'),
 O("Ordena el programa para que el rastreo tenga sentido: salida, tránsito, entrega.", 'print("Salió del almacén")\nprint("En tránsito")\nprint("Entregado al cliente")', "El orden de las líneas es el orden en que ocurren las cosas."),
 R("Imprime dos líneas: <b>Guía: A17</b> y después <b>Cajas: 4</b>. En la segunda, el 4 debe ser un número, sin comillas.", 'print("Guía: A17")\n', 'print("Guía: A17")\nprint("Cajas:", 4)', must=[["print\\(.*,\\s*4\\s*\\)", "Pasa el 4 como número, separado con una coma: print(\"Cajas:\", 4)"]], hint="Usa una coma entre el texto y el número. La coma ya agrega el espacio."),
 Q("¿Qué pasa si escribes print(Hola) sin comillas?", ["Da error, porque Python busca algo llamado Hola", "Muestra Hola, porque las comillas son opcionales", "Muestra una línea vacía y continúa el programa"], "Sin comillas, Python cree que Hola es el nombre de una variable. Como no existe, se detiene con un NameError."),
 Q("¿En qué orden se ejecutan estas líneas?", ["De arriba hacia abajo, una por una", "Todas al mismo tiempo, en paralelo", "Primero las más cortas, luego las largas"], "Salvo que uses estructuras que cambien el flujo, el orden es siempre de arriba hacia abajo.", 'print("A")\nprint("B")\nprint("C")'),
 Q("¿Qué muestra este programa?", ["Total: 5", "Total:5", "\"Total:\", 5"], "La coma de print agrega un espacio entre los datos, y las comillas no se muestran.", 'print("Total:", 5)'),
 ], real="Los sistemas de paquetería registran cada evento de un envío como un mensaje con orden y hora. Leer esos registros, llamados logs, es lo primero que hace quien investiga una falla."))

L.append(dict(id="m1-2", t="Variables y tipos", ind="Salud digital", icon="heart", min=10,
 meta="Guardar datos con nombre y reconocer sus tipos.",
 pasos=[
 T("Una variable es un nombre para un dato", "<p>El signo <code>=</code> no significa «es igual a». Significa <b>guarda esto con este nombre</b>. Primero se calcula la derecha y luego se guarda a la izquierda.</p>",
   'pulso = 72\npaciente = "Ana"\nprint(paciente, pulso)'),
 V("El valor puede cambiar", "Fíjate en la caja de <b>pulso</b>: guarda solo el último valor.",
   'pulso = 72\nprint("Reposo:", pulso)\npulso = 118\nprint("Ejercicio:", pulso)\npulso = pulso - 20\nprint("Recuperación:", pulso)'),
 T("Cuatro tipos básicos", "<p><b>int</b>: entero, como 72<br><b>float</b>: decimal, como 36.5<br><b>str</b>: texto, entre comillas<br><b>bool</b>: <code>True</code> o <code>False</code></p><p>El tipo decide qué puedes hacer con el dato. <code>type()</code> te lo dice.</p>",
   'temperatura = 36.5\ncon_alerta = False\nprint(type(temperatura))\nprint(type(con_alerta))'),
 Q("¿Qué muestra este programa?", ["80", "75", "75 80"], "Al reasignar, el 75 se pierde. La variable solo guarda el último valor.", 'pulso = 75\npulso = 80\nprint(pulso)'),
 R("Un reloj inteligente envía datos. Crea <code>pasos</code> con 8200 y <code>oxigeno</code> con 97.5, y luego imprime cada una en su propia línea, sin texto.", 'pasos = \n', 'pasos = 8200\noxigeno = 97.5\nprint(pasos)\nprint(oxigeno)', must=[["print\\(\\s*pasos", "Imprime la variable pasos, no el número escrito a mano."], ["print\\(\\s*oxigeno", "Imprime la variable oxigeno, no el número escrito a mano."]], hint="Son cuatro líneas: dos para guardar y dos para imprimir. Dentro de print va el nombre, sin comillas."),
 Q("¿De qué tipo es \"98\"?", ["str, porque está entre comillas", "int, porque contiene un número", "float, porque puede tener decimales"], "Las comillas mandan: \"98\" es texto. No puedes sumarle un número sin convertirlo antes."),
 Q("¿Cuál es un nombre de variable válido?", ["presion_max", "presion-max", "2presion"], "Un nombre no puede empezar con número ni llevar guion medio, porque Python lo leería como una resta."),
 Q("¿Qué valor queda en x?", ["15", "10", "x + 5"], "Primero se calcula la derecha (10 + 5) y el resultado se guarda de nuevo en x.", 'x = 10\nx = x + 5'),
 ], real="Un monitor de signos vitales guarda cada lectura con su tipo. Si la temperatura llega como texto en lugar de número, el sistema no puede compararla con un límite; validar tipos evita esa falla."))

L.append(dict(id="m1-3", t="Operaciones con números", ind="Fintech", icon="coin", min=10,
 meta="Calcular, usar división entera y residuo, y convertir tipos.",
 pasos=[
 T("Las operaciones", "<p><code>+</code> <code>-</code> <code>*</code> <code>/</code> funcionan como esperas. Hay tres más:</p><p><code>**</code> potencia<br><code>//</code> división entera, sin decimales<br><code>%</code> residuo, lo que sobra al dividir</p><p>Los paréntesis se resuelven primero.</p>",
   'print(7 / 2)\nprint(7 // 2)\nprint(7 % 2)\nprint(2 ** 10)'),
 V("Un cajero automático", "¿Cuántos billetes de 500 entrega y cuánto falta? <code>//</code> y <code>%</code> trabajan juntos.",
   'monto = 1700\nbilletes = monto // 500\nresto = monto % 500\nprint("De 500:", billetes)\nprint("Falta:", resto)'),
 T("Convertir y redondear", "<p>Lo que llega de un formulario suele ser texto. <code>int()</code> y <code>float()</code> lo convierten en número; <code>str()</code> hace lo contrario. <code>round(x, 2)</code> deja 2 decimales.</p>",
   'texto = "250"\nmonto = int(texto)\nprint(monto + 50)\nprint(round(10 / 3, 2))'),
 Q("¿Qué muestra este programa?", ["55", "10", "Da error"], "Con textos, + une en lugar de sumar. Por eso conviene convertir primero.", 'a = "5"\nb = "5"\nprint(a + b)'),
 R("Una pasarela de pago cobra <b>4%</b> de comisión. Calcula <code>comision</code> y <code>neto</code> (lo que recibe el comercio) a partir de <code>venta</code>, e imprime ambas en ese orden, una por línea.", 'venta = 1500\n', 'venta = 1500\ncomision = venta * 0.04\nneto = venta - comision\nprint(comision)\nprint(neto)', vary=[["venta = 1500", "venta = 800"]], hint="4% es multiplicar por 0.04. El neto es la venta menos la comisión."),
 Q("¿Cuánto vale 17 % 5?", ["2", "3", "3.4"], "5 cabe 3 veces en 17 (son 15) y sobran 2. El % da lo que sobra."),
 Q("¿Cuál expresión calcula bien el promedio de a y b?", ["(a + b) / 2", "a + b / 2", "a + (b / 2)"], "La división se hace antes que la suma, así que necesitas los paréntesis."),
 Q("¿Para qué sirve n % 2 == 0?", ["Para saber si n es par", "Para dividir n entre dos", "Para calcular el 2% de n"], "Si al dividir entre 2 no sobra nada, el número es par."),
 ], real="En sistemas de pago reales el dinero se maneja en centavos enteros o con decimales exactos, no con float: en Python, 0.1 + 0.2 da 0.30000000000000004. Un error así, repetido en miles de operaciones, descuadra las cuentas."))

L.append(dict(id="m1-4", t="Trabajar con texto", ind="Comercio electrónico", icon="tag", min=10,
 meta="Armar mensajes con f-strings y limpiar texto.",
 pasos=[
 T("Textos con huecos: f-strings", "<p>Pon una <code>f</code> antes de las comillas y escribe variables o cálculos entre llaves <code>{ }</code>. Python las reemplaza por su valor.</p><p><code>:.2f</code> dentro de las llaves muestra 2 decimales.</p>",
   'producto = "Audífonos"\nprecio = 349.5\nprint(f"{producto}: ${precio:.2f}")\nprint(f"Dos por ${precio * 2:.2f}")'),
 T("Limpiar lo que escribe la gente", "<p>Los textos traen herramientas propias, llamadas métodos. Se usan con un punto:</p><p><code>.strip()</code> quita espacios de los extremos<br><code>.lower()</code> y <code>.upper()</code> cambian mayúsculas<br><code>.replace(a, b)</code> sustituye</p><p>Devuelven un texto <b>nuevo</b>; el original no cambia.</p>",
   'correo = "  Ana@Tienda.COM "\nlimpio = correo.strip().lower()\nprint(limpio)\nprint(len(limpio))'),
 V("Cada letra tiene posición", "Se cuenta desde <b>0</b>. El índice <code>-1</code> es el último carácter.",
   'sku = "ZAP-42-NEG"\ntipo = sku[0:3]\ntalla = sku[4:6]\nultimo = sku[-1]\nprint(tipo, talla, ultimo)'),
 Q("¿Qué muestra este programa?", ["Hola {nombre}", "Hola Luis", "Da error"], "Falta la f antes de las comillas, así que las llaves se muestran tal cual. Es un olvido muy común.", 'nombre = "Luis"\nprint("Hola {nombre}")'),
 R("Genera el mensaje de confirmación con una f-string. Debe verse así: <b>Hola Marta, tu total es $598.00</b>. Calcula el total con <code>precio</code> y <code>piezas</code>.", 'cliente = "Marta"\nprecio = 299\npiezas = 2\n', 'cliente = "Marta"\nprecio = 299\npiezas = 2\nprint(f"Hola {cliente}, tu total es ${precio * piezas:.2f}")', vary=[["piezas = 2", "piezas = 3"], ['cliente = "Marta"', 'cliente = "Iván"']], must=[["f[\"']", "Usa una f-string: una f justo antes de las comillas."]], hint="Dentro de las llaves puede ir un cálculo: {precio * piezas:.2f}. El signo $ va afuera, antes de la llave."),
 Q("¿Qué devuelve \"python\"[0]?", ["p", "y", "python"], "Las posiciones empiezan en 0, así que el índice 0 es la primera letra."),
 Q("Después de estas líneas, ¿qué vale ciudad?", ["\"lima\"", "\"LIMA\"", "\"Lima\""], ".upper() devuelve un texto nuevo, pero nadie lo guardó. La variable original sigue igual.", 'ciudad = "lima"\nciudad.upper()'),
 Q("¿Qué muestra f\"{3.14159:.1f}\"?", ["3.1", "3.14159", "3.14"], ".1f pide un solo decimal."),
 ], real="Buscadores y tiendas en línea normalizan el texto antes de comparar: sin strip y lower, «Ana@Tienda.com» y «ana@tienda.com» serían dos clientes distintos. La misma limpieza se hace al preparar datos para IA."))

L.append(dict(id="m1-5", t="Tomar decisiones", ind="Agricultura de precisión", icon="drop", min=12,
 meta="Usar if, elif y else con comparaciones y lógica.",
 pasos=[
 T("Si pasa esto, haz aquello", "<p><code>if</code> ejecuta un bloque solo cuando la condición es verdadera. <code>else</code> cubre el resto.</p><p>El bloque se marca con <b>sangría</b>: 4 espacios. No es estética, es parte del lenguaje. Y no olvides los dos puntos al final.</p>",
   'humedad = 22\nif humedad < 30:\n    print("Abrir riego")\nelse:\n    print("Sin riego")'),
 T("Comparar y combinar", "<p><code>==</code> igual, <code>!=</code> distinto, <code>&lt;</code> <code>&gt;</code> <code>&lt;=</code> <code>&gt;=</code></p><p><code>and</code>: se cumplen las dos<br><code>or</code>: se cumple al menos una<br><code>not</code>: lo contrario</p><p>Ojo: <code>=</code> guarda, <code>==</code> compara.</p>",
   'humedad = 22\nllueve = True\nprint(humedad < 30)\nprint(humedad < 30 and not llueve)'),
 V("Varios caminos con elif", "Python revisa en orden y entra <b>solo al primero</b> que se cumple. Mira qué líneas se salta.",
   'humedad = 45\nif humedad < 20:\n    nivel = "crítico"\nelif humedad < 50:\n    nivel = "bajo"\nelif humedad < 80:\n    nivel = "bueno"\nelse:\n    nivel = "exceso"\nprint(nivel)'),
 O("Arma el control de helada: si la temperatura baja de 3 grados, encender ventiladores; si no, todo normal.", 'temp = 1\nif temp < 3:\n    print("Encender ventiladores")\nelse:\n    print("Todo normal")', "Primero existe el dato, luego se pregunta por él, y cada bloque va debajo de su condición."),
 R("Programa un riego inteligente. Imprime <b>Regar</b> solo si <code>humedad</code> es menor que 30 <b>y</b> <code>lluvia</code> (probabilidad en %) es menor que 60. En cualquier otro caso imprime <b>Esperar</b>.", 'humedad = 25\nlluvia = 80\n', 'humedad = 25\nlluvia = 80\nif humedad < 30 and lluvia < 60:\n    print("Regar")\nelse:\n    print("Esperar")', vary=[["lluvia = 80", "lluvia = 10"], ["humedad = 25", "humedad = 50"], ["lluvia = 80", "lluvia = 60"]], must=[["\\bif\\b", "Necesitas un if."]], hint="Une las dos condiciones con and en un solo if, y usa else para Esperar."),
 Q("¿Qué muestra este programa?", ["Medio", "Alto", "Medio y Alto"], "Con elif solo entra al primero que se cumple. 70 no es mayor que 80, pero sí mayor que 50.", 'x = 70\nif x > 80:\n    print("Alto")\nelif x > 50:\n    print("Medio")\nelif x > 20:\n    print("Bajo")'),
 Q("¿Qué error tiene esta línea?", ["Usa = donde debe ir ==", "Le falta un paréntesis", "El 10 va entre comillas"], "= guarda un valor; para comparar se usa ==.", 'if nivel = 10:'),
 Q("Si a es True y b es False, ¿cuánto vale a and not b?", ["True", "False", "Da error"], "not b es True, y True and True es True."),
 ], real="Los sistemas de riego automatizado combinan sensores de humedad con pronóstico del clima usando reglas como esta. Muchas veces unas pocas condiciones bien pensadas resuelven más que un modelo de IA, y son más fáciles de revisar."))

L.append(dict(id="m1-6", t="Repetir con for", ind="Geología y minería", icon="core", min=12,
 meta="Recorrer datos, acumular totales y usar range.",
 pasos=[
 T("Hacer lo mismo con muchos datos", "<p>Un sondeo puede tener cientos de muestras. Con <code>for</code> escribes la instrucción una vez y Python la repite <b>por cada elemento</b>.</p>",
   'leyes = [0.8, 2.4, 1.1]\nfor ley in leyes:\n    print("Muestra:", ley, "g/t")'),
 V("El acumulador", "El patrón más usado en programación: empieza en cero y suma en cada vuelta.",
   'leyes = [1.0, 2.5, 4.0]\nsuma = 0\nfor ley in leyes:\n    suma = suma + ley\npromedio = suma / 3\nprint("Ley media:", promedio)'),
 T("range: contar vueltas", "<p><code>range(4)</code> da 0, 1, 2, 3: empieza en 0 y <b>no incluye el final</b>.</p><p><code>range(inicio, fin, paso)</code> controla todo. Aquí, profundidades de muestreo cada 5 metros.</p>",
   'for prof in range(0, 20, 5):\n    print(f"De {prof} a {prof + 5} m")'),
 Q("¿Cuántas líneas imprime?", ["4", "5", "3"], "range(1, 5) da 1, 2, 3, 4. El final no se incluye.", 'for i in range(1, 5):\n    print(i)'),
 R("Cuenta cuántas muestras superan la ley de corte y guárdalo en <code>mineral</code>. Imprime solo ese número.", 'leyes = [0.3, 1.8, 0.9, 3.2, 1.1]\ncorte = 1.0\nmineral = 0\n', 'leyes = [0.3, 1.8, 0.9, 3.2, 1.1]\ncorte = 1.0\nmineral = 0\nfor ley in leyes:\n    if ley > corte:\n        mineral = mineral + 1\nprint(mineral)', vary=[["corte = 1.0", "corte = 0.5"], ["3.2, 1.1]", "0.2, 0.1, 5.0, 6.1]"]], must=[["\\bfor\\b", "Recorre la lista con un for."]], hint="Dentro del for pon un if. Dentro del if, suma 1 a mineral. El print va hasta afuera, sin sangría."),
 Q("¿Qué muestra este programa?", ["6", "3", "1, 3 y 6"], "El print está fuera del ciclo, sin sangría, así que se ejecuta una sola vez, al final.", 's = 0\nfor n in [1, 2, 3]:\n    s = s + n\nprint(s)'),
 Q("¿Qué pasa si pones suma = 0 dentro del ciclo?", ["Se reinicia en cada vuelta y pierdes el total", "Nada, el resultado final es el mismo", "Python marca error de sintaxis y se detiene"], "No hay mensaje de error, y por eso es peligroso: el programa corre, pero el resultado está mal."),
 Q("¿Qué valores da range(0, 10, 5)?", ["0 y 5", "0, 5 y 10", "5 y 10"], "Va de 5 en 5 y se detiene antes de llegar a 10."),
 ], real="El promedio simple solo es válido si todas las muestras miden lo mismo. En estimación de recursos se pondera por longitud: suma de ley por metros, entre metros totales. Programar bien también es conocer el problema."))

L.append(dict(id="m1-7", t="Repetir hasta que", ind="Movilidad eléctrica", icon="bolt", min=10,
 meta="Usar while, break y evitar ciclos infinitos.",
 pasos=[
 T("Cuando no sabes cuántas vueltas serán", "<p><code>for</code> recorre algo conocido. <code>while</code> repite <b>mientras</b> una condición sea verdadera.</p><p>Algo dentro del ciclo debe cambiar la condición. Si no, nunca termina.</p>",
   'bateria = 60\nwhile bateria < 80:\n    bateria = bateria + 10\n    print("Carga:", bateria)'),
 V("Carga de un auto eléctrico", "La carga se vuelve más lenta después de 80%. Observa cuándo se revisa la condición.",
   'bateria = 50\nminutos = 0\nwhile bateria < 90:\n    if bateria < 80:\n        bateria = bateria + 15\n    else:\n        bateria = bateria + 5\n    minutos = minutos + 10\nprint(bateria, minutos)'),
 T("Salir antes con break", "<p><code>break</code> termina el ciclo de inmediato. <code>while True</code> con un <code>break</code> es común en programas que esperan un evento.</p><p><code>+=</code> es un atajo: <code>x += 1</code> equivale a <code>x = x + 1</code>.</p>",
   'temp = 30\nwhile True:\n    temp += 8\n    if temp > 50:\n        print("Pausa por calor:", temp)\n        break'),
 Q("¿Qué problema tiene este código?", ["Nunca termina, porque km no cambia", "No se ejecuta, porque km empieza en 0", "Termina en 100, pero no imprime nada"], "Nada modifica km dentro del ciclo, así que la condición siempre es verdadera.", 'km = 0\nwhile km < 100:\n    print("Avanzando")'),
 R("Un auto gasta <code>consumo</code> % de batería por cada tramo. Cuenta cuántos <code>tramos</code> completos puede recorrer <b>sin bajar de 20%</b> e imprime ese número.", 'bateria = 90\nconsumo = 15\ntramos = 0\n', 'bateria = 90\nconsumo = 15\ntramos = 0\nwhile bateria - consumo >= 20:\n    bateria = bateria - consumo\n    tramos = tramos + 1\nprint(tramos)', vary=[["consumo = 15", "consumo = 7"], ["bateria = 90", "bateria = 80"]], must=[["\\bwhile\\b", "Resuélvelo con un while."]], hint="Antes de avanzar pregunta si alcanza: while bateria - consumo >= 20. Adentro, resta el consumo y suma 1 a tramos."),
 Q("¿Cuántas veces imprime?", ["3", "2", "4"], "n vale 3, 2 y 1. Cuando llega a 0, la condición es falsa.", 'n = 3\nwhile n > 0:\n    print(n)\n    n -= 1'),
 Q("Tienes una lista de 500 estaciones de carga y quieres revisar cada una. ¿Qué conviene?", ["for, porque ya sabes qué recorrer", "while, porque son muchas estaciones", "if, porque hay que revisar cada una"], "for es más corto y no corre el riesgo de quedar infinito."),
 Q("¿Qué hace break?", ["Termina el ciclo donde está", "Termina el programa completo", "Salta a la siguiente vuelta"], "Solo sale del ciclo más cercano; el programa sigue después. Para saltar a la siguiente vuelta existe continue."),
 ], real="El control de un equipo suele ser un ciclo que no acaba: leer sensores, decidir, actuar y repetir. Por eso siempre lleva condiciones de salida seguras, como la pausa por temperatura."))

L.append(dict(id="m1-8", t="Listas", ind="Manufactura", icon="gear", min=12,
 meta="Guardar, consultar y modificar colecciones de datos.",
 pasos=[
 T("Muchos datos, un solo nombre", "<p>Una lista guarda valores en orden, entre corchetes. Igual que en el texto, la primera posición es <b>0</b> y <code>-1</code> es la última.</p>",
   'piezas = [50.1, 49.8, 50.3]\nprint(piezas[0])\nprint(piezas[-1])\nprint(len(piezas))'),
 V("Las listas cambian", "<code>append</code> agrega al final, <code>pop</code> saca el último y también puedes reemplazar por posición.",
   'cola = ["corte", "soldadura"]\ncola.append("pintura")\ncola[0] = "láser"\nultima = cola.pop()\nprint(cola)\nprint(ultima)'),
 T("Resúmenes listos para usar", "<p><code>sum</code>, <code>min</code>, <code>max</code> y <code>sorted</code> trabajan con listas completas. <code>in</code> pregunta si algo está dentro.</p>",
   'medidas = [50.5, 49.5, 50.0]\nprint(min(medidas), max(medidas))\nprint(sum(medidas) / len(medidas))\nprint(sorted(medidas))\nprint(49.5 in medidas)'),
 Q("¿Qué pasa aquí?", ["Da error: la última posición es la 2", "Muestra 30, que es el tercer valor", "Muestra 0, porque la posición está vacía"], "Con 3 elementos las posiciones son 0, 1 y 2. Pedir la 3 produce un IndexError.", 'x = [10, 20, 30]\nprint(x[3])'),
 R("Control de calidad: crea la lista <code>fuera</code> con las medidas menores que 49.5 <b>o</b> mayores que 50.5. Imprime la lista.", 'medidas = [50.0, 51.2, 49.9, 48.7, 50.4]\nfuera = []\n', 'medidas = [50.0, 51.2, 49.9, 48.7, 50.4]\nfuera = []\nfor m in medidas:\n    if m < 49.5 or m > 50.5:\n        fuera.append(m)\nprint(fuera)', vary=[["48.7, 50.4]", "50.1, 52.0, 47.3]"]], must=[["append", "Agrega los valores con fuera.append(...)"]], hint="Recorre medidas con for, revisa con if y or, y usa fuera.append(m)."),
 Q("¿Qué queda en la lista?", ["[1, 2, 3]", "[3, 1, 2]", "[1, 2, [3]]"], "append agrega el elemento al final.", 'a = [1, 2]\na.append(3)'),
 Q("¿Qué muestra este programa?", ["[1, 2, 9]", "[1, 2]", "[9]"], "b no es una copia: las dos variables apuntan a la misma lista. Para copiar usa b = a.copy().", 'a = [1, 2]\nb = a\nb.append(9)\nprint(a)'),
 Q("¿Cómo obtienes el promedio de la lista v?", ["sum(v) / len(v)", "sum(v) / max(v)", "len(v) / sum(v)"], "Suma de los valores entre la cantidad de valores."),
 ], real="En una línea de producción, cada lectura entra a una lista reciente y se compara contra tolerancias. Si varias seguidas se acercan al límite, se ajusta la máquina antes de fabricar piezas malas."))

L.append(dict(id="m1-9", t="Funciones", ind="Inteligencia artificial", icon="chip", min=14,
 meta="Empaquetar lógica reutilizable con entradas y salidas.",
 pasos=[
 T("Una máquina con entrada y salida", "<p><code>def</code> crea una función: le das datos (parámetros), hace algo y entrega un resultado con <code>return</code>.</p><p>Definirla no la ejecuta. Corre cuando la <b>llamas</b> con paréntesis.</p>",
   'def doble(n):\n    return n * 2\n\nprint(doble(4))\nprint(doble(10))'),
 V("Entrar y salir de una función", "Los modelos de lenguaje suelen cobrar por <b>tokens</b>, trozos de texto. Observa cómo la función tiene sus propias variables, que desaparecen al terminar.",
   'def costo(tokens, precio):\n    millones = tokens / 1000000\n    return millones * precio\n\nentrada = costo(2000000, 3)\nsalida = costo(500000, 12)\nprint(entrada + salida)'),
 T("return no es print", "<p><code>print</code> muestra algo a una persona. <code>return</code> entrega el valor al programa, para seguir usándolo.</p><p>Una función sin <code>return</code> devuelve <code>None</code>. También puedes dar valores por defecto a los parámetros.</p>",
   'def saludo(nombre, tono="formal"):\n    if tono == "formal":\n        return f"Estimada {nombre}"\n    return f"Hola {nombre}"\n\nprint(saludo("Eva"))\nprint(saludo("Eva", "casual"))'),
 Q("¿Qué muestra la última línea?", ["None", "9", "Da error"], "cuadrado imprime el 9, pero no lo devuelve. Por eso r guarda None.", 'def cuadrado(n):\n    print(n * n)\n\nr = cuadrado(3)\nprint(r)'),
 R("Antes de llamar a un modelo conviene revisar si el texto cabe. Escribe <code>cabe(tokens, limite)</code> que devuelva <code>True</code> si <code>tokens</code> es menor o igual que <code>limite</code>, y <code>False</code> si no.", 'def cabe(tokens, limite):\n    \n\nprint(cabe(900, 1000))\nprint(cabe(1500, 1000))', 'def cabe(tokens, limite):\n    return tokens <= limite\n\nprint(cabe(900, 1000))\nprint(cabe(1500, 1000))', vary=[["cabe(900, 1000)", "cabe(1000, 1000)"]], must=[["\\breturn\\b", "La función debe entregar el resultado con return."]], hint="La comparación ya vale True o False: puedes escribir return tokens <= limite."),
 Q("¿Qué son tokens y precio en def costo(tokens, precio)?", ["Parámetros: los datos que recibe", "Resultados: los datos que entrega", "Variables que existen en todo el programa"], "Los parámetros solo existen dentro de la función mientras se ejecuta."),
 Q("¿Qué muestra este programa?", ["7", "3 4", "None"], "La función devuelve la suma y print la muestra.", 'def suma(a, b):\n    return a + b\n\nprint(suma(3, 4))'),
 Q("¿Qué pasa con el código escrito después de un return, en el mismo bloque?", ["No se ejecuta nunca", "Se ejecuta al terminar", "Se ejecuta antes del return"], "return sale de la función de inmediato."),
 ], real="Cuando un asistente de IA usa herramientas, por ejemplo mediante MCP, lo que recibe es una lista de funciones con nombre, descripción y parámetros. El modelo pide cuál usar y tu programa la ejecuta. Lo construirás en el módulo de IA."))

L.append(dict(id="m1-10", t="Proyecto: monitor solar", ind="Energía renovable", icon="sun", min=25,
 meta="Integrar todo en un programa que analiza una planta solar.",
 pasos=[
 T("El encargo", "<p>Una planta solar mide la producción de cada panel, en kWh por día. Quieren un reporte automático que diga cuáles revisar.</p><p>Lo harás en tres partes. Así se trabaja de verdad: <b>divide, prueba cada parte y luego une</b>.</p>",
   'paneles = [5.2, 4.9, 2.1, 5.0, 0.0]\nprint(f"{len(paneles)} paneles medidos")'),
 R("<b>Parte 1.</b> Escribe <code>promedio(datos)</code> que devuelva el promedio de una lista, redondeado a 2 decimales. Si la lista está vacía debe devolver 0, porque dividir entre cero detiene el programa.", 'def promedio(datos):\n    \n\nprint(promedio([5.0, 4.0, 3.5]))\nprint(promedio([]))', 'def promedio(datos):\n    if len(datos) == 0:\n        return 0\n    return round(sum(datos) / len(datos), 2)\n\nprint(promedio([5.0, 4.0, 3.5]))\nprint(promedio([]))', vary=[["[5.0, 4.0, 3.5]", "[10, 20]"]], must=[["\\breturn\\b", "Usa return."]], hint="Primero el caso especial: if len(datos) == 0: return 0. Después el cálculo con round(..., 2)."),
 R("<b>Parte 2.</b> Escribe <code>estado(kwh)</code>: devuelve <b>\"falla\"</b> si es 0, <b>\"bajo\"</b> si es menor que 4, y <b>\"ok\"</b> en los demás casos.", 'def estado(kwh):\n    \n\nprint(estado(0))\nprint(estado(2.1))\nprint(estado(5.2))', 'def estado(kwh):\n    if kwh == 0:\n        return "falla"\n    elif kwh < 4:\n        return "bajo"\n    else:\n        return "ok"\n\nprint(estado(0))\nprint(estado(2.1))\nprint(estado(5.2))', vary=[["estado(5.2)", "estado(4)"]], must=[["\\breturn\\b", "Usa return en cada caso."]], hint="El orden importa: revisa primero el 0, porque 0 también es menor que 4."),
 V("Un truco: numerar mientras recorres", "Los paneles se numeran desde 1. Un contador que avanza en cada vuelta resuelve el problema.",
   'paneles = [5.2, 2.1, 0.0]\nnumero = 1\nfor kwh in paneles:\n    print(f"Panel {numero}: {kwh}")\n    numero += 1'),
 R("<b>Parte 3.</b> Une todo. Imprime una línea por cada panel que <b>no</b> esté ok, con el formato <b>Panel 3: bajo</b>. Al final imprime <b>Revisar: 2</b> con el total de paneles por revisar.", 'paneles = [5.2, 4.9, 2.1, 5.0, 0.0]\n\ndef estado(kwh):\n    if kwh == 0:\n        return "falla"\n    elif kwh < 4:\n        return "bajo"\n    return "ok"\n\nnumero = 1\nrevisar = 0\n', 'paneles = [5.2, 4.9, 2.1, 5.0, 0.0]\n\ndef estado(kwh):\n    if kwh == 0:\n        return "falla"\n    elif kwh < 4:\n        return "bajo"\n    return "ok"\n\nnumero = 1\nrevisar = 0\nfor kwh in paneles:\n    e = estado(kwh)\n    if e != "ok":\n        print(f"Panel {numero}: {e}")\n        revisar += 1\n    numero += 1\nprint(f"Revisar: {revisar}")', vary=[["2.1, 5.0, 0.0]", "0.0, 3.9, 5.1, 1.0]"]], must=[["\\bfor\\b", "Recorre los paneles con un for."]], hint="En cada vuelta: guarda e = estado(kwh); si e != \"ok\", imprime y suma 1 a revisar; y siempre suma 1 a numero, fuera del if."),
 Q("Tu programa corre sin errores, pero el total está mal. ¿Qué haces primero?", ["Probar con pocos datos y revisar valores intermedios", "Reescribir el programa completo desde el principio", "Cambiar líneas al azar hasta que el total coincida"], "Un caso pequeño, que puedas calcular a mano, te dice dónde se separa lo que esperas de lo que ocurre."),
 Q("¿Por qué conviene tener estado(kwh) como función?", ["La regla vive en un solo lugar y se prueba aparte", "Python ejecuta más rápido el código con funciones", "Es obligatorio cuando se trabaja con listas"], "Si mañana el límite cambia de 4 a 4.5, lo corriges una vez."),
 ], real="Este mismo esquema (leer datos, clasificar, resumir y avisar) es la base de los tableros de monitoreo en energía, minería, fábricas y servidores. En los siguientes módulos los datos vendrán de una base de datos y el aviso saldrá desde la nube."))

EX = [
 Q("¿Qué muestra este programa?", ["8", "53", "5 3"], "Son números, así que + suma.", 'a = 5\nb = 3\nprint(a + b)'),
 Q("Un formulario entrega edad = \"30\". ¿Cómo le sumas 1?", ["int(edad) + 1", "edad + 1", "edad + \"1\""], "Primero hay que convertir el texto en número."),
 Q("¿Qué muestra este programa?", ["3 1", "3.33 1", "3 0.33"], "// da la parte entera y % el residuo.", 'print(10 // 3, 10 % 3)'),
 Q("¿Qué muestra este programa?", ["$12.50", "$12.5", "${p:.2f}"], ".2f obliga a mostrar dos decimales.", 'p = 12.5\nprint(f"${p:.2f}")'),
 Q("¿Qué muestra este programa?", ["Nada", "Alarma", "Da error"], "80 no es mayor que 80, y no hay else.", 't = 80\nif t > 80:\n    print("Alarma")'),
 Q("Un dron despega si tiene más de 30% de batería y el viento es menor a 40. ¿Qué condición es correcta?", ["bat > 30 and viento < 40", "bat > 30 or viento < 40", "bat > 30 and viento > 40"], "Se deben cumplir las dos cosas, así que va and."),
 Q("¿Cuánto vale total al final?", ["9", "5", "4"], "Suma 2 + 3 + 4.", 'total = 0\nfor x in [2, 3, 4]:\n    total += x'),
 Q("¿Qué números imprime?", ["0, 1, 2", "1, 2, 3", "0, 1, 2, 3"], "range(3) empieza en 0 y no incluye el 3.", 'for i in range(3):\n    print(i)'),
 Q("¿Qué valor tiene x al terminar?", ["16", "8", "10"], "2, 4, 8, 16. Con 8 la condición aún se cumple, así que da otra vuelta.", 'x = 2\nwhile x < 10:\n    x = x * 2'),
 Q("¿Qué muestra este programa?", ["c", "b", "a"], "-1 es la última posición.", 'v = ["a", "b", "c"]\nprint(v[-1])'),
 Q("¿Qué muestra este programa?", ["2", "3", "1"], "Se agrega uno (3 elementos) y se saca uno (2).", 'v = [7, 8]\nv.append(9)\nv.pop()\nprint(len(v))'),
 Q("¿Qué muestra este programa?", ["12", "7", "None"], "Devuelve 3 * 4.", 'def area(a, b):\n    return a * b\n\nprint(area(3, 4))'),
 Q("¿Qué error aparece al usar una variable que nunca se creó?", ["NameError", "TypeError", "IndexError"], "NameError: el nombre no está definido."),
 Q("¿Qué error da \"Total: \" + 5?", ["TypeError: no se puede unir texto con número", "NameError: Total no está definido", "Ninguno: muestra Total: 5"], "Usa una f-string o str(5)."),
 Q("¿Qué falla en este código?", ["Falta la sangría del print", "Falta un else", "Sobran los dos puntos"], "El bloque del if debe llevar sangría.", 'if x > 0:\nprint("Positivo")'),
 Q("¿Qué muestra este programa?", ["1 y 2", "1, 2 y 3", "3"], "Al llegar a 3, break sale antes de imprimir.", 'for n in [1, 2, 3, 4]:\n    if n == 3:\n        break\n    print(n)'),
 Q("¿Qué hace este código?", ["Encuentra el valor más grande", "Suma todos los valores", "Cuenta cuántos valores hay"], "Cada vez que encuentra uno mayor, lo guarda.", 'm = v[0]\nfor x in v:\n    if x > m:\n        m = x'),
 Q("¿Qué muestra este programa?", ["5", "10", "Da error"], "La x de la función es otra variable. La de afuera no cambia.", 'x = 5\ndef f():\n    x = 10\nf()\nprint(x)'),
 Q("¿Cuál limpia mejor un correo escrito a mano?", ["correo.strip().lower()", "correo.upper()", "len(correo)"], "Quita espacios de los extremos y unifica las mayúsculas."),
 Q("Tienes 12 lecturas de un sensor en una lista y quieres solo las mayores que 50. ¿Qué necesitas?", ["Un for con un if y append", "Un while True sin break", "Solo un print con la lista"], "Recorrer, filtrar y guardar."),
]

# Diagnóstico: por área, 4 preguntas de nivel 1 a 4
DG = [
 dict(id="fund", t="Fundamentos", q=[
  Q("¿Qué es una variable?", ["Un nombre que guarda un dato", "Un error que cambia cada vez", "Un tipo de computadora"], ""),
  Q("¿Qué muestra este código?", ["Bajo", "Alto", "Nada"], "", 'x = 4\nif x > 5:\n    print("Alto")\nelse:\n    print("Bajo")'),
  Q("¿Qué muestra este código?", ["6", "3", "4"], "", 's = 0\nfor i in range(4):\n    s = s + i\nprint(s)'),
  Q("¿Qué muestra este código?", ["24", "10", "4"], "", 'def f(n):\n    if n <= 1:\n        return 1\n    return n * f(n - 1)\nprint(f(4))')]),
 dict(id="py", t="Python", q=[
  Q("¿Cómo muestras un texto en Python?", ["print(\"Hola\")", "echo \"Hola\"", "console.log(\"Hola\")"], ""),
  Q("¿Cómo obtienes el valor 30 de d = {\"edad\": 30}?", ["d[\"edad\"]", "d.edad()", "d[0]"], ""),
  Q("¿Qué da [x * 2 for x in [1, 2, 3] if x > 1]?", ["[4, 6]", "[2, 4, 6]", "[2, 3]"], ""),
  Q("¿Qué hace yield dentro de una función?", ["Entrega valores uno a uno y pausa la función", "Termina la función y borra sus variables", "Ejecuta la función en otro procesador"], "")]),
 dict(id="sql", t="Bases de datos", q=[
  Q("En una base relacional, ¿dónde se guardan los datos?", ["En tablas con filas y columnas", "En carpetas con documentos", "En una sola lista larga"], ""),
  Q("¿Qué hace SELECT nombre FROM clientes WHERE pais = 'MX'?", ["Lista nombres de clientes de MX", "Borra a los clientes de MX", "Cambia el país a MX"], ""),
  Q("¿Qué devuelve un LEFT JOIN?", ["Todas las filas de la izquierda, con o sin pareja", "Solo las filas que tienen pareja en ambas", "Todas las combinaciones posibles de filas"], ""),
  Q("Una consulta filtra por fecha en 50 millones de filas y es lenta. ¿Qué pruebas primero?", ["Un índice en fecha y revisar el plan de ejecución", "Copiar la tabla completa en otra base", "Poner más columnas en el SELECT"], "")]),
 dict(id="web", t="Web y herramientas", q=[
  Q("¿Qué lenguaje da estructura a una página web?", ["HTML", "SQL", "Python"], ""),
  Q("¿Para qué sirve git commit?", ["Guarda una versión de los cambios", "Publica la página en internet", "Descarga un programa nuevo"], ""),
  Q("Una API responde con código 404. ¿Qué significa?", ["No encontró el recurso pedido", "El servidor se quedó sin memoria", "Falta iniciar sesión"], ""),
  Q("En JavaScript, ¿qué hace await?", ["Espera a que una promesa se resuelva", "Detiene el navegador unos segundos", "Repite una función hasta que falle"], "")]),
 dict(id="nube", t="Nube", q=[
  Q("¿Qué es la nube?", ["Computadoras de un proveedor que usas por internet", "Un programa que acelera tu conexión", "Una copia de seguridad en tu teléfono"], ""),
  Q("¿Qué guarda un contenedor, como los de Docker?", ["Una aplicación con lo que necesita para correr", "Un servidor físico completo", "Solo los datos de los usuarios"], ""),
  Q("¿Cuándo conviene más una función serverless?", ["Tareas cortas con uso irregular", "Cálculos continuos de varios días", "Cuando necesitas un disco local fijo"], ""),
  Q("¿Qué es el principio de mínimo privilegio?", ["Dar solo los permisos necesarios para la tarea", "Contratar siempre el servidor más pequeño", "Compartir una sola cuenta en el equipo"], "")]),
 dict(id="ia", t="IA, LLM y MCP", q=[
  Q("¿Qué hace, en esencia, un modelo de lenguaje?", ["Predice qué texto sigue, trozo por trozo", "Busca respuestas en una lista fija", "Copia páginas web palabra por palabra"], ""),
  Q("¿Qué es un token?", ["Un trozo de texto que procesa el modelo", "Una respuesta completa del modelo", "Una moneda para pagar servidores"], ""),
  Q("¿Qué hace un sistema RAG?", ["Busca documentos y se los da al modelo como contexto", "Vuelve a entrenar el modelo en cada pregunta", "Traduce la pregunta a varios idiomas"], ""),
  Q("¿Qué define MCP?", ["Un protocolo para conectar aplicaciones de IA con herramientas y datos", "Un formato para comprimir modelos de lenguaje grandes", "Un método para entrenar modelos con menos datos"], "")]),
]

MODS = [
 dict(n=2, t="Python intermedio", icon="gear", d="Diccionarios, archivos, errores, objetos y pruebas.", a="Limpiar inventarios, leer archivos CSV, automatizar reportes."),
 dict(n=3, t="Bases de datos", icon="core", d="SQL ejecutable, modelado, índices, transacciones y NoSQL.", a="Historial clínico, ventas, base de sondeos."),
 dict(n=4, t="Web y herramientas", icon="tag", d="HTML, JavaScript, APIs, Git y terminal.", a="Una tienda, un tablero, consumir datos del clima."),
 dict(n=5, t="Algoritmos y otros lenguajes", icon="truck", d="Eficiencia y comparación con Java, C++, Go y Rust.", a="Rutas de reparto, videojuegos, sistemas embebidos."),
 dict(n=6, t="Nube", icon="cloud", d="Servidores, contenedores, serverless, costos y seguridad.", a="Publicar una API, procesar sensores, respaldar datos."),
 dict(n=7, t="IA, LLM y MCP", icon="chip", d="Tokens, prompts, embeddings, RAG, agentes y servidores MCP.", a="Asistente que consulta documentos y usa herramientas."),
 dict(n=8, t="Proyecto final", icon="sun", d="Una aplicación completa: datos, API, nube e IA.", a="Eliges la industria."),
]
