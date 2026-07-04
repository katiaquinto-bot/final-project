# Datos que Hablan: Bienestar Financiero de Jóvenes Profesionales en América Latina
## Informe Ejecutivo — Futuro Digital LatAm, 2025

### 1. Resumen Ejecutivo

Esta encuesta a 500 jóvenes profesionales de seis países latinoamericanos revela tres patrones centrales para el diseño de programas de educación financiera. Primero, existe una brecha de ingresos considerable: Brasil (mediana **$1,458 USD**) casi duplica a Argentina (mediana **$799 USD**), lo que exige contenidos ajustados al costo de vida local, no un programa único para toda la región. Segundo, el hábito de ahorro se construye con la edad: los jóvenes de 18-22 años ahorran en promedio solo **5.7%** de su ingreso, comparado con **15.5%** en el grupo de 29-32 años — la intervención temprana es crítica. Tercero, la vivienda consume **28.5%** del ingreso promedio (llegando a **34.1%** en Argentina), la carga más pesada de cualquier categoría de gasto. Un hallazgo adicional notable: el uso de herramientas de IA se correlaciona positivamente con la satisfacción financiera (r=0.57), sugiriendo una oportunidad de integrar estas herramientas en los programas. Se recomienda priorizar contenido de ahorro temprano para menores de 25 años y programas diferenciados por país según su carga de vivienda.

### 2. Metodología

- **Dataset:** Encuesta de Bienestar Financiero 2025
- **Muestra:** 500 respondentes de 6 países (México, Colombia, Argentina, Chile, Perú, Brasil), edades 18-32 años
- **Recolección y procesamiento:** Los datos se recolectaron en formato CSV con 21 variables por respondente, incluyendo ingresos, gastos por categoría, ahorro, tenencia de tarjeta de crédito/cuenta de ahorro/deuda, meta financiera principal, uso de herramientas de IA y satisfacción financiera autoreportada.

**Data Quality Log (problemas encontrados y resolución):**

| Problema | Filas afectadas | Decisión y justificación |
|---|---|---|
| Inconsistencias en `industria`: variantes "Tecnologia" (sin acento), "tech" (inglés/minúscula), "TECNOLOGÍA" (mayúsculas) además de "Tecnología" | 10 de 500 (2%) | Se estandarizaron todas las variantes a "Tecnología" para evitar fragmentar el análisis por industria |
| Valores faltantes en `gasto_salud_usd` | 33 de 500 (6.6%) | Se rellenaron con la mediana de la columna (\$45.66 USD) en lugar de eliminar filas, ya que 6.6% es una proporción baja y eliminar reduciría la muestra sin necesidad |
| Ahorro mensual negativo (`ahorro_mensual_usd` < 0) | 74 de 500 (14.8%) | Estos valores son legítimos (representan gasto mayor al ingreso) y **no se eliminaron**; se creó la columna booleana `ahorro_negativo` para poder analizarlos como grupo de riesgo financiero |

### 3. Perfil de la Muestra

La muestra de 500 respondentes se distribuye de forma desigual entre los seis países: **México** concentra el 30% de la muestra (150 personas), seguido de **Colombia** (80, 16%), **Argentina** y **Chile** (70 cada uno, 14%), y **Brasil** y **Perú** (65 cada uno, 13%). Las edades van de 18 a 32 años, con una media de **24.96 años** y mediana de 25. Las diez ocupaciones más comunes incluyen Diseñador Gráfico, Ingeniero, Community Manager, Gerente de Proyectos y Contador, distribuidas across diez industrias principales (Finanzas, Ingeniería, Ventas, Salud, Marketing, Tecnología, Educación, Diseño, Recursos Humanos y Retail). El 56.8% de la muestra tiene tarjeta de crédito, el 72.4% tiene cuenta de ahorro, y el 46.8% reporta tener deuda activa.

### 4. Hallazgos

#### 4.1 Ingreso por país

Brasil lidera en ingreso mediano (**$1,458 USD**/mes), seguido de Chile ($1,246), México ($1,067), Colombia ($857), Perú ($822) y Argentina ($799 — el más bajo). Brasil también muestra la mayor dispersión (desviación estándar de $592), lo que indica un mercado laboral más heterogéneo, con salarios que van desde $300 hasta $2,875. *Ver Figura 1.*

Esta brecha de casi el doble entre el país con mayor y menor ingreso significa que un mismo umbral de "ingreso bajo" no aplica uniformemente en la región — un programa que use metas de ahorro fijas en dólares penalizaría injustamente a los países con salarios más bajos. **Recomendación:** definir metas de ahorro como porcentaje del ingreso local, no como montos fijos en USD.

#### 4.2 Edad vs. comportamiento de ahorro

La tasa de ahorro crece de forma constante con la edad: 5.7% del ingreso en el grupo 18-22, subiendo a 8.3% (23-25), 11.7% (26-28) y 15.5% (29-32). El monto absoluto ahorrado casi se triplica, de $61/mes a $154/mes entre el grupo más joven y el mayor. *Ver Figura 2.*

Este patrón sugiere que el hábito de ahorro no es innato sino que se construye progresivamente con la experiencia laboral y la estabilidad de ingresos. **Recomendación:** dirigir contenido introductorio sobre construcción de hábitos de ahorro específicamente al segmento de 18-25 años, antes de que los gastos se acumulen con la edad.

#### 4.3 Desglose de gasto

En promedio, la vivienda absorbe el 28.5% del ingreso, seguida de alimentación (23.9%), transporte (10.1%), entretenimiento (8.7%), educación (8.1%) y salud (4.9%). Juntas, vivienda y alimentación representan más de la mitad del ingreso mensual (52.4%). *Ver Figura 3.*

Con más de la mitad del ingreso comprometido en necesidades básicas, el margen de maniobra financiera de estos jóvenes profesionales es reducido. **Recomendación:** el programa debe enfocarse en optimización de gasto en vivienda (negociación de renta, roommates, ubicación) más que en recortes de "gastos discrecionales" que ya son proporcionalmente pequeños.

#### 4.4 Tarjetahabientes vs. no tarjetahabientes

Quienes tienen tarjeta de crédito gastan 16.1% más en alimentación y 17.2% más en entretenimiento que quienes no tienen, pero también ahorran 6.7% más en promedio, con un ingreso apenas 1.5% mayor. *Ver tabla en análisis.*

El hecho de que el ingreso sea casi idéntico entre ambos grupos, pero el gasto discrecional sea notablemente mayor entre tarjetahabientes, sugiere que la tarjeta de crédito facilita mayor gasto sin necesariamente traducirse en menor ahorro — posiblemente por financiamiento a plazos. **Recomendación:** incluir un módulo específico sobre uso responsable de crédito, dirigido a quienes ya tienen tarjeta, enfocado en evitar que el gasto discrecional elevado erosione el ahorro a largo plazo.

#### 4.5 Uso de IA y satisfacción financiera

Existe una correlación positiva y significativa (r=0.57, p<0.001) entre horas semanales usando herramientas de IA y satisfacción financiera. El grupo de uso alto (11+ horas/semana, 21 personas) reporta una satisfacción promedio de 3.43/5, comparado con 2.54/5 en uso medio (381 personas) y 2.05/5 en uso bajo (98 personas). El grupo de alto uso también tiene el ingreso promedio más alto ($1,750). *Ver Figura 4.*

Aunque esta correlación no prueba causalidad — es posible que personas con mejor situación financiera tengan más tiempo o recursos para explorar herramientas de IA — el patrón es consistente y notable. **Recomendación:** incorporar herramientas de IA (presupuesto asistido, seguimiento de gastos) como parte del currículo del programa, y monitorear si su adopción efectivamente mejora los indicadores de bienestar financiero, no solo la percepción.

#### 4.6 Carga de vivienda por país

Argentina tiene la carga de vivienda más alta de la región (34.1% del ingreso), seguida de Chile (32.6%), México (28.2%), Brasil (26.9%), Colombia (25.4%) y Perú (24.6%, la más baja). *Ver Figura 5.*

La carga de vivienda en Argentina y Chile supera el umbral de 30% que suele considerarse "estrés habitacional" en estándares internacionales. **Recomendación:** priorizar el lanzamiento del programa en Argentina y Chile con un módulo específico de estrategias de vivienda (co-living, negociación de renta, subsidios disponibles), dado que ahí el margen financiero disponible para ahorro e inversión es más estrecho.

### 5. Recomendaciones

1. **Diseñar metas de ahorro como porcentaje del ingreso local**, no montos fijos en USD, dado que el ingreso mediano varía casi al doble entre Brasil ($1,458) y Argentina ($799) *(Hallazgo 4.1)*.
2. **Priorizar contenido de construcción de hábitos de ahorro para el segmento de 18-25 años**, cuya tasa de ahorro (5.7%-8.3%) es menos de la mitad que la del grupo de 29-32 años (15.5%) *(Hallazgo 4.2)*.
3. **Enfocar el programa en optimización de gasto en vivienda**, ya que junto con alimentación representa más de la mitad del ingreso (52.4%), dejando poco margen de maniobra en otras categorías *(Hallazgo 4.3)*.
4. **Incluir un módulo de uso responsable de crédito** dirigido a tarjetahabientes, cuyo gasto en entretenimiento es 17.2% mayor que el de no tarjetahabientes con ingreso casi idéntico *(Hallazgo 4.4)*.
5. **Lanzar primero en Argentina y Chile**, donde la carga de vivienda (34.1% y 32.6% respectivamente) supera el umbral de estrés habitacional, e incorporar herramientas de IA en el currículo dado su correlación positiva con la satisfacción financiera (r=0.57) *(Hallazgos 4.5 y 4.6)*.

### 6. Conclusión

Los datos muestran a una generación de jóvenes profesionales latinoamericanos con capacidad de ahorro limitada por la vivienda y el costo de vida, pero con un hábito financiero que mejora claramente con la edad y la experiencia. Las diferencias entre países son demasiado amplias para un programa uniforme: lo que funciona en Brasil no necesariamente aplica en Argentina. La oportunidad más clara está en intervenir temprano — antes de los 25 años — y en aprovechar herramientas digitales que ya muestran una asociación positiva con el bienestar financiero percibido.
