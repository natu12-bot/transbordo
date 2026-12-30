from content import T,V,Q,O,R
def S_(t,h,code): return dict(k="sql",t=t,h=h,code=code)
def RS(q,sol,start="",hint="",must=()): return dict(k="rsql",q=q,sol=sol,start=start,hint=hint,must=[list(m) for m in must])
def D(t,h,nodes,edges,frames): return dict(k="dia",t=t,h=h,nodes=nodes,edges=edges,frames=frames)
def M(q,opts): return dict(k="multi",q=q,o=opts)
def B(q,code,bad,why): return dict(k="linea",q=q,code=code,bad=bad,w=why)
def X(t,h,sim): return dict(k="sim",t=t,h=h,sim=sim)

SCHEMA="""CREATE TABLE clientes(id INTEGER PRIMARY KEY, nombre TEXT, pais TEXT, alta TEXT);
CREATE TABLE productos(id INTEGER PRIMARY KEY, nombre TEXT, categoria TEXT, precio REAL);
CREATE TABLE pedidos(id INTEGER PRIMARY KEY, cliente_id INTEGER, fecha TEXT, estado TEXT);
CREATE TABLE detalle(pedido_id INTEGER, producto_id INTEGER, cantidad INTEGER);
"""
DB_A=SCHEMA+"""INSERT INTO clientes VALUES (1,'Ana','MX','2025-01-10'),(2,'Bruno','CO','2025-03-02'),(3,'Carla','MX','2025-06-21'),(4,'Diego','PE','2026-02-14'),(5,'Elena','CL','2026-05-30');
INSERT INTO productos VALUES (1,'Sensor','hardware',450),(2,'Cámara','hardware',1200),(3,'Licencia IA','software',800),(4,'Cable','accesorios',50),(5,'Dron','hardware',9500);
INSERT INTO pedidos VALUES (101,1,'2026-01-05','pagado'),(102,1,'2026-02-11','pagado'),(103,2,'2026-02-20','cancelado'),(104,3,'2026-03-03','pagado'),(105,4,'2026-03-15','enviado'),(106,1,'2026-04-01','enviado');
INSERT INTO detalle VALUES (101,1,2),(101,4,5),(102,3,1),(103,2,1),(104,2,2),(104,1,1),(105,3,3),(106,4,10);
"""
DB_B=SCHEMA+"""INSERT INTO clientes VALUES (1,'Iris','CL','2026-01-10'),(2,'Hugo','MX','2024-03-02'),(3,'Noa','MX','2025-12-31'),(4,'Leo','AR','2026-02-14'),(5,'Zoe','CO','2026-07-01'),(6,'Max','MX','2026-08-08');
INSERT INTO productos VALUES (1,'Router','redes',900),(2,'Antena','redes',300),(3,'Curso','software',650),(4,'Tornillo','accesorios',5),(5,'Servidor','hardware',42000),(6,'Robot','hardware',18000);
INSERT INTO pedidos VALUES (201,2,'2026-01-09','pagado'),(202,3,'2026-01-19','cancelado'),(203,3,'2026-05-02','pagado'),(204,6,'2026-05-09','enviado'),(205,6,'2026-06-30','pagado'),(206,4,'2026-07-07','pagado'),(207,6,'2026-08-01','enviado');
INSERT INTO detalle VALUES (201,5,1),(202,1,1),(203,2,4),(203,4,100),(204,3,2),(205,1,1),(205,3,1),(206,4,20),(207,2,2);
"""

M2=[]
M2.append(dict(id="m2-1",t="Diccionarios",ind="Comercio",icon="tag",min=12,meta="Guardar datos por nombre, contar y agrupar.",pasos=[
 T("Buscar por nombre, no por posición","<p>Un diccionario guarda pares <b>clave: valor</b>. Encontrar un dato tarda casi lo mismo con 10 elementos que con 10 millones.</p><p><code>.get(clave, defecto)</code> evita el error si la clave no existe.</p>",'stock = {"sensor": 12, "cable": 40}\nstock["dron"] = 3\nprint(stock["sensor"])\nprint(stock.get("motor", 0))'),
 V("El patrón de contar","Con esto se resumen ventas, errores o palabras. Observa cómo nace cada clave.",'ventas = ["cable", "dron", "cable"]\nconteo = {}\nfor v in ventas:\n    conteo[v] = conteo.get(v, 0) + 1\nprint(conteo)'),
 T("Recorrer y anidar","<p><code>.items()</code> entrega clave y valor en cada vuelta. Un diccionario puede contener listas y otros diccionarios: así llega casi toda la información de una API, en formato JSON.</p>",'pedido = {"id": 7, "cliente": {"pais": "MX"}, "piezas": [2, 5]}\nprint(pedido["cliente"]["pais"])\nprint(sum(pedido["piezas"]))\nfor clave, valor in {"a": 1, "b": 2}.items():\n    print(clave, valor)'),
 R("Suma el total vendido por categoría en <code>totales</code> e imprime el diccionario.",'ventas = [["hw", 100], ["sw", 50], ["hw", 25]]\ntotales = {}\n','ventas = [["hw", 100], ["sw", 50], ["hw", 25]]\ntotales = {}\nfor cat, monto in ventas:\n    totales[cat] = totales.get(cat, 0) + monto\nprint(totales)',[['["hw", 25]]','["sw", 10], ["red", 7]]']],[["\\bfor\\b","Recorre las ventas con un for."]],"En el for puedes separar cada par: for cat, monto in ventas. Luego usa get con 0."),
 Q("¿Qué pasa con d[\"x\"] si \"x\" no existe?",["Da un KeyError","Devuelve None","Crea la clave vacía"],"Para evitarlo usa d.get(\"x\") o revisa antes con in."),
 Q("Debes consultar millones de veces el precio de un producto por su código. ¿Qué usas?",["Un diccionario código: precio","Una lista de pares código y precio","Una lista ordenada por precio"],"En la lista tendrías que recorrerla cada vez. El diccionario va directo."),
 Q("¿Qué muestra este programa?",["2","1","3"],"La clave a se repite: la segunda asignación reemplaza el valor y no agrega otra clave.",'d = {"a": 1, "b": 2}\nd["a"] = 9\nprint(len(d))'),
],real="Una respuesta de cualquier API web se convierte en diccionarios y listas anidados. Saber navegarlos es la habilidad que más usarás al integrar servicios."))
M2.append(dict(id="m2-2",t="Tuplas, conjuntos y comprensiones",ind="Ciberseguridad",icon="chip",min=12,meta="Elegir la estructura correcta y transformar datos en una línea.",pasos=[
 T("Cada estructura tiene su trabajo","<p><b>Lista</b> <code>[1, 2]</code>: orden, se modifica<br><b>Tupla</b> <code>(1, 2)</code>: orden, no se modifica<br><b>Conjunto</b> <code>{1, 2}</code>: sin repetidos, búsqueda rápida<br><b>Diccionario</b>: clave y valor</p>",'ips = ["10.0.0.1", "10.0.0.7", "10.0.0.1"]\nunicas = set(ips)\nprint(len(unicas))\nprint("10.0.0.7" in unicas)'),
 T("Operar con conjuntos","<p><code>&amp;</code> lo que comparten<br><code>|</code> todo junto<br><code>-</code> lo que está en el primero y no en el segundo</p>",'intentos = {"ana", "bot1", "bot2"}\nbloqueados = {"bot1", "bot9"}\nprint(sorted(intentos & bloqueados))\nprint(sorted(intentos - bloqueados))'),
 T("Comprensiones","<p>Crean una lista a partir de otra en una sola línea: <b>qué guardar</b>, <b>de dónde</b> y <b>con qué condición</b>. Úsalas mientras se lean bien; si se complican, vuelve al for.</p>",'puertos = [22, 80, 443, 8080]\naltos = [p for p in puertos if p > 100]\nprint(altos)\ncuadrados = {n: n * n for n in range(3)}\nprint(cuadrados)'),
 R("Con una comprensión, crea <code>alertas</code> con los usuarios que tienen <b>5 o más</b> intentos fallidos, en MAYÚSCULAS. Imprime la lista.",'fallos = {"ana": 1, "luis": 7, "eva": 5}\n','fallos = {"ana": 1, "luis": 7, "eva": 5}\nalertas = [u.upper() for u, n in fallos.items() if n >= 5]\nprint(alertas)',[['"eva": 5}','"eva": 4, "teo": 30}']],[["\\[.+for .+in.+\\]","Resuélvelo con una comprensión entre corchetes."]],"[u.upper() for u, n in fallos.items() if ...]"),
 Q("¿Qué muestra este programa?",["3","4","[1, 2, 3]"],"El conjunto elimina el 2 repetido.",'print(len(set([1, 2, 2, 3])))'),
 Q("¿Cuál puede ser clave de un diccionario?",["Una tupla (19.4, -99.1)","Una lista [19.4, -99.1]","Un diccionario {\"lat\": 19.4}"],"Las claves deben ser inmutables. Por eso una coordenada en tupla sí sirve."),
 Q("¿Qué da [n for n in range(6) if n % 2]?",["[1, 3, 5]","[0, 2, 4]","[2, 4, 6]"],"n % 2 vale 1 en los impares, y 1 cuenta como verdadero."),
],real="Los sistemas de detección comparan millones de direcciones contra listas de amenazas conocidas. Con una lista normal sería lentísimo; con un conjunto, cada consulta es casi inmediata."))
M2.append(dict(id="m2-3",t="Errores y excepciones",ind="Aviación",icon="cloud",min=12,meta="Programas que fallan bien: detectar, manejar y avisar.",pasos=[
 T("Prever lo que puede fallar","<p>Archivos que faltan, redes caídas, datos corruptos. <code>try</code> intenta y <code>except</code> atiende un tipo de error <b>específico</b>.</p>",'lecturas = ["10500", "error", "10620"]\nfor x in lecturas:\n    try:\n        print("Altitud:", int(x))\n    except ValueError:\n        print("Lectura descartada")'),
 V("Qué líneas se saltan","Cuando algo falla dentro de try, el resto de ese bloque no se ejecuta. Observa <b>buenas</b>.",'datos = ["7", "x", "9"]\nbuenas = 0\ntotal = 0\nfor d in datos:\n    try:\n        total += int(d)\n        buenas += 1\n    except ValueError:\n        print("Malo:", d)\nprint(total, buenas)'),
 T("Lanzar tus propios errores","<p><code>raise</code> detiene el flujo cuando un dato no tiene sentido. Es mejor fallar pronto y claro que seguir con un valor absurdo.</p><p><code>finally</code> se ejecuta siempre: sirve para cerrar archivos y conexiones.</p>",'def velocidad(km, horas):\n    if horas <= 0:\n        raise ValueError("Horas debe ser positivo")\n    return km / horas\n\ntry:\n    print(velocidad(900, 0))\nexcept ValueError:\n    print("Dato inválido")\nfinally:\n    print("Fin del registro")'),
 R("Escribe <code>a_numero(texto)</code>: devuelve el entero, o <code>None</code> si no se puede convertir. No debe detenerse nunca con esos datos.",'def a_numero(texto):\n    \n\nprint(a_numero("42"))\nprint(a_numero("4x2"))','def a_numero(texto):\n    try:\n        return int(texto)\n    except ValueError:\n        return None\n\nprint(a_numero("42"))\nprint(a_numero("4x2"))',[['a_numero("42")','a_numero("")']],[["\\btry\\b","Usa try y except."],["except\\s+ValueError","Atrapa el error específico: except ValueError."]],"Dentro de try: return int(texto). En except ValueError: return None."),
 Q("¿Por qué evitar un except: vacío, sin tipo de error?",["Oculta fallas que no previste","Es más lento que los demás","Solo funciona una vez por programa"],"Atrapa todo, incluso tus errores de programación, y el problema aparece después en otro lado."),
 Q("Una API externa falla a veces. ¿Qué es lo más razonable?",["Reintentar pocas veces con espera creciente","Reintentar sin pausa hasta que responda","Ignorar el error y seguir sin avisar"],"Reintentar sin pausa puede tirar por completo un servicio que se estaba recuperando."),
 Q("¿Cuándo se ejecuta finally?",["Siempre, haya error o no","Solo cuando hubo un error","Solo cuando todo salió bien"],"Por eso es el lugar para liberar recursos."),
],real="En sistemas críticos, una lectura dudosa se descarta y se registra, y se usa otra fuente. El principio también vale para tu software: decide de antemano qué hará cuando algo falle."))
M2.append(dict(id="m2-4",t="Clases y objetos",ind="Robótica",icon="gear",min=14,meta="Modelar cosas con datos y comportamiento juntos.",pasos=[
 T("Un molde y sus copias","<p>Una <b>clase</b> es el molde; un <b>objeto</b> es cada pieza hecha con él. <code>__init__</code> prepara el objeto y <code>self</code> es «este objeto en particular».</p>",'class Robot:\n    def __init__(self, nombre):\n        self.nombre = nombre\n        self.bateria = 100\n\n    def mover(self, metros):\n        self.bateria -= metros\n\nr = Robot("R1")\nr.mover(30)\nprint(r.nombre, r.bateria)'),
 V("Cada objeto guarda lo suyo","Dos robots del mismo molde. Mira cómo cambia solo uno.",'class Robot:\n    def __init__(self, bateria):\n        self.bateria = bateria\n\n    def mover(self, m):\n        self.bateria -= m\n\na = Robot(100)\nb = Robot(50)\na.mover(20)\nprint(a.bateria, b.bateria)'),
 T("Heredar o componer","<p>La <b>herencia</b> extiende un molde: un Dron <i>es</i> un Robot. La <b>composición</b> une piezas: un Robot <i>tiene</i> una Batería.</p><p>Prefiere la composición. Las jerarquías largas de herencia se vuelven difíciles de cambiar.</p>",'class Robot:\n    def tipo(self):\n        return "terrestre"\n\nclass Dron(Robot):\n    def tipo(self):\n        return "aéreo"\n\nfor r in [Robot(), Dron()]:\n    print(r.tipo())'),
 R("Crea la clase <code>Cuenta</code> con <code>saldo</code> inicial 0, <code>depositar(monto)</code> y <code>retirar(monto)</code>. Si el retiro es mayor que el saldo, no cambia nada y devuelve <code>False</code>; si procede, devuelve <code>True</code>.",'class Cuenta:\n    def __init__(self):\n        \n\nc = Cuenta()\nc.depositar(100)\nprint(c.retirar(150))\nprint(c.retirar(30))\nprint(c.saldo)','class Cuenta:\n    def __init__(self):\n        self.saldo = 0\n\n    def depositar(self, monto):\n        self.saldo += monto\n\n    def retirar(self, monto):\n        if monto > self.saldo:\n            return False\n        self.saldo -= monto\n        return True\n\nc = Cuenta()\nc.depositar(100)\nprint(c.retirar(150))\nprint(c.retirar(30))\nprint(c.saldo)',[["c.retirar(150)","c.retirar(100)"]],[["self\\.saldo","Guarda el saldo en self.saldo."]],"Todos los métodos llevan self como primer parámetro. En retirar, revisa primero si alcanza."),
 Q("¿Qué es self?",["El objeto sobre el que se llamó el método","La clase de la que salen los objetos","Una copia de respaldo del objeto"],"En a.mover(20), self es a."),
 Q("¿Cuándo basta con una función en lugar de una clase?",["Cuando no hay datos que conservar entre llamadas","Cuando el programa tiene más de cien líneas","Cuando el resultado es un número decimal"],"Una clase vale la pena si hay estado y operaciones sobre él."),
 Q("¿Qué relación describe mejor «un auto tiene un motor»?",["Composición","Herencia","Recursión"],"«Tiene un» sugiere composición; «es un», herencia."),
],real="Los marcos de trabajo web, las bibliotecas de nube y las de IA se usan creando objetos: un cliente de almacenamiento, una sesión, un modelo. Entender self y los métodos te permite leer su documentación."))
M2.append(dict(id="m2-5",t="Pruebas y código limpio",ind="Banca",icon="coin",min=12,meta="Comprobar tu código automáticamente y hacerlo legible.",pasos=[
 T("Una prueba es código que revisa código","<p><code>assert</code> detiene el programa si algo no se cumple. En proyectos reales se usa <b>pytest</b>, que ejecuta cientos de pruebas en segundos cada vez que cambias algo.</p>",'def interes(capital, tasa):\n    return capital * tasa / 100\n\nassert interes(1000, 5) == 50\nassert interes(0, 5) == 0\nprint("Pruebas en verde")'),
 T("Qué probar","<p>El caso normal, los <b>bordes</b> (cero, vacío, el límite exacto) y lo inválido. La mayoría de los errores vive en los bordes.</p><p>Cuando encuentres un error, escribe primero la prueba que lo reproduce y después corrígelo: así no vuelve.</p>",'def nivel(puntos):\n    return "oro" if puntos >= 100 else "base"\n\nfor p, esperado in [(99, "base"), (100, "oro"), (101, "oro")]:\n    assert nivel(p) == esperado\nprint("Bordes revisados")'),
 T("Nombres que explican","<p>El código se lee muchas más veces de las que se escribe. Funciones cortas que hacen una cosa, nombres claros y nada de números sueltos sin explicación.</p>",'# Difícil: def f(a): return a * 1.16\nIVA = 0.16\n\ndef precio_con_iva(precio):\n    return round(precio * (1 + IVA), 2)\n\nprint(precio_con_iva(100))'),
 B("Esta función debe dar descuento <b>desde</b> 1000. Una prueba con 1000 exactos falla. Toca la línea con el error.",'def total(compra):\n    descuento = 0\n    if compra > 1000:\n        descuento = compra * 0.10\n    return compra - descuento',3,"«Desde 1000» incluye el 1000, así que debe ser >=. Es el clásico error de borde."),
 R("Arregla <code>promedio</code> para que pase las tres pruebas. No cambies los assert.",'def promedio(v):\n    return sum(v) / 2\n\nassert promedio([10, 20]) == 15\nassert promedio([6]) == 6\nassert promedio([]) == 0\nprint("Pruebas en verde")','def promedio(v):\n    if not v:\n        return 0\n    return sum(v) / len(v)\n\nassert promedio([10, 20]) == 15\nassert promedio([6]) == 6\nassert promedio([]) == 0\nprint("Pruebas en verde")',[["promedio([6]) == 6","promedio([1, 2, 6]) == 3"],['print("Pruebas','assert promedio([4, 4, 4, 4]) == 4\nprint("Pruebas']],hint="Divide entre len(v) y atiende antes el caso de la lista vacía."),
 Q("Encuentras un error en producción. ¿Qué haces primero para corregirlo?",["Escribir una prueba que lo reproduzca","Reescribir el módulo desde cero","Quitar las pruebas que fallan"],"La prueba demuestra que entendiste el error, y luego que lo resolviste."),
 Q("Una IA te genera una función que parece correcta. ¿Qué sigue?",["Leerla, entenderla y probarla con casos de borde","Usarla tal cual, porque compila sin errores","Pedir otra versión y elegir la más larga"],"El código generado puede verse bien y fallar en los bordes. La responsabilidad de lo que publicas es tuya."),
 Q("¿Qué valores prueban mejor la regla «mayores de 18 o más»?",["17, 18 y 19","5, 40 y 80","18, 18 y 18"],"Justo antes, en y después del límite."),
],real="Los equipos profesionales no integran un cambio si las pruebas fallan. Con asistentes de IA escribiendo cada vez más código, saber especificar y verificar vale más que teclear rápido."))
M2.append(dict(id="m2-6",t="Qué tan rápido crece",ind="Videojuegos y buscadores",icon="bolt",min=12,meta="Notación O grande: elegir soluciones que aguanten datos reales.",pasos=[
 T("No midas segundos, mide crecimiento","<p>¿Qué pasa si los datos se multiplican por 10?</p><p><b>O(1)</b>: igual<br><b>O(log n)</b>: casi igual<br><b>O(n)</b>: 10 veces más<br><b>O(n log n)</b>: un poco más de 10<br><b>O(n²)</b>: 100 veces más</p>",'n = 1000\npasos = 0\nfor i in range(n):\n    pasos += 1\nprint("Un ciclo:", pasos)\nprint("Dos anidados:", n * n)'),
 X("Mueve la cantidad de datos","Tiempos aproximados suponiendo 10 millones de operaciones por segundo.","bigo"),
 V("Búsqueda binaria","En datos <b>ordenados</b>, cada paso descarta la mitad. Un millón de elementos se resuelve en unos 20 pasos.",'v = [3, 8, 12, 20, 31, 47, 58]\nmeta = 31\nizq, der = 0, len(v) - 1\nwhile izq <= der:\n    medio = (izq + der) // 2\n    if v[medio] == meta:\n        break\n    elif v[medio] < meta:\n        izq = medio + 1\n    else:\n        der = medio - 1\nprint("Posición:", medio)'),
 R("Esta solución compara todos contra todos. Reescribe <code>hay_repetidos</code> para que recorra la lista <b>una sola vez</b>, usando un conjunto.",'def hay_repetidos(v):\n    for i in range(len(v)):\n        for j in range(len(v)):\n            if i != j and v[i] == v[j]:\n                return True\n    return False\n\nprint(hay_repetidos([4, 7, 4]))\nprint(hay_repetidos([1, 2, 3]))','def hay_repetidos(v):\n    return len(set(v)) != len(v)\n\nprint(hay_repetidos([4, 7, 4]))\nprint(hay_repetidos([1, 2, 3]))',[["[1, 2, 3]","[]"]],[["set\\(","Usa un conjunto: set()."]],"Un set elimina repetidos. ¿Qué pasa con su tamaño?"),
 Q("Dos ciclos for anidados sobre la misma lista suelen ser",["O(n²)","O(n)","O(log n)"],"Por cada elemento recorres todos los demás."),
 Q("¿Qué requisito tiene la búsqueda binaria?",["Que los datos estén ordenados","Que los datos sean enteros","Que haya más de cien datos"],"Sin orden no puedes saber qué mitad descartar."),
 Q("Tu consulta tarda 1 s con 1000 datos y es O(n²). ¿Cuánto tardará con 10 000?",["Unos 100 segundos","Unos 10 segundos","Unos 2 segundos"],"10 veces más datos, 10² = 100 veces más tiempo."),
],real="Una pantalla que funciona con tus 50 registros de prueba puede colapsar con los 500 mil de un cliente. Preguntar «¿y si crece 100 veces?» es un hábito que distingue a un desarrollador con experiencia. Practícalo en el Dojo."))

M3=[]
M3.append(dict(id="m3-1",t="Preguntar a una base de datos",ind="Comercio",icon="tag",min=10,meta="SELECT, WHERE y ORDER BY sobre datos reales.",pasos=[
 S_("Tablas, filas y columnas","<p>SQL es el lenguaje para hablar con bases de datos relacionales. Tú describes <b>qué</b> quieres; el motor decide <b>cómo</b> obtenerlo.</p><p>Aquí tienes una tienda con <code>clientes</code>, <code>productos</code>, <code>pedidos</code> y <code>detalle</code>. El asterisco significa «todas las columnas».</p>","SELECT * FROM productos;"),
 S_("Elegir columnas y filtrar","<p><code>WHERE</code> deja solo las filas que cumplen. Los textos van con comilla simple y la igualdad es un solo <code>=</code>.</p>","SELECT nombre, precio\nFROM productos\nWHERE categoria = 'hardware' AND precio < 5000;"),
 S_("Ordenar y limitar","<p><code>ORDER BY</code> ordena (<code>DESC</code> de mayor a menor) y <code>LIMIT</code> corta. Sin ORDER BY, <b>el orden no está garantizado</b>.</p>","SELECT nombre, precio\nFROM productos\nORDER BY precio DESC\nLIMIT 2;"),
 RS("Muestra <code>nombre</code> y <code>alta</code> de los clientes de México (<code>'MX'</code>), del alta más reciente a la más antigua.","SELECT nombre, alta FROM clientes WHERE pais = 'MX' ORDER BY alta DESC;","SELECT \nFROM clientes\n","El orden de las partes es SELECT, FROM, WHERE, ORDER BY. Las fechas con formato año-mes-día se ordenan bien como texto."),
 Q("¿En qué orden se escriben?",["SELECT, FROM, WHERE, ORDER BY","FROM, SELECT, ORDER BY, WHERE","SELECT, WHERE, FROM, ORDER BY"],"Primero qué columnas, de dónde, con qué filtro y en qué orden."),
 Q("¿Cómo encuentras filas donde telefono está vacío (NULL)?",["WHERE telefono IS NULL","WHERE telefono = NULL","WHERE telefono = ''"],"NULL significa «desconocido», y nada es igual a lo desconocido. Por eso existe IS NULL."),
 Q("¿Por qué evitar SELECT * en una aplicación?",["Trae datos de más y se rompe si cambia la tabla","Está prohibido en las bases de datos modernas","Devuelve las filas en orden aleatorio"],"Pedir solo lo necesario ahorra red y memoria, y deja claro de qué dependes."),
],real="SQL tiene más de 50 años y sigue siendo de las habilidades más pedidas: lo usan desarrolladores, analistas y equipos de IA para preparar datos."))
M3.append(dict(id="m3-2",t="Resumir con grupos",ind="Finanzas",icon="coin",min=12,meta="COUNT, SUM, AVG, GROUP BY y HAVING.",pasos=[
 S_("De muchas filas a un número","<p><code>COUNT</code>, <code>SUM</code>, <code>AVG</code>, <code>MIN</code> y <code>MAX</code> resumen columnas. Con <code>AS</code> le pones nombre al resultado.</p>","SELECT COUNT(*) AS cuantos,\n       MAX(precio) AS mas_caro\nFROM productos;"),
 S_("Un resumen por grupo","<p><code>GROUP BY</code> forma montones con el mismo valor y calcula uno por uno.</p>","SELECT estado, COUNT(*) AS pedidos\nFROM pedidos\nGROUP BY estado\nORDER BY pedidos DESC, estado;"),
 S_("Filtrar grupos","<p><code>WHERE</code> filtra filas <b>antes</b> de agrupar. <code>HAVING</code> filtra grupos <b>después</b>.</p>","SELECT categoria, AVG(precio) AS promedio\nFROM productos\nWHERE precio > 100\nGROUP BY categoria\nHAVING COUNT(*) >= 2;"),
 RS("Por cada <code>cliente_id</code>, cuenta sus pedidos que <b>no</b> estén cancelados, en una columna <code>total</code>. Muestra solo a quienes tengan <b>2 o más</b>.","SELECT cliente_id, COUNT(*) AS total FROM pedidos WHERE estado <> 'cancelado' GROUP BY cliente_id HAVING COUNT(*) >= 2;","SELECT cliente_id, COUNT(*) AS total\nFROM pedidos\n","WHERE estado <> 'cancelado' va antes de GROUP BY; HAVING COUNT(*) >= 2 va al final."),
 Q("¿Dónde filtras «categorías con más de 10 productos»?",["En HAVING, porque depende del conteo","En WHERE, porque es una condición","En ORDER BY, porque son los mayores"],"El conteo existe hasta después de agrupar."),
 Q("Si una columna tiene NULL en 3 de 10 filas, ¿qué da COUNT(columna)?",["7","10","3"],"COUNT(columna) ignora los NULL; COUNT(*) cuenta filas."),
 Q("¿Qué da un SELECT con COUNT(*) sin GROUP BY?",["Una sola fila con el total","Una fila por cada registro","Un error de sintaxis"],"Toda la tabla se trata como un único grupo."),
],real="Casi cualquier gráfica de un tablero empresarial es un GROUP BY por debajo: ventas por mes, fallas por equipo, usuarios activos por día."))
M3.append(dict(id="m3-3",t="Unir tablas",ind="Logística",icon="truck",min=15,meta="INNER JOIN, LEFT JOIN y cómo no duplicar datos.",pasos=[
 S_("Los datos viven separados","<p>El pedido guarda solo el <code>cliente_id</code>. <code>JOIN</code> junta las filas que coinciden según la condición <code>ON</code>. Los alias (<code>p</code>, <code>c</code>) acortan la escritura.</p>","SELECT p.id, c.nombre, p.estado\nFROM pedidos p\nJOIN clientes c ON c.id = p.cliente_id\nORDER BY p.id;"),
 dict(k="join",t="Míralo emparejar",h="Avanza cliente por cliente. Cambia el tipo de unión y compara qué pasa con quien no tiene pedidos."),
 S_("Más de dos tablas","<p>Encadena uniones. El importe sale de multiplicar cantidad por precio y sumar por pedido.</p>","SELECT d.pedido_id, SUM(d.cantidad * p.precio) AS importe\nFROM detalle d\nJOIN productos p ON p.id = d.producto_id\nGROUP BY d.pedido_id\nORDER BY importe DESC\nLIMIT 3;"),
 RS("Lista el <code>nombre</code> de <b>todos</b> los clientes y cuántos pedidos tienen, en la columna <code>pedidos</code>. Quien no tenga debe aparecer con 0. Ordena por nombre.","SELECT c.nombre, COUNT(p.id) AS pedidos FROM clientes c LEFT JOIN pedidos p ON p.cliente_id = c.id GROUP BY c.id, c.nombre ORDER BY c.nombre;","SELECT c.nombre, \nFROM clientes c\n","Usa LEFT JOIN y cuenta p.id, no *. COUNT(*) contaría 1 para quien no tiene pedidos."),
 RS("Encuentra el <code>nombre</code> de los productos que <b>nunca</b> se han vendido (no aparecen en <code>detalle</code>).","SELECT p.nombre FROM productos p LEFT JOIN detalle d ON d.producto_id = p.id WHERE d.producto_id IS NULL;","SELECT p.nombre\nFROM productos p\n","LEFT JOIN con detalle y luego WHERE d.producto_id IS NULL. También sirve NOT EXISTS."),
 Q("Quieres ver también a los clientes sin pedidos. ¿Qué unión usas desde clientes?",["LEFT JOIN","INNER JOIN","CROSS JOIN"],"LEFT conserva todas las filas de la izquierda y rellena con NULL."),
 Q("Unes pedidos con detalle y la suma del costo de envío sale inflada. ¿Por qué?",["El envío se repite por cada renglón del detalle","SUM no funciona después de un JOIN","Los pedidos cancelados cuentan doble"],"Una unión uno a muchos repite las filas del lado «uno». Suma antes de unir."),
 Q("¿Qué pasa si olvidas la condición de unión?",["Se combina cada fila con todas las demás","Se unen solas por la columna id","La consulta no devuelve ninguna fila"],"Es un producto cartesiano: 1000 por 1000 filas da un millón."),
],real="El error de sumas infladas por una unión uno a muchos es de los más comunes en reportes de negocio, y pasa desapercibido porque la consulta corre sin quejarse. Compara siempre el total contra una cifra conocida."))
M3.append(dict(id="m3-4",t="Diseñar tablas",ind="Salud",icon="heart",min=12,meta="Claves, relaciones, normalización y reglas.",pasos=[
 T("Cada dato en un solo lugar","<p><b>Clave primaria</b>: identifica una fila.<br><b>Clave foránea</b>: apunta a una fila de otra tabla.</p><p>Normalizar es evitar repetir: si el teléfono del paciente está en cada cita, al cambiarlo tendrás versiones contradictorias.</p>"),
 D("El modelo de una clínica","Sigue las relaciones entre tablas.",[["pac","Pacientes",22,18],["med","Médicos",78,18],["cit","Citas",50,50],["rec","Recetas",22,82],["far","Medicinas",78,82]],[["pac","cit"],["med","cit"],["cit","rec"],["rec","far"]],
  [[["pac","med"],[],"Paciente y médico existen por su cuenta. Cada uno tiene su clave primaria."],[["pac","cit","med"],["pac-cit","med-cit"],"Una cita apunta a un paciente y a un médico. Un paciente tiene muchas citas: relación uno a muchos."],[["cit","rec"],["cit-rec"],"De una cita pueden salir varias recetas."],[["rec","far"],["rec-far"],"Una receta lleva varias medicinas y una medicina está en muchas recetas: muchos a muchos. Se resuelve con una tabla intermedia, como «detalle» en la tienda."]]),
 T("Que la base cuide las reglas","<p>Las restricciones impiden datos imposibles aunque la aplicación falle:</p><p><code>NOT NULL</code>: obligatorio<br><code>UNIQUE</code>: sin repetir<br><code>CHECK</code>: cumple una condición<br><code>REFERENCES</code>: debe existir en la otra tabla</p>"),
 B("Se guardaron citas de pacientes que no existen. ¿Qué línea hay que corregir?","CREATE TABLE citas (\n  id INTEGER PRIMARY KEY,\n  paciente_id INTEGER,\n  medico_id INTEGER NOT NULL REFERENCES medicos(id),\n  fecha TEXT NOT NULL,\n  minutos INTEGER CHECK (minutos > 0)\n);",3,"Falta NOT NULL REFERENCES pacientes(id). Con eso, la base rechaza una cita sin paciente válido."),
 Q("Un alumno toma muchos cursos y un curso tiene muchos alumnos. ¿Cómo lo guardas?",["Con una tabla intermedia de inscripciones","Con una lista de cursos dentro de alumnos","Con una tabla por cada curso"],"La tabla intermedia guarda un renglón por pareja, y ahí caben datos como la calificación."),
 Q("¿Cuándo conviene repetir datos a propósito (desnormalizar)?",["Cuando mediste que la lectura es lenta","Siempre, para escribir menos uniones","Nunca, porque es un error de diseño"],"Primero normaliza. Desnormaliza después, con una medición que lo justifique."),
 Q("Guardas el precio en el renglón del pedido, además de en productos. ¿Es un error?",["No, es el precio histórico al comprar","Sí, porque viola la normalización","Sí, porque ocupa el doble de espacio"],"Son datos distintos: el precio de hoy y el que se cobró ese día."),
],real="Un mal modelo de datos es lo más caro de corregir en un sistema, porque todo el código depende de él. Vale la pena dibujarlo antes de programar."))
M3.append(dict(id="m3-5",t="Índices y transacciones",ind="Banca",icon="bolt",min=14,meta="Hacer rápidas las consultas y seguras las escrituras.",pasos=[
 T("El índice del libro","<p>Sin índice, la base revisa <b>toda</b> la tabla. Con índice salta directo, como al buscar en el índice de un libro.</p><p>El costo: ocupan espacio y cada escritura debe actualizarlos. Indexa lo que filtras, unes u ordenas con frecuencia.</p>"),
 S_("Pregúntale cómo lo hará","<p><code>EXPLAIN QUERY PLAN</code> muestra el plan en SQLite. <b>SCAN</b> recorre todo; <b>SEARCH</b> usa un índice. PostgreSQL y MySQL tienen su propio <code>EXPLAIN</code>.</p>","EXPLAIN QUERY PLAN\nSELECT * FROM pedidos WHERE cliente_id = 1;"),
 S_("Ahora con índice","<p>Misma consulta, otro plan.</p>","CREATE INDEX idx_cliente ON pedidos(cliente_id);\nEXPLAIN QUERY PLAN\nSELECT * FROM pedidos WHERE cliente_id = 1;"),
 T("Todo o nada","<p>Una transferencia son dos escrituras: restar y sumar. Si se corta la luz a la mitad, el dinero desaparece.</p><p>Una <b>transacción</b> las agrupa: <code>BEGIN</code>, los cambios y <code>COMMIT</code>. Si algo falla, <code>ROLLBACK</code> deshace todo. A estas garantías se les llama <b>ACID</b>.</p>"),
 O("Ordena una transferencia segura.","BEGIN;\nUPDATE cuentas SET saldo = saldo - 100 WHERE id = 1;\nUPDATE cuentas SET saldo = saldo + 100 WHERE id = 2;\nCOMMIT;","Los cambios quedan entre BEGIN y COMMIT: se aplican juntos o no se aplica ninguno."),
 B("Este código permite que un atacante lea toda la tabla. ¿Cuál es la línea peligrosa?",'def buscar(conexion, correo):\n    cur = conexion.cursor()\n    sql = f"SELECT * FROM usuarios WHERE correo = \'{correo}\'"\n    cur.execute(sql)\n    return cur.fetchone()',3,"Pegar datos del usuario dentro del SQL permite inyección. Usa parámetros: cur.execute(\"... WHERE correo = ?\", (correo,))."),
 Q("¿Por qué no indexar todas las columnas?",["Cada escritura se vuelve más lenta","Las consultas dejan de funcionar","Los índices borran los repetidos"],"Cada INSERT o UPDATE debe actualizar todos los índices afectados."),
 Q("Una consulta es lenta. ¿Cuál es el primer paso?",["Revisar su plan de ejecución","Comprar un servidor más grande","Pasar los datos a NoSQL"],"El plan te dice si está recorriendo la tabla completa y dónde se va el tiempo."),
 Q("¿Qué garantiza la atomicidad?",["Que se aplican todos los cambios o ninguno","Que la consulta tarda menos de un segundo","Que los datos quedan cifrados en disco"],"Es la A de ACID."),
],real="La inyección SQL se conoce desde hace décadas y sigue apareciendo en auditorías. Se evita por completo con consultas parametrizadas: nunca armes SQL pegando textos."))
M3.append(dict(id="m3-6",t="SQL avanzado y NoSQL",ind="Datos e IA",icon="chip",min=15,meta="CTE, funciones de ventana y cómo elegir una base.",pasos=[
 S_("Consultas por partes: CTE","<p><code>WITH</code> le pone nombre a un paso intermedio. Se lee de arriba hacia abajo, como un programa.</p>","WITH importes AS (\n  SELECT d.pedido_id, SUM(d.cantidad * p.precio) AS importe\n  FROM detalle d JOIN productos p ON p.id = d.producto_id\n  GROUP BY d.pedido_id\n)\nSELECT ROUND(AVG(importe), 2) AS ticket_medio\nFROM importes;"),
 S_("Funciones de ventana","<p><code>GROUP BY</code> aplasta las filas. <code>OVER</code> calcula sobre el grupo <b>sin perderlas</b>: posiciones, acumulados, comparación con la fila anterior.</p>","SELECT cliente_id, fecha,\n       ROW_NUMBER() OVER (\n         PARTITION BY cliente_id ORDER BY fecha\n       ) AS num\nFROM pedidos\nORDER BY cliente_id, fecha;"),
 RS("Muestra el <b>último</b> pedido de cada cliente: <code>cliente_id</code>, <code>id</code> y <code>fecha</code>, ordenado por <code>cliente_id</code>.","WITH r AS (SELECT cliente_id, id, fecha, ROW_NUMBER() OVER (PARTITION BY cliente_id ORDER BY fecha DESC) AS n FROM pedidos) SELECT cliente_id, id, fecha FROM r WHERE n = 1 ORDER BY cliente_id;","WITH r AS (\n  SELECT cliente_id, id, fecha,\n         \n  FROM pedidos\n)\nSELECT cliente_id, id, fecha\nFROM r\n","ROW_NUMBER() con PARTITION BY cliente_id ORDER BY fecha DESC, y afuera quédate con el número 1."),
 T("¿Y NoSQL?","<p><b>Relacional</b> (PostgreSQL): la opción por defecto<br><b>Documentos</b> (MongoDB): estructuras flexibles<br><b>Clave-valor</b> (Redis, DynamoDB): acceso directo y muy rápido<br><b>Columnar</b> (BigQuery, ClickHouse): análisis de grandes volúmenes<br><b>Vectorial</b> (pgvector y otras): buscar por significado, base de los sistemas RAG</p><p>No son bandos: un sistema grande suele combinar dos o tres.</p>"),
 M("Una app nueva de reservas médicas: pagos, citas y reportes sencillos. ¿Qué decisiones son razonables? Elige todas.",[["Empezar con PostgreSQL",True,"Hay relaciones claras y dinero de por medio: necesitas transacciones."],["Usar una base distinta para cada tabla",False,"Pierdes uniones y transacciones, y multiplicas la operación."],["Agregar Redis solo si mides que hace falta",True,"La caché añade complejidad. Primero mide."],["Elegir MongoDB porque «escala más»",False,"PostgreSQL atiende muchísimo antes de quedarse corto, y aquí los datos son relacionales."]]),
 Q("¿Qué diferencia a OVER de GROUP BY?",["OVER conserva cada fila","OVER es solo para fechas","OVER elimina los repetidos"],"Por eso puedes mostrar el pedido y su posición a la vez."),
 Q("Necesitas encontrar documentos «parecidos en significado» a una pregunta. ¿Qué tipo de búsqueda usas?",["Vectorial, con embeddings","Por clave primaria exacta","Alfabética con ORDER BY"],"Los embeddings convierten el texto en números donde lo parecido queda cerca."),
 Q("¿Qué base conviene por defecto para un sistema de negocio nuevo?",["Una relacional","Una de grafos","Una vectorial"],"Flexible, madura y con transacciones. Cambia cuando un problema medido lo pida."),
],real="Las funciones de ventana aparecen mucho en entrevistas técnicas para puestos de datos y backend. Los retos SQL del Dojo te dan práctica con ellas."))

M6=[]
M6.append(dict(id="m6-1",t="Qué estás rentando",ind="Todas las industrias",icon="cloud",min=10,meta="Regiones, zonas, modelos de servicio y responsabilidades.",pasos=[
 T("Computadoras de alguien más, con API","<p>La nube permite pedir servidores, bases o redes con una llamada y pagar por uso. Los tres grandes proveedores son <b>AWS</b>, <b>Azure</b> y <b>Google Cloud</b>. Los conceptos se repiten; cambian los nombres.</p>"),
 D("Regiones y zonas","Una región es una ubicación geográfica. Dentro hay zonas: centros de datos separados entre sí.",[["u","Usuarios",50,10],["b","Balanceador",50,34],["z1","Zona A",20,62],["z2","Zona B",80,62],["r2","Otra región",50,90]],[["u","b"],["b","z1"],["b","z2"],["z1","r2"],["z2","r2"]],
  [[["u","b","z1"],["u-b","b-z1"],"Todo en una zona. Es lo más simple, pero si esa zona falla, te caes."],[["u","b","z1","z2"],["u-b","b-z1","b-z2"],"Dos zonas: una puede fallar y sigues en pie. Es el mínimo sensato en producción."],[["u","b","z1","z2","r2"],["u-b","b-z1","b-z2","z1-r2","z2-r2"],"Copia en otra región: protege de un desastre regional. Cuesta más y complica los datos."]]),
 T("Cuánto administras tú","<p><b>IaaS</b>, máquinas virtuales: tú cuidas el sistema operativo y todo lo de arriba<br><b>PaaS</b>, plataforma: entregas código o un contenedor<br><b>Serverless</b>: entregas funciones, pagas por ejecución<br><b>SaaS</b>: usas el producto terminado</p><p><b>Responsabilidad compartida:</b> el proveedor protege la infraestructura; tú, tus datos, permisos y configuración.</p>"),
 T("El diccionario de proveedores","<p><b>Máquinas:</b> EC2, Virtual Machines, Compute Engine<br><b>Archivos:</b> S3, Blob Storage, Cloud Storage<br><b>Funciones:</b> Lambda, Azure Functions, Cloud Run functions<br><b>Kubernetes:</b> EKS, AKS, GKE</p><p class='mut'>En orden: AWS, Azure, Google Cloud. Aprende uno a fondo; los otros se aprenden por comparación.</p>"),
 Q("Se filtran datos porque dejaste un almacenamiento público. ¿De quién es la responsabilidad?",["Tuya: la configuración te corresponde","Del proveedor: es su infraestructura","De nadie: es un riesgo de la nube"],"El proveedor cuida el edificio y el hardware. Los permisos los decides tú."),
 Q("¿Qué mínimo recomendarías para una tienda en producción?",["Dos zonas de una región","Una zona con un servidor grande","Cinco regiones en tres proveedores"],"Una zona es frágil; cinco regiones es un costo y una complejidad que casi nadie necesita."),
 Q("Equipo de 3 personas, producto nuevo. ¿Qué modelo suele convenir?",["PaaS o serverless, para operar menos","IaaS, para controlar el sistema operativo","Un centro de datos propio"],"El tiempo del equipo es lo más escaso al inicio."),
],real="Muchas empresas tienen una mezcla de sistemas propios y nube. Saber cuándo no mover algo, por costo, latencia o regulación, también es parte del trabajo."))
M6.append(dict(id="m6-2",t="El viaje de una petición",ind="Medios y streaming",icon="map",min=12,meta="DNS, CDN, balanceador, red privada y base de datos.",pasos=[
 D("Desde que tocas «reproducir»","Avanza y observa por dónde pasa.",[["u","Celular",16,12],["d","DNS",82,12],["c","CDN",16,42],["b","Balanceador",82,42],["a","App",82,68],["r","Caché",16,72],["q","Base de datos",60,92]],[["u","d"],["u","c"],["c","b"],["b","a"],["a","r"],["a","q"]],
  [[["u","d"],["u-d"],"DNS traduce el nombre del sitio a una dirección."],[["u","c"],["u-c"],"La CDN tiene copias de imágenes y video cerca de ti. Si está ahí, el viaje termina."],[["c","b"],["c-b"],"Lo dinámico sigue hasta el balanceador, que reparte entre servidores sanos."],[["b","a"],["b-a"],"Un servidor de la aplicación atiende tu petición y verifica quién eres."],[["a","r"],["a-r"],"Busca primero en la caché: responde en alrededor de un milisegundo."],[["a","q"],["a-q"],"Si no estaba, consulta la base y guarda una copia en la caché para el siguiente."]]),
 T("La red privada","<p>Una <b>VPC</b> es tu red dentro de la nube. Se divide en <b>subredes</b>:</p><p><b>Pública</b>: solo lo que debe verse desde internet, como el balanceador<br><b>Privada</b>: aplicación y base de datos, sin acceso directo desde afuera</p><p>Los <b>grupos de seguridad</b> dicen quién habla con quién y por qué puerto. HTTPS usa el 443.</p>"),
 B("Reglas de entrada de la base de datos. Una la expone a todo internet. ¿Cuál?","regla_1: puerto 5432, origen: grupo-app\nregla_2: puerto 5432, origen: grupo-respaldos\nregla_3: puerto 5432, origen: 0.0.0.0/0\nregla_4: puerto 9100, origen: grupo-monitoreo",3,"0.0.0.0/0 significa cualquier dirección. Una base de datos solo debe aceptar a la aplicación y a los servicios internos."),
 M("Un sitio de noticias se vuelve lento con usuarios de otros continentes. ¿Qué ayuda? Elige todas.",[["Servir imágenes desde una CDN",True,"Acerca el contenido y descarga tu servidor."],["Guardar en caché las notas más leídas",True,"Evita repetir la misma consulta miles de veces."],["Hacer pública la base de datos",False,"No acelera nada y abre un hueco enorme."],["Comprimir y reducir las imágenes",True,"Menos bytes por el mismo cable."]]),
 Q("¿Qué problema introduce una caché?",["Puede servir datos viejos","Hace más lenta la base de datos","Obliga a usar una sola zona"],"Por eso se le pone caducidad y se decide qué puede estar desactualizado unos segundos."),
 Q("¿Dónde colocas la base de datos?",["En una subred privada","En una subred pública","En la CDN"],"Nadie de internet tiene por qué tocarla directamente."),
 Q("¿Qué hace un balanceador si un servidor deja de responder?",["Deja de enviarle tráfico","Lo repara y reinicia siempre","Apaga los demás servidores"],"Usa verificaciones de salud y manda el tráfico a los sanos."),
],real="Cuando algo está lento, un ingeniero recorre este mismo camino en orden: DNS, CDN, balanceador, aplicación, caché, base. Tener el mapa en la cabeza ahorra horas."))
M6.append(dict(id="m6-3",t="Cómputo que escala",ind="Venta de boletos",icon="bolt",min=14,meta="Servidores, contenedores, funciones y autoescalado.",pasos=[
 T("Crecer hacia arriba o hacia los lados","<p><b>Vertical</b>: una máquina más grande. Simple, con límite y un solo punto de falla.<br><b>Horizontal</b>: más máquinas iguales. Requiere que la aplicación <b>no guarde estado</b> en su memoria o disco: la sesión y los archivos van en servicios externos.</p>"),
 X("Abre la venta de un concierto","Cada servidor atiende 200 peticiones por segundo. Sube el tráfico y mantén la latencia baja sin gastar de más.","escala"),
 T("Contenedores","<p>Un contenedor empaqueta tu aplicación con sus dependencias: corre igual en tu laptop y en producción. <b>Docker</b> los construye y <b>Kubernetes</b> los opera en grupo: los reparte, reinicia y escala.</p><p>No empieces con Kubernetes si un servicio administrado de contenedores te basta.</p>"),
 B("Esta imagen de Docker reinstala todas las dependencias cada vez que cambias una línea de código. ¿Qué línea está fuera de lugar?","FROM python:3.13-slim\nWORKDIR /app\nCOPY . .\nCOPY requirements.txt .\nRUN pip install -r requirements.txt\nCMD [\"python\", \"app.py\"]",3,"Docker guarda cada paso en caché. Si copias todo el código antes de instalar, cualquier cambio invalida la instalación. COPY . . va después de RUN pip install."),
 X("¿Función o servidor?","Mueve el volumen mensual. Precios <b>hipotéticos</b>, solo para ver la forma del costo.","costo"),
 Q("¿Qué impide escalar horizontalmente?",["Guardar sesiones en la memoria del servidor","Usar una base de datos externa","Tener un balanceador al frente"],"Si la sesión vive en un servidor, al caer en otro el usuario pierde su carrito."),
 Q("Procesar una imagen cada vez que alguien la sube, unas 200 al día. ¿Qué conviene?",["Una función serverless","Un clúster de Kubernetes","Tres servidores encendidos todo el día"],"Trabajo corto y esporádico: pagas solo cuando se ejecuta."),
 Q("El autoescalado tarda 2 minutos y la venta abre a las 10:00 en punto. ¿Qué haces?",["Escalar antes de la hora y usar una fila virtual","Confiar en que reaccionará a tiempo","Quitar el límite máximo de servidores"],"El autoescalado reacciona; no adivina. Un pico previsto se prepara."),
],real="En su encuesta publicada en enero de 2026, la CNCF reporta que 82% de quienes usan contenedores corre Kubernetes en producción. Es una habilidad con demanda, pero se aprende mejor después de dominar contenedores y redes."))
M6.append(dict(id="m6-4",t="Datos, colas y eventos",ind="Reparto a domicilio",icon="truck",min=12,meta="Elegir almacenamiento y desacoplar servicios.",pasos=[
 T("Tres formas de guardar","<p><b>Objetos</b> (S3 y similares): archivos por nombre, barato y casi sin límite. Fotos, respaldos, datos para IA.<br><b>Bloques</b>: un disco para una máquina. Bases de datos.<br><b>Archivos</b>: carpeta compartida por red entre varias máquinas.</p>"),
 D("Un pedido sin cola y con cola","La cola guarda mensajes hasta que alguien los procese.",[["c","Cliente",50,8],["p","Pedidos",50,32],["q","Cola",50,56],["k","Cocina",18,84],["n","Avisos",50,90],["f","Factura",82,84]],[["c","p"],["p","q"],["q","k"],["q","n"],["q","f"]],
  [[["c","p"],["c-p"],"Sin cola, Pedidos tendría que llamar a Cocina, Avisos y Factura y esperar a los tres. Si uno falla, falla la compra."],[["p","q"],["p-q"],"Con cola, Pedidos publica «pedido creado» y responde al cliente de inmediato."],[["q","k","n","f"],["q-k","q-n","q-f"],"Cada servicio toma el mensaje a su ritmo."],[["q","k","n"],["q-k","q-n"],"¿Factura está caída? El mensaje espera en la cola. Nada se pierde y el cliente no se entera."]]),
 T("El detalle que rompe sistemas","<p>La mayoría de las colas entrega <b>al menos una vez</b>: un mensaje puede llegar repetido. Tu proceso debe ser <b>idempotente</b>: ejecutarlo dos veces deja el mismo resultado que una.</p><p>La técnica usual: guardar el identificador del mensaje y saltarlo si ya se procesó.</p>",'procesados = set()\ncobros = 0\nfor pedido in ["p1", "p2", "p1"]:\n    if pedido in procesados:\n        continue\n    procesados.add(pedido)\n    cobros += 1\nprint("Cobros:", cobros)'),
 M("Diseña el envío de un millón de correos de una campaña. ¿Qué incluyes?",[["Una cola con los envíos pendientes",True,"Permite avanzar a ritmo controlado y retomar."],["Un registro de quién ya lo recibió",True,"Evita duplicados si un mensaje se repite."],["Enviar todo dentro de la petición web",False,"La petición expiraría y no sabrías dónde se quedó."],["Una cola aparte para los que fallan",True,"Se le llama dead letter queue: los aísla para revisarlos."]]),
 Q("¿Dónde guardas las fotos que suben los usuarios?",["En almacenamiento de objetos","En una columna de la base de datos","En el disco del servidor web"],"Barato, durable y accesible desde cualquier servidor. En la base guardas solo la ruta."),
 Q("Un cobro se ejecutó dos veces por un reintento. ¿Qué faltaba?",["Idempotencia","Más memoria","Una CDN"],"Con una clave única por operación, el segundo intento no cobra de nuevo."),
 Q("¿Cuándo NO usarías una cola?",["Cuando el usuario necesita la respuesta ya","Cuando el trabajo tarda varios minutos","Cuando el otro servicio falla seguido"],"Consultar un saldo, por ejemplo, debe contestarse en el momento."),
],real="Casi todas las plataformas de pago aceptan una clave de idempotencia en sus API, precisamente porque las redes fallan y los reintentos son inevitables."))
M6.append(dict(id="m6-5",t="Identidad y seguridad",ind="Gobierno y fintech",icon="chip",min=12,meta="IAM, mínimo privilegio, secretos y cifrado.",pasos=[
 T("Quién puede hacer qué","<p><b>IAM</b> administra identidades y permisos. Toda acción se evalúa: ¿quién?, ¿qué acción?, ¿sobre qué recurso?, ¿con qué condiciones?</p><p><b>Mínimo privilegio</b>: dar solo lo necesario, y nada más. Por defecto, todo está negado.</p>"),
 B("Esta política debe permitir a un reporte <b>leer</b> una carpeta. ¿Qué línea da permisos de más?",'{\n  "Effect": "Allow",\n  "Action": "s3:*",\n  "Resource": "arn:aws:s3:::empresa-reportes/ventas/*"\n}',3,"s3:* permite también borrar y sobrescribir. Para leer basta s3:GetObject."),
 T("Secretos y roles","<p>Nunca escribas contraseñas o claves en el código: el historial de Git no olvida. Usa un <b>gestor de secretos</b>.</p><p>Mejor aún, evita las claves permanentes: los <b>roles</b> entregan credenciales temporales a tus servidores y procesos.</p><p>Cifra <b>en tránsito</b> (TLS) y <b>en reposo</b> (disco), y activa la verificación en dos pasos.</p>"),
 M("Publicaste por accidente una clave de nube en un repositorio público. ¿Qué haces? Elige todas.",[["Revocar la clave de inmediato",True,"Es lo primero. Hay bots que rastrean claves todo el tiempo."],["Borrar el archivo y dar el tema por cerrado",False,"Sigue en el historial y pudo copiarse."],["Revisar los registros de uso de esa clave",True,"Necesitas saber si alguien la usó y para qué."],["Cambiar a roles con credenciales temporales",True,"Corrige la causa: ya no hay una clave permanente que filtrar."]]),
 Q("Un asistente de IA tendrá acceso a tu nube por medio de herramientas. ¿Qué permisos le das?",["Solo lectura y lo mínimo; escribir requiere aprobación","Administrador, para que no se detenga a medias","Los mismos que tiene la persona que lo usa"],"Un modelo puede equivocarse o ser manipulado por un texto malicioso. Limita el daño posible."),
 Q("¿Qué es una credencial temporal?",["Una que caduca sola en minutos u horas","Una contraseña que cambias cada año","Una clave guardada en un archivo oculto"],"Si se filtra, deja de servir pronto."),
 Q("¿Qué registro responde «quién borró esta base»?",["El de auditoría de la cuenta","El de errores de la aplicación","El de visitas del sitio web"],"En AWS se llama CloudTrail; Azure y Google Cloud tienen equivalentes."),
],real="La mayoría de los incidentes en la nube no viene de ataques sofisticados, sino de permisos excesivos, claves filtradas y configuraciones públicas por descuido."))
M6.append(dict(id="m6-6",t="Confiabilidad y costos",ind="Telecomunicaciones",icon="prog",min=14,meta="Disponibilidad, SLO, recuperación y FinOps.",pasos=[
 T("Los nueves","<p><b>99%</b> permite unas 7.2 horas caído al mes<br><b>99.9%</b>, unos 43 minutos<br><b>99.99%</b>, unos 4 minutos</p><p>Un <b>SLO</b> es la meta interna; un <b>SLA</b>, la promesa con consecuencias en un contrato. Lo que resta hasta 100% es tu <b>presupuesto de error</b>: si queda, publica novedades; si se acabó, estabiliza.</p>"),
 X("Arma tu disponibilidad","Los componentes en cadena se multiplican. Las copias se cubren entre sí, suponiendo que fallan de forma independiente.","dispo"),
 T("Cuando todo falla","<p><b>RPO</b>: cuántos datos aceptas perder (define cada cuánto respaldas)<br><b>RTO</b>: en cuánto tiempo debes volver (define qué tan lista está la copia)</p><p>Un respaldo que nunca has restaurado es una suposición. Ensáyalo.</p>"),
 T("Costos: también es ingeniería","<p>Etiqueta todo por equipo y proyecto. Pon alertas de presupuesto <b>desde el primer día</b>. Apaga lo que no se usa. Ajusta tamaños según medición y compromete solo tu consumo base.</p><p>Vigila la <b>salida de datos</b> hacia internet: suele ser el cargo sorpresa.</p>"),
 M("La factura de nube se duplicó este mes. ¿Qué revisas? Elige todas.",[["El desglose por servicio y etiqueta",True,"Te dice dónde está el aumento."],["Entornos de prueba encendidos de noche",True,"Suelen ser dinero tirado."],["Eliminar los respaldos para ahorrar",False,"Ahorro pequeño, riesgo enorme."],["El tráfico de salida de datos",True,"Un cambio de arquitectura puede dispararlo."]]),
 Q("Tu servicio depende de otros dos, cada uno con 99.9%. ¿Cuál es tu techo aproximado?",["99.8%","99.9%","99.95%"],"0.999 por 0.999 es 0.998. Cada dependencia obligatoria resta."),
 Q("Respaldas cada 24 horas. ¿Cuánto puedes perder en el peor caso?",["Casi un día de datos","Una hora de datos","Nada, porque hay respaldo"],"Ese es tu RPO real, aunque nadie lo haya escrito."),
 Q("¿Por qué no pedir siempre 99.999%?",["Cada nueve cuesta mucho más y quizá nadie lo nota","Porque los proveedores no lo permiten nunca","Porque hace más lenta la aplicación"],"La meta debe venir de lo que el usuario necesita."),
],real="Después de una caída seria, los buenos equipos escriben un análisis sin culpables: qué pasó, por qué el sistema lo permitió y qué cambia. Aprender a escribirlo te distingue."))
M6.append(dict(id="m6-7",t="Proyecto: diseña la arquitectura",ind="Internet de las cosas",icon="flag",min=20,meta="Tomar decisiones de arquitecto con requisitos reales.",pasos=[
 T("El caso","<p>Una empresa monitorea <b>5000 sensores</b> en minas, granjas y fábricas. Cada uno envía una lectura por minuto. Piden:</p><p>1. No perder lecturas aunque la base esté en mantenimiento<br>2. Avisar en menos de un minuto si hay riesgo<br>3. Consultar 5 años de historia<br>4. Un equipo de 4 personas y presupuesto limitado</p><p>Primero, la cuenta: 5000 por minuto son unas <b>83 por segundo</b> y <b>7.2 millones al día</b>.</p>","por_minuto = 5000\nprint(round(por_minuto / 60, 1), 'por segundo')\nprint(por_minuto * 60 * 24, 'por día')"),
 M("<b>Recepción.</b> ¿Qué garantiza no perder lecturas?",[["Una cola o flujo entre sensores y procesamiento",True,"Retiene lecturas mientras algo aguas abajo no está disponible."],["Que el sensor escriba directo en la base",False,"Si la base está en mantenimiento, se pierde la lectura."],["Que cada lectura lleve un identificador único",True,"Permite descartar repetidas: idempotencia."],["Que el sensor guarde y reintente si no hay red",True,"En una mina la conexión se corta. La primera pérdida ocurre en el origen."]]),
 M("<b>Almacenamiento.</b> Son miles de millones de filas en 5 años. ¿Qué eliges?",[["Datos recientes en una base rápida, particionada por fecha",True,"Las consultas diarias tocan pocas particiones."],["Histórico en almacenamiento de objetos",True,"Mucho más barato, y se puede consultar para análisis."],["Todo en memoria para que sea rápido",False,"El costo sería absurdo para datos que casi nadie consulta."],["Borrar todo lo que tenga más de un mes",False,"Incumple el requisito de 5 años."]]),
 M("<b>Alertas y operación.</b> Son 4 personas. ¿Qué decides?",[["Servicios administrados en lugar de un Kubernetes propio",True,"Con 83 lecturas por segundo no se justifica operar un clúster."],["Reglas simples de umbral para empezar",True,"Se entienden y se auditan. Un modelo de IA puede venir después, con datos."],["Alerta también cuando un sensor deja de enviar",True,"El silencio es una falla. Es la alerta que más se olvida."],["Tres proveedores de nube desde el inicio",False,"Triplica lo que hay que aprender y mantener."]]),
 D("La arquitectura completa","Así quedaría. Recórrela.",[["s","Sensores",50,7],["q","Flujo de datos",50,28],["p","Proceso",50,50],["a","Alertas",14,62],["b","Base reciente",50,76],["o","Histórico",86,62],["t","Tablero",50,95]],[["s","q"],["q","p"],["p","a"],["p","b"],["q","o"],["b","t"]],
  [[["s","q"],["s-q"],"Los sensores envían al flujo, que retiene los datos."],[["q","o"],["q-o"],"Una copia cruda va directo al histórico: si hay un error de proceso, puedes recalcular."],[["q","p"],["q-p"],"Una función valida, elimina repetidas y calcula."],[["p","a"],["p-a"],"Si hay riesgo, avisa en segundos."],[["p","b"],["p-b"],"Lo reciente va a una base particionada por fecha."],[["b","t"],["b-t"],"El tablero consulta la base, no a los sensores."]]),
 Q("El cliente pide pasar a una lectura por segundo. ¿Qué cambia?",["60 veces más carga: hay que recalcular todo","Nada, porque la nube escala sola","Solo el tamaño del tablero"],"Unas 5000 por segundo. El diseño puede sobrevivir, pero costos, particiones y límites se revisan."),
 Q("¿Qué hace buena una decisión de arquitectura?",["Cumple requisitos y explica qué se sacrificó","Usa la tecnología más reciente disponible","Copia lo que hace la empresa más grande"],"Todo es un intercambio: costo, velocidad, simplicidad, riesgo. Escribe por qué elegiste."),
],real="En una entrevista de diseño de sistemas se evalúa esto: aclarar requisitos, hacer la cuenta, proponer algo simple y explicar los sacrificios. Construye este caso de verdad en la capa gratuita de un proveedor y tendrás un proyecto para tu portafolio."))

EXTRA=dict(
m2=[Q("¿Qué muestra este programa?",["{'a': 3}","{'a': 1}","Da error"],"get devuelve 1 y se le suma 2.",'d = {"a": 1}\nd["a"] = d.get("a", 0) + 2\nprint(d)'),
 Q("¿Qué muestra este programa?",["B","A y B","A"],"int falla antes de imprimir A.",'try:\n    n = int("dos")\n    print("A")\nexcept ValueError:\n    print("B")'),
 Q("¿Qué muestra este programa?",["[1, 9]","[1, 4, 9]","[4]"],"Solo eleva los impares.",'print([n * n for n in [1, 2, 3] if n % 2 == 1])'),
 Q("Buscar en un set de un millón de elementos es, en promedio,",["O(1)","O(n)","O(n²)"],"Va directo al lugar, sin recorrer."),
 Q("¿Qué muestra este programa?",["1","2","0"],"Cada objeto tiene su propio n; b solo sumó una vez.",'class C:\n    def __init__(self):\n        self.n = 0\n    def mas(self):\n        self.n += 1\na = C()\nb = C()\na.mas()\na.mas()\nb.mas()\nprint(b.n)'),
 Q("¿Cuál es la mejor prueba para «envío gratis desde 500»?",["499, 500 y 501","100, 200 y 300","500 tres veces"],"Los bordes son donde se equivoca el código.")],
m3=[Q("¿Qué devuelve?",["Categorías con al menos 3 productos","Los 3 productos más caros","Productos con precio mayor a 3"],"HAVING filtra grupos por su conteo.","SELECT categoria FROM productos\nGROUP BY categoria HAVING COUNT(*) >= 3;"),
 Q("Un INNER JOIN de 5 clientes, uno sin pedidos, ¿lo incluye?",["No, porque no tiene pareja","Sí, con valores NULL","Sí, con un pedido vacío"],"Para conservarlo necesitas LEFT JOIN."),
 Q("¿Qué evita la inyección SQL?",["Consultas parametrizadas","Usar comillas dobles","Un servidor más grande"],"Los datos viajan separados del código SQL."),
 Q("Un correo no debe repetirse en usuarios. ¿Dónde lo garantizas?",["Con UNIQUE en la base de datos","Con un aviso en la pantalla","Con un índice de texto"],"Dos registros simultáneos pueden burlar la revisión de la aplicación; no la de la base."),
 Q("¿Qué indica SCAN en el plan sobre una tabla enorme?",["Que recorre la tabla completa","Que usa el mejor índice","Que la tabla está dañada"],"Es la pista para considerar un índice."),
 Q("¿Qué calcula SUM(x) OVER (ORDER BY fecha)?",["Un acumulado fila por fila","Un total único por tabla","La diferencia entre fechas"],"La ventana crece con cada fila.")],
m6=[Q("¿Qué sirve contenido estático cerca del usuario?",["La CDN","La cola","La VPC"],"Guarda copias en ubicaciones repartidas."),
 Q("99.9% de disponibilidad equivale a estar caído al mes, como máximo, unos",["43 minutos","4 minutos","7 horas"],"0.1% de 30 días."),
 Q("Un servicio recibe picos impredecibles y puede tardar en procesar. ¿Qué pones enfrente?",["Una cola","Un disco más rápido","Otra región"],"Absorbe el pico y se procesa a ritmo constante."),
 Q("¿Qué permiso es más seguro para una función que solo lee?",["Lectura sobre ese recurso","Administrador con dos pasos","Todas las acciones de ese servicio"],"Mínimo privilegio."),
 Q("¿Qué debe cumplir una app para escalar horizontalmente?",["No guardar estado en el servidor","Estar escrita en Go o Rust","Usar una sola base por servidor"],"Cualquier copia debe poder atender a cualquiera."),
 Q("¿Qué mide el RTO?",["El tiempo máximo para recuperarte","Los datos máximos que puedes perder","El costo máximo del respaldo"],"Los datos que puedes perder son el RPO.")])

# ---------------- Dojo ----------------
def K(id,kyu,t,cat,d,args,py,js,tests,sig=None): return dict(id=id,kyu=kyu,t=t,cat=cat,d=d,args=args,py=py.strip('\n'),js=js.strip('\n'),tests=tests)
R_=lambda n,a,m:{"$r":[n,a,m]}
KATAS=[
K("tarifa",8,"Tarifa de taxi","Fundamentos","Una app cobra <b>35</b> de banderazo más <b>8</b> por kilómetro. Devuelve el total.",["km"],
"""def tarifa(km):
    return 35 + 8 * km""","""function tarifa(km) {
  return 35 + 8 * km;
}""",[[5],[0],[12],[2.5],[100]]),
K("es_bisiesto",8,"Año bisiesto","Fundamentos","Devuelve verdadero si el año es bisiesto: divisible entre 4, salvo los divisibles entre 100, a menos que también lo sean entre 400.",["anio"],
"""def es_bisiesto(anio):
    return anio % 400 == 0 or (anio % 4 == 0 and anio % 100 != 0)""","""function es_bisiesto(anio) {
  return anio % 400 === 0 || (anio % 4 === 0 && anio % 100 !== 0);
}""",[[2024],[1900],[2000],[2026],[2100],[2400]]),
K("iniciales",8,"Iniciales","Textos","Convierte un nombre en iniciales mayúsculas con punto después de cada una: \"ana ruiz\" da \"A.R.\"",["nombre"],
"""def iniciales(nombre):
    return "".join(p[0].upper() + "." for p in nombre.split())""","""function iniciales(nombre) {
  return nombre.split(/\\s+/).filter(Boolean)
    .map(p => p[0].toUpperCase() + ".").join("");
}""",[["ana ruiz"],["Leo"],["maría de la luz"],["a b c d"]]),
K("aprobados",8,"Cuántos aprueban","Listas","Cuenta cuántas calificaciones son de 70 o más.",["notas"],
"""def aprobados(notas):
    return sum(1 for n in notas if n >= 70)""","""function aprobados(notas) {
  return notas.filter(n => n >= 70).length;
}""",[[[90,70,50]],[[]],[[69.9,70,100]],[[10,20]]]),
K("limpiar_sku",7,"Limpiar códigos","Textos","Los códigos llegan sucios. Deja solo letras y números, en mayúsculas: \" ab-12_x \" da \"AB12X\".",["s"],
"""def limpiar_sku(s):
    return "".join(c for c in s if c.isalnum()).upper()""","""function limpiar_sku(s) {
  return s.replace(/[^a-z0-9]/gi, "").toUpperCase();
}""",[[" ab-12_x "],["###"],["Q7"],["a.b.c 9"],[""]]),
K("segundo_mayor",7,"El segundo mayor","Listas","Devuelve el segundo valor <b>distinto</b> más grande. Si no existe, devuelve None (null en JavaScript).",["v"],
"""def segundo_mayor(v):
    u = sorted(set(v))
    return u[-2] if len(u) > 1 else None""","""function segundo_mayor(v) {
  const u = [...new Set(v)].sort((a, b) => b - a);
  return u.length > 1 ? u[1] : null;
}""",[[[4,9,7]],[[9,9,3]],[[5,5]],[[]],[[-1,-8,-3]],[[10,2,33,4]]]),
K("racha",7,"La mejor racha","Listas","Cada día vale 1 si entrenaste o 0 si no. Devuelve la racha más larga de días seguidos.",["dias"],
"""def racha(dias):
    mejor = actual = 0
    for d in dias:
        actual = actual + 1 if d else 0
        mejor = max(mejor, actual)
    return mejor""","""function racha(dias) {
  let mejor = 0, actual = 0;
  for (const d of dias) {
    actual = d ? actual + 1 : 0;
    mejor = Math.max(mejor, actual);
  }
  return mejor;
}""",[[[1,1,0,1]],[[0,0]],[[]],[[1,0,1,1,1]],[[1,1,1,1]]]),
K("es_palindromo",7,"Palíndromo","Textos","Devuelve verdadero si el texto se lee igual al revés, sin contar espacios ni mayúsculas.",["texto"],
"""def es_palindromo(texto):
    t = texto.replace(" ", "").lower()
    return t == t[::-1]""","""function es_palindromo(texto) {
  const t = texto.replaceAll(" ", "").toLowerCase();
  return t === [...t].reverse().join("");
}""",[["Anita lava la tina"],["Python"],[""],["A man a plan a canal Panama"],["ab"]]),
K("duracion",6,"Duración legible","Formato","Convierte segundos en \"1h 02m 05s\". Minutos y segundos siempre con dos dígitos.",["seg"],
"""def duracion(seg):
    h = seg // 3600
    m = seg % 3600 // 60
    return f"{h}h {m:02d}m {seg % 60:02d}s\"""","""function duracion(seg) {
  const dd = n => String(n).padStart(2, "0");
  const h = Math.floor(seg / 3600), m = Math.floor(seg % 3600 / 60);
  return `${h}h ${dd(m)}m ${dd(seg % 60)}s`;
}""",[[3725],[0],[59],[3600],[86399]]),
K("balanceado",6,"Paréntesis en orden","Pilas","Un editor de código revisa que <code>()</code>, <code>[]</code> y <code>{}</code> abran y cierren en el orden correcto. Ignora los demás caracteres.",["s"],
"""def balanceado(s):
    pares = {")": "(", "]": "[", "}": "{"}
    pila = []
    for c in s:
        if c in "([{":
            pila.append(c)
        elif c in pares:
            if not pila or pila.pop() != pares[c]:
                return False
    return not pila""","""function balanceado(s) {
  const pares = {")": "(", "]": "[", "}": "{"}, pila = [];
  for (const c of s) {
    if ("([{".includes(c)) pila.push(c);
    else if (pares[c] && pila.pop() !== pares[c]) return false;
  }
  return pila.length === 0;
}""",[["f(a[0])"],["(]"],["(("],[""],["{[()]}"],["([)]"],[")("]]),
K("comprimir",6,"Compresión simple","Textos","Reemplaza cada grupo de letras iguales seguidas por la letra y su cantidad: \"aaabcc\" da \"a3b1c2\".",["s"],
"""def comprimir(s):
    out = ""
    i = 0
    while i < len(s):
        j = i
        while j < len(s) and s[j] == s[i]:
            j += 1
        out += s[i] + str(j - i)
        i = j
    return out""","""function comprimir(s) {
  return s.replace(/(.)\\1*/g, (g, c) => c + g.length);
}""",[["aaabcc"],[""],["abc"],["zzzzzzzzzzzz"],["aabbaa"]]),
K("ley_media",6,"Ley media ponderada","Geología","Cada tramo de sondeo es <code>[desde, hasta, ley]</code>. Devuelve la ley promedio ponderada por longitud. Si no hay longitud, devuelve 0.",["tramos"],
"""def ley_media(tramos):
    largo = sum(b - a for a, b, _ in tramos)
    if largo == 0:
        return 0
    return sum((b - a) * ley for a, b, ley in tramos) / largo""","""function ley_media(tramos) {
  let largo = 0, metal = 0;
  for (const [a, b, ley] of tramos) {
    largo += b - a;
    metal += (b - a) * ley;
  }
  return largo ? metal / largo : 0;
}""",[[[[0,2,1.0],[2,8,3.0]]],[[]],[[[10,15,0.4]]],[[[0,1,9.5],[1,10,0.5],[10,12.5,2.0]]]]),
K("mas_frecuente",6,"El error más común","Registros","Recibes códigos de respuesta de un servidor. Devuelve el que más se repite; si hay empate, el menor. La lista nunca está vacía.",["codigos"],
"""def mas_frecuente(codigos):
    n = {}
    for c in codigos:
        n[c] = n.get(c, 0) + 1
    return min(n, key=lambda c: (-n[c], c))""","""function mas_frecuente(codigos) {
  const n = new Map();
  for (const c of codigos) n.set(c, (n.get(c) || 0) + 1);
  return [...n].sort((a, b) => b[1] - a[1] || a[0] - b[0])[0][0];
}""",[[[500,404,500]],[[404,200]],[[503]],[[200,200,500,500,404]]]),
K("fusionar",5,"Ventanas de mantenimiento","Intervalos","Une los rangos <code>[inicio, fin]</code> que se traslapan o se tocan, y devuélvelos ordenados.",["rangos"],
"""def fusionar(rangos):
    out = []
    for a, b in sorted(rangos):
        if out and a <= out[-1][1]:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return out""","""function fusionar(rangos) {
  const out = [];
  for (const [a, b] of [...rangos].sort((x, y) => x[0] - y[0])) {
    const u = out.at(-1);
    if (u && a <= u[1]) u[1] = Math.max(u[1], b);
    else out.push([a, b]);
  }
  return out;
}""",[[[[1,3],[2,6],[8,10]]],[[[1,4],[4,5]]],[[]],[[[9,10],[1,20],[3,4]]],[[[5,6],[1,2]]]]),
K("dos_suman",5,"Dos que suman","Eficiencia","Devuelve verdadero si dos elementos en posiciones distintas suman <code>meta</code>. Una prueba tiene miles de datos: comparar todos contra todos no alcanza.",["v","meta"],
"""def dos_suman(v, meta):
    vistos = set()
    for x in v:
        if meta - x in vistos:
            return True
        vistos.add(x)
    return False""","""function dos_suman(v, meta) {
  const vistos = new Set();
  for (const x of v) {
    if (vistos.has(meta - x)) return true;
    vistos.add(x);
  }
  return false;
}""",[[[2,7,11],9],[[5],10],[[5,5],10],[[1,2,3],100],[R_(9000,2,1000003),18001]]),
K("romano",5,"Números romanos","Conversión","Convierte un entero de 1 a 3999 en número romano.",["n"],
"""def romano(n):
    tabla = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"),
             (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]
    out = ""
    for valor, letra in tabla:
        out += letra * (n // valor)
        n %= valor
    return out""","""function romano(n) {
  const tabla = [[1000,"M"],[900,"CM"],[500,"D"],[400,"CD"],[100,"C"],[90,"XC"],
    [50,"L"],[40,"XL"],[10,"X"],[9,"IX"],[5,"V"],[4,"IV"],[1,"I"]];
  let out = "";
  for (const [v, l] of tabla) {
    out += l.repeat(Math.floor(n / v));
    n %= v;
  }
  return out;
}""",[[9],[2026],[1],[3999],[444],[1987]]),
K("comparar_version",5,"Comparar versiones","DevOps","Compara versiones como \"2.10.1\" y \"2.9\". Devuelve 1 si la primera es mayor, -1 si es menor y 0 si son iguales. Las partes que faltan valen 0.",["a","b"],
"""def comparar_version(a, b):
    x = [int(p) for p in a.split(".")]
    y = [int(p) for p in b.split(".")]
    while len(x) < len(y):
        x.append(0)
    while len(y) < len(x):
        y.append(0)
    return (x > y) - (x < y)""","""function comparar_version(a, b) {
  const x = a.split(".").map(Number), y = b.split(".").map(Number);
  for (let i = 0; i < Math.max(x.length, y.length); i++) {
    const d = (x[i] || 0) - (y[i] || 0);
    if (d) return d > 0 ? 1 : -1;
  }
  return 0;
}""",[["2.10.1","2.9"],["1.0","1"],["1.2.3","1.2.4"],["3","2.99.99"],["0.1","0.1.0.1"]]),
K("limitar",5,"Límite de peticiones","Nube","Una API acepta como máximo <code>maximo</code> peticiones en los últimos <code>ventana</code> segundos. Recibes los tiempos en orden. Devuelve una lista con verdadero si se acepta y falso si se rechaza. Las rechazadas no cuentan, y una aceptada deja de contar cuando han pasado <code>ventana</code> segundos o más.",["tiempos","maximo","ventana"],
"""def limitar(tiempos, maximo, ventana):
    activas = []
    out = []
    for t in tiempos:
        activas = [x for x in activas if t - x < ventana]
        ok = len(activas) < maximo
        if ok:
            activas.append(t)
        out.append(ok)
    return out""","""function limitar(tiempos, maximo, ventana) {
  let activas = [];
  return tiempos.map(t => {
    activas = activas.filter(x => t - x < ventana);
    const ok = activas.length < maximo;
    if (ok) activas.push(t);
    return ok;
  });
}""",[[[1,2,3,11],2,10],[[],3,5],[[0,0,0],1,1],[[0,5,10,15],1,10],[[1,2,3,4,5,6],3,3]]),
K("ventana_max",4,"Hora pico","Eficiencia","Devuelve la mayor suma de <code>k</code> valores consecutivos. Hay una prueba grande: recalcular cada suma desde cero no alcanza. Siempre 1 ≤ k ≤ cantidad de datos.",["v","k"],
"""def ventana_max(v, k):
    s = sum(v[:k])
    mejor = s
    for i in range(k, len(v)):
        s += v[i] - v[i - k]
        if s > mejor:
            mejor = s
    return mejor""","""function ventana_max(v, k) {
  let s = 0;
  for (let i = 0; i < k; i++) s += v[i];
  let mejor = s;
  for (let i = k; i < v.length; i++) {
    s += v[i] - v[i - k];
    mejor = Math.max(mejor, s);
  }
  return mejor;
}""",[[[1,5,2,8,1],2],[[4],1],[[-5,-2,-9],2],[[3,3,3],3],[R_(20000,7919,1009),9000]]),
K("aciertos_cache",4,"Caché LRU","Nube","Una caché guarda <code>cap</code> claves. Al llenarse, expulsa la usada hace más tiempo. Recibes las claves pedidas en orden: devuelve cuántas veces ya estaba en la caché. Un acierto cuenta como uso reciente.",["cap","claves"],
"""def aciertos_cache(cap, claves):
    cache = {}
    aciertos = 0
    for c in claves:
        if c in cache:
            aciertos += 1
            del cache[c]
        elif len(cache) >= cap:
            del cache[list(cache)[0]]
        cache[c] = True
    return aciertos""","""function aciertos_cache(cap, claves) {
  const cache = new Map();
  let aciertos = 0;
  for (const c of claves) {
    if (cache.delete(c)) aciertos++;
    else if (cache.size >= cap) cache.delete(cache.keys().next().value);
    cache.set(c, true);
  }
  return aciertos;
}""",[[2,["a","b","a","c","b"]],[1,["x","x","x"]],[3,[]],[2,["a","b","a","c","a","b"]],[3,["a","b","c","d","a","b","c","d"]]]),
K("orden_despliegue",4,"Orden de despliegue","Grafos","Recibes los servicios y parejas <code>[servicio, depende_de]</code>. Devuelve un orden donde cada dependencia va antes. Si hay varias opciones, elige siempre la primera en orden alfabético. Si hay un ciclo, devuelve una lista vacía.",["servicios","deps"],
"""def orden_despliegue(servicios, deps):
    faltan = {s: set() for s in servicios}
    for s, d in deps:
        faltan[s].add(d)
    out = []
    while faltan:
        listos = sorted(s for s in faltan if not faltan[s])
        if not listos:
            return []
        s = listos[0]
        out.append(s)
        del faltan[s]
        for x in faltan:
            faltan[x].discard(s)
    return out""","""function orden_despliegue(servicios, deps) {
  const faltan = new Map(servicios.map(s => [s, new Set()]));
  for (const [s, d] of deps) faltan.get(s).add(d);
  const out = [];
  while (faltan.size) {
    const s = [...faltan.keys()].filter(k => !faltan.get(k).size).sort()[0];
    if (s === undefined) return [];
    out.push(s);
    faltan.delete(s);
    for (const f of faltan.values()) f.delete(s);
  }
  return out;
}""",[[["web","api","db"],[["web","api"],["api","db"]]],[["a","b"],[["a","b"],["b","a"]]],[["c","a","b"],[]],[["d","c","b","a"],[["a","d"],["b","d"]]],[["x"],[]]]),
K("vetas",4,"Contar vetas","Grafos","En un mapa de unos y ceros, una veta es un grupo de unos conectados arriba, abajo, izquierda o derecha. Devuelve cuántas hay.",["mapa"],
"""def vetas(mapa):
    vistos = set()
    total = 0
    for i in range(len(mapa)):
        for j in range(len(mapa[0])):
            if mapa[i][j] and (i, j) not in vistos:
                total += 1
                pila = [(i, j)]
                vistos.add((i, j))
                while pila:
                    a, b = pila.pop()
                    for x, y in [(a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)]:
                        if 0 <= x < len(mapa) and 0 <= y < len(mapa[0]) and mapa[x][y] and (x, y) not in vistos:
                            vistos.add((x, y))
                            pila.append((x, y))
    return total""","""function vetas(mapa) {
  const m = mapa.map(f => [...f]);
  const borrar = (i, j) => {
    if (!m[i] || !m[i][j]) return;
    m[i][j] = 0;
    borrar(i + 1, j); borrar(i - 1, j); borrar(i, j + 1); borrar(i, j - 1);
  };
  let total = 0;
  m.forEach((f, i) => f.forEach((v, j) => {
    if (m[i][j]) { total++; borrar(i, j); }
  }));
  return total;
}""",[[[[1,1,0],[0,0,1],[1,0,1]]],[[[0,0]]],[[[1]]],[[[1,0,1],[1,1,1],[0,0,0],[1,0,1]]],[[]]]),
K("menor_latencia",3,"La ruta más rápida","Grafos","Una red tiene enlaces <code>[a, b, ms]</code> que funcionan en ambos sentidos. Devuelve la menor latencia total entre <code>origen</code> y <code>destino</code>, o -1 si no hay camino.",["enlaces","origen","destino"],
"""def menor_latencia(enlaces, origen, destino):
    red = {origen: [], destino: []}
    for a, b, ms in enlaces:
        red.setdefault(a, []).append((b, ms))
        red.setdefault(b, []).append((a, ms))
    dist = {origen: 0}
    listos = set()
    while True:
        libres = [n for n in dist if n not in listos]
        if not libres:
            return -1
        n = min(libres, key=lambda k: dist[k])
        if n == destino:
            return dist[n]
        listos.add(n)
        for v, ms in red[n]:
            if v not in dist or dist[n] + ms < dist[v]:
                dist[v] = dist[n] + ms""","""function menor_latencia(enlaces, origen, destino) {
  const dist = new Map([[origen, 0]]), listos = new Set();
  while (true) {
    let n = null;
    for (const [k, d] of dist)
      if (!listos.has(k) && (n === null || d < dist.get(n))) n = k;
    if (n === null) return -1;
    if (n === destino) return dist.get(n);
    listos.add(n);
    for (const [a, b, ms] of enlaces) {
      const v = a === n ? b : b === n ? a : null;
      if (v !== null && dist.get(n) + ms < (dist.get(v) ?? Infinity))
        dist.set(v, dist.get(n) + ms);
    }
  }
}""",[[[["mx","us",40],["us","eu",90],["mx","eu",150]],"mx","eu"],[[["a","b",5]],"a","c"],[[],"a","a"],[[["a","b",1],["b","c",1],["c","d",1],["a","d",10],["b","d",5]],"d","a"]]),
K("mochila",3,"Carga del dron","Programación dinámica","Un dron carga hasta <code>cap</code> kilos. Cada paquete es <code>[peso, valor]</code> y se lleva entero o no se lleva. Devuelve el mayor valor posible.",["cap","paquetes"],
"""def mochila(cap, paquetes):
    mejor = [0] * (cap + 1)
    for peso, valor in paquetes:
        for c in range(cap, peso - 1, -1):
            mejor[c] = max(mejor[c], mejor[c - peso] + valor)
    return mejor[cap]""","""function mochila(cap, paquetes) {
  const mejor = Array(cap + 1).fill(0);
  for (const [peso, valor] of paquetes)
    for (let c = cap; c >= peso; c--)
      mejor[c] = Math.max(mejor[c], mejor[c - peso] + valor);
  return mejor[cap];
}""",[[10,[[6,60],[5,50],[5,50]]],[0,[[1,5]]],[4,[[5,100]]],[7,[[1,1],[3,4],[4,5],[5,7]]],[50,[[10,60],[20,100],[30,120]]],[60,[[7,11],[13,24],[5,8],[17,30],[11,19],[3,4],[19,35],[23,41],[9,15],[15,26],[6,9],[8,14],[21,39],[12,21],[10,17],[14,25],[16,29],[18,33],[4,6],[2,3],[22,40],[20,36],[24,43],[25,45]]]]),
K("calcular",3,"Calculadora","Análisis de texto","Evalúa una expresión con enteros, <code>+ - * /</code>, espacios y paréntesis, respetando la precedencia. No hay signos negativos sueltos. Escribe tu propio analizador, sin <code>eval</code>.",["expr"],
"""def calcular(expr):
    s = expr.replace(" ", "")

    def suma(i):
        v, i = producto(i)
        while i < len(s) and s[i] in "+-":
            w, j = producto(i + 1)
            v = v + w if s[i] == "+" else v - w
            i = j
        return v, i

    def producto(i):
        v, i = unidad(i)
        while i < len(s) and s[i] in "*/":
            w, j = unidad(i + 1)
            v = v * w if s[i] == "*" else v / w
            i = j
        return v, i

    def unidad(i):
        if s[i] == "(":
            v, i = suma(i + 1)
            return v, i + 1
        j = i
        while j < len(s) and s[j].isdigit():
            j += 1
        return int(s[i:j]), j

    return suma(0)[0]""","""function calcular(expr) {
  const s = expr.replaceAll(" ", "");
  let i = 0;
  const unidad = () => {
    if (s[i] === "(") { i++; const v = suma(); i++; return v; }
    let n = "";
    while (/\\d/.test(s[i] || "")) n += s[i++];
    return Number(n);
  };
  const producto = () => {
    let v = unidad();
    while (s[i] === "*" || s[i] === "/") v = s[i++] === "*" ? v * unidad() : v / unidad();
    return v;
  };
  const suma = () => {
    let v = producto();
    while (s[i] === "+" || s[i] === "-") v = s[i++] === "+" ? v + producto() : v - producto();
    return v;
  };
  return suma();
}""",[["2 + 3 * 4"],["(2 + 3) * 4"],["10 / 4 - 1"],["7"],["2 * (3 + (4 - 1)) / 3"],["100 - 10 - 5"]]),
K("reparto",2,"Reparto de cargas","Búsqueda binaria","Hay que repartir las tareas <b>en su orden</b> entre <code>n</code> servidores; cada servidor recibe un bloque seguido. Devuelve la menor carga máxima posible. Una prueba tiene miles de tareas.",["cargas","n"],
"""def reparto(cargas, n):
    izq, der = max(cargas), sum(cargas)
    while izq < der:
        limite = (izq + der) // 2
        grupos, actual = 1, 0
        for c in cargas:
            if actual + c > limite:
                grupos += 1
                actual = 0
            actual += c
        if grupos <= n:
            der = limite
        else:
            izq = limite + 1
    return izq""","""function reparto(cargas, n) {
  let izq = Math.max(...cargas), der = cargas.reduce((a, b) => a + b, 0);
  while (izq < der) {
    const limite = Math.floor((izq + der) / 2);
    let grupos = 1, actual = 0;
    for (const c of cargas) {
      if (actual + c > limite) { grupos++; actual = 0; }
      actual += c;
    }
    if (grupos <= n) der = limite; else izq = limite + 1;
  }
  return izq;
}""",[[[7,2,5,10,8],2],[[1,2,3,4,5],5],[[9],3],[[1,1,1,1],2],[R_(3000,37,101),12]]),
K("distancia",2,"Distancia de edición","Programación dinámica","Devuelve cuántos cambios mínimos convierten un texto en otro. Un cambio es insertar, borrar o reemplazar una letra. Es la base de los correctores ortográficos.",["a","b"],
"""def distancia(a, b):
    fila = list(range(len(b) + 1))
    for i in range(1, len(a) + 1):
        nueva = [i]
        for j in range(1, len(b) + 1):
            costo = 0 if a[i - 1] == b[j - 1] else 1
            nueva.append(min(fila[j] + 1, nueva[j - 1] + 1, fila[j - 1] + costo))
        fila = nueva
    return fila[-1]""","""function distancia(a, b) {
  let fila = Array.from({length: b.length + 1}, (_, i) => i);
  for (let i = 1; i <= a.length; i++) {
    const nueva = [i];
    for (let j = 1; j <= b.length; j++)
      nueva.push(Math.min(fila[j] + 1, nueva[j - 1] + 1,
        fila[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1)));
    fila = nueva;
  }
  return fila.at(-1);
}""",[["casa","cama"],["","abc"],["igual","igual"],["kubernetes","cubertes"],["programar","aprender a programar"],["abcdefghij","jihgfedcba"]]),
K("interprete",1,"Tu propio lenguaje","Compiladores","Ejecuta un programa y devuelve la lista de valores mostrados. Hay registros con nombre que empiezan en 0, y un valor puede ser entero o registro.<br><br><code>set x 5</code>: guarda<br><code>add x y</code>: suma a x<br><code>mul x 3</code>: multiplica x<br><code>out x</code>: muestra<br><code>jnz x -2</code>: si x no es 0, salta esa cantidad de instrucciones desde aquí<br><br>Termina al salirse del programa.",["programa"],
"""def interprete(programa):
    reg = {}
    out = []

    def valor(t):
        try:
            return int(t)
        except ValueError:
            return reg.get(t, 0)

    i = 0
    while 0 <= i < len(programa):
        p = programa[i].split()
        if p[0] == "set":
            reg[p[1]] = valor(p[2])
        elif p[0] == "add":
            reg[p[1]] = valor(p[1]) + valor(p[2])
        elif p[0] == "mul":
            reg[p[1]] = valor(p[1]) * valor(p[2])
        elif p[0] == "out":
            out.append(valor(p[1]))
        elif p[0] == "jnz" and valor(p[1]) != 0:
            i += valor(p[2])
            continue
        i += 1
    return out""","""function interprete(programa) {
  const reg = {}, out = [];
  const valor = t => /^-?\\d+$/.test(t) ? Number(t) : reg[t] ?? 0;
  let i = 0;
  while (i >= 0 && i < programa.length) {
    const [op, a, b] = programa[i].split(" ");
    if (op === "set") reg[a] = valor(b);
    else if (op === "add") reg[a] = valor(a) + valor(b);
    else if (op === "mul") reg[a] = valor(a) * valor(b);
    else if (op === "out") out.push(valor(a));
    else if (op === "jnz" && valor(a) !== 0) { i += valor(b); continue; }
    i++;
  }
  return out;
}""",[[["set n 3","out n","add n -1","jnz n -2"]],[["out z"]],[[]],[["set r 1","set n 5","mul r n","add n -1","jnz n -2","out r"]],[["set a 1","jnz a 2","out a","out 7"]],[["set a 0","set b 1","set n 6","out a","set t a","add t b","set a b","set b t","add n -1","jnz n -6"]]]),
]
SQLK=[
 dict(id="s_paises",kyu=8,t="Clientes por país",d="Muestra <code>pais</code> y cuántos clientes tiene, en la columna <code>clientes</code>. Ordena de más a menos clientes y, en empate, por país.",sol="SELECT pais, COUNT(*) AS clientes FROM clientes GROUP BY pais ORDER BY clientes DESC, pais;"),
 dict(id="s_caros",kyu=7,t="Más caros que el promedio",d="Muestra <code>nombre</code> y <code>precio</code> de los productos con precio mayor que el promedio general.",sol="SELECT nombre, precio FROM productos WHERE precio > (SELECT AVG(precio) FROM productos);"),
 dict(id="s_gasto",kyu=6,t="Gasto por cliente",d="Muestra <code>nombre</code> y <code>gasto</code> total de cada cliente, sin contar pedidos cancelados. Solo clientes con compras. Ordena por gasto, de mayor a menor.",sol="SELECT c.nombre, SUM(d.cantidad*p.precio) AS gasto FROM clientes c JOIN pedidos o ON o.cliente_id=c.id JOIN detalle d ON d.pedido_id=o.id JOIN productos p ON p.id=d.producto_id WHERE o.estado<>'cancelado' GROUP BY c.id, c.nombre ORDER BY gasto DESC;"),
 dict(id="s_top",kyu=5,t="El más caro de cada categoría",d="Por cada <code>categoria</code>, muestra el <code>nombre</code> y <code>precio</code> de su producto más caro. Ordena por categoría.",sol="WITH r AS (SELECT categoria,nombre,precio,RANK() OVER (PARTITION BY categoria ORDER BY precio DESC) n FROM productos) SELECT categoria,nombre,precio FROM r WHERE n=1 ORDER BY categoria;"),
 dict(id="s_acum",kyu=4,t="Venta acumulada",d="Por cada pedido no cancelado, muestra <code>id</code>, <code>importe</code> y <code>acumulado</code> (suma de importes hasta ese pedido, por fecha). Ordena por fecha.",sol="WITH i AS (SELECT o.id,o.fecha,SUM(d.cantidad*p.precio) AS importe FROM pedidos o JOIN detalle d ON d.pedido_id=o.id JOIN productos p ON p.id=d.producto_id WHERE o.estado<>'cancelado' GROUP BY o.id,o.fecha) SELECT id,importe,SUM(importe) OVER (ORDER BY fecha) AS acumulado FROM i ORDER BY fecha;"),
 dict(id="s_dias",kyu=3,t="Días entre compras",d="Por cada pedido, muestra <code>cliente_id</code>, <code>id</code> y <code>dias</code> desde el pedido anterior del mismo cliente (NULL en el primero), como entero. Ordena por cliente_id y fecha. En SQLite, <code>julianday(fecha)</code> convierte una fecha en número de días.",sol="SELECT cliente_id,id,CAST(julianday(fecha)-julianday(LAG(fecha) OVER (PARTITION BY cliente_id ORDER BY fecha)) AS INTEGER) AS dias FROM pedidos ORDER BY cliente_id, fecha;"),
]
LINES=[
 dict(id="m1",n=1,t="Fundamentos",c="#d1206a"),
 dict(id="m2",n=2,t="Python intermedio",c="#0067a8"),
 dict(id="m3",n=3,t="Bases de datos",c="#6d6a12"),
 dict(id="m4",n=4,t="Web, APIs y TypeScript",c="#00798a"),
 dict(id="m5",n=5,t="Git, pruebas y CI/CD",c="#8a5a00"),
 dict(id="m6",n=6,t="Nube",c="#c22222"),
 dict(id="m7",n=7,t="Contenedores e infraestructura",c="#b84a00"),
 dict(id="m10",n=10,t="IA, agentes y MCP",c="#3b4fc4"),
]
MODS=[
 dict(n=8,t="Diseño de sistemas",c="#1c7a3c",d="Microservicios, eventos, consistencia, particiones y casos de entrevista.",a="Producto: documentos de diseño defendibles."),
 dict(n=9,t="Observabilidad y seguridad",c="#7a3fa0",d="Métricas, trazas, respuesta a incidentes, DevSecOps y cadena de suministro.",a="Producto: detectar una falla antes que el usuario."),
]
PRO=[
 ["Automatiza algo tuyo","Un script de Python que te ahorre tiempo cada semana. En GitHub, con README y pruebas.","Después de la línea 2"],
 ["API con base de datos","PostgreSQL, autenticación, pruebas y publicada en internet.","Después de las líneas 3, 4 y 5"],
 ["Plataforma de sensores","El caso final de la línea de Nube, construido de verdad: cola, funciones, tablero y alertas, creado con Terraform.","Después de las líneas 6 y 7"],
 ["Asistente con RAG y MCP","Responde sobre tus documentos, cita la fuente y tiene una evaluación medible.","Después de la línea 10"],
 ["Contribuye a código abierto","Corrige documentación o un error pequeño. Aprenderás a leer código ajeno y a recibir revisión.","En cualquier momento desde la línea 5"],
]
