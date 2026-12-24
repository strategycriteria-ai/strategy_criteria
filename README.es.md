# <a name="strategy-is-criteria"></a>![Strategy Is Criteria](docs/images/logo.svg)

[한국어](README.md) | [English](README.en.md) | [简体中文](README.zh-CN.md) | [Español](README.es.md) | [Français](README.fr.md)

Con una pregunta de negocio y tus cifras, Strategy Is Criteria prepara **un informe de una página para tu responsable** o **un PowerPoint (PPT) de 5 diapositivas para la dirección**. No tienes que elegir el método de análisis.

![Una misma decisión sobre el presupuesto de publicidad en dos formatos: un informe de una página y una presentación de cinco diapositivas. Ambos recomiendan verificar 10 pagos antes de aumentar el gasto.](docs/images/report-or-slides.es.svg)

**Ejemplo ficticio del equipo de marketing.** [Configura tu agente](#agentes-compatibles) y pega esta pregunta en un chat nuevo.

```text
Usa Strategy Is Criteria.
Somos el equipo de marketing.
¿Aumentamos el presupuesto de
publicidad del mes que viene?

Hemos gastado 3 000 000 KRW.
Solo lo aumentaremos si el gasto
por cliente nuevo que paga
no supera los 50 000 KRW.
Hemos confirmado que la campaña
atrajo a 50 clientes que pagaron
por primera vez. Quedan otros 10
por verificar.
Revisaremos los registros de pago
a más tardar el viernes.

Redacta ahora un informe de una
página para mi responsable.
```

**Extracto del informe**

![El informe compara el coste por cliente nuevo: 60 000 KRW con 50 clientes y 50 000 KRW con 60.](docs/images/outputs/report.es.png)

<details>
<summary>Leer el texto del informe</summary>

> **Aplazar la decisión hasta confirmar cuántos clientes pagaron por primera vez**

Con los 50 clientes confirmados, el coste es de 3 000 000 ÷ 50 = **60 000 KRW** por cliente. Solo si se confirman los 10 restantes se cumple el límite: 3 000 000 ÷ 60 = **50 000 KRW**.

**Siguiente paso:** comprobar los 10 casos pendientes en los registros de pago a más tardar el viernes.

</details>

**PowerPoint para la dirección, diapositiva 4 de 5**

Si ya tienes el informe, sigue en el mismo chat:

```text
Convierte el informe en 5 diapositivas
para la dirección. Conserva las cifras
y la conclusión. Primero enséñame
los títulos.
```

![Con 9 clientes nuevos más, el coste sería de unos 50 847 KRW por cliente. Solo si los 10 son nuevos se cumple el límite de 50 000 KRW.](docs/images/outputs/slide-4.es.png)

<details>
<summary>Ver los cinco títulos</summary>

1. **Aplazar la decisión hasta confirmar cuántos clientes pagaron por primera vez**
2. El gasto por nuevo cliente de pago no debe superar los 50 000 KRW
3. Con 50 clientes confirmados, el coste es de 60 000 KRW por cliente
4. Con un solo cliente habitual, superamos el límite
5. Hay que cotejar los 10 casos con los registros de pago a más tardar el viernes

</details>

¿Solo necesitas el PowerPoint? Sustituye la última petición del primer mensaje por «Prepara ahora las 5 diapositivas completas para la dirección».

Por defecto, el agente propone un esquema de 5 a 7 diapositivas. Cuando lo apruebas, redacta los títulos y los puntos clave e indica las fuentes. Recibes un archivo `.pptx` si la herramienta permite crearlo; si no, recibes el texto de las diapositivas. El diseño depende de la herramienta.

[Instalación y agentes compatibles](#agentes-compatibles) · [Probar el ejemplo](#inicio-rápido) · [Más ejemplos](#más-ejemplos) · [El libro](#el-libro)

Las guías y los documentos de referencia enlazados están en inglés.

## Antes de empezar

Sigue las [instrucciones para tu agente](#agentes-compatibles) y cuéntale qué tienes que decidir, para cuándo y qué datos has podido confirmar.

**Para solicitar una aprobación**, indica quién va a leer el texto y distingue los requisitos de las preferencias. «Escribe tres líneas para la responsable de compras. Entre los proveedores que entreguen en un máximo de 10 días naturales, elige el de menor coste total, con envío incluido». Facilita ambas ofertas y los plazos, indicando qué está confirmado y qué es una estimación.

**Si falta la justificación**, pregunta en el mismo chat: «¿Por qué descartaste la oferta más barata? ¿Qué tendría que cambiar para volver a considerarla? Indica un documento que deba comprobar».

## ¿Cómo elige el agente el método de análisis?

Primero identifica **qué podría cambiar la decisión**. De los 100 marcos de análisis, elige los que se ajustan a la pregunta y se pueden aplicar con los datos disponibles. Descarta los que no aportan información nueva.

![El árbol de hipótesis sirve para comprobar si un socio puede empezar a tiempo. Debe confirmarlo para los próximos 28 días. A necesita 45 días y B estima 30, así que conviene aplazar la prueba.](docs/images/framework-choice.es.svg)

**¿Por qué un árbol de hipótesis?** Saber cuál de los socios es más rápido no basta. Hay que comprobar si alguno puede empezar a tiempo.

Los tres métodos son ejemplos, no pasos obligatorios. El agente utiliza hasta tres por respuesta. Si faltan criterios o datos, indica qué aclarar antes de puntuar.

## Inicio rápido

Abre una conversación nueva y prueba con este caso ficticio. En Codex, empieza con `$strategy-is-criteria`.

> Usa Strategy Is Criteria. Cuatro compradores firmaron cartas de intención. Ninguno se ha comprometido a pagar. Tenemos seis semanas para probar el producto en un mercado nuevo y necesitamos un socio para vender allí. ¿Lo lanzamos ya? Respóndeme con lo que sabemos.

![30 de junio. Cuatro cartas de intención y ningún compromiso de pago. Aplaza el lanzamiento y pide al socio que confirme cuándo podría empezar una prueba piloto a pequeña escala.](docs/images/decision-flow.es.svg)

Con «Respóndeme con lo que sabemos» obtienes una recomendación provisional. Si omites esa frase, el agente puede hacerte preguntas antes de responder.

## De la pregunta a la aprobación

Dos semanas después, envía este mensaje en la misma conversación.

> Novedades del 14 de julio. Dos compradores se retiraron. Necesitamos que un socio confirme que puede empezar en los próximos 28 días. El socio A necesita 45 días. El socio B calcula que tardará 30. ¿Sigue teniendo sentido hacer la prueba piloto? Respóndeme ahora.

![Conviene aplazar la prueba piloto. El socio A empezaría 17 días tarde. Incluso si el socio B cumple su previsión, se retrasaría 2 días.](docs/images/harborlight.es.svg)

Reconsidera la decisión solo si un socio confirma que puede empezar dentro del plazo. [Leer el caso completo de Harborlight](docs/use-case-market-entry.md).

## Cómo usarlo

Si recibes datos nuevos, añádelos a la misma conversación y pregunta si cambia la recomendación. Si solo quieres presentar la respuesta de otra forma, pide que cambie el formato. Se conservan las cifras, las fuentes y el orden de preferencia de las opciones.

## Elige entre un informe escrito y una presentación

![Un informe de una página y una diapositiva con el mismo gráfico de barras y la misma línea de referencia.](docs/images/report-and-slides.webp)

Si no eliges formato, el agente te pregunta una sola vez. Si dices «Respóndeme ahora» sin especificar el formato, recibes un informe de una página. Para pasar del informe a una presentación, pide «Convierte el informe en diapositivas sin cambiar las cifras, las fuentes ni la recomendación».

El agente puede recomendar **seguir adelante**, **esperar** o **descartar la propuesta**. Marca las cifras pendientes con `[Por confirmar]`. La falta de datos no basta para descartar una propuesta.

[Detalles de los formatos](references/output-formats.md)

## Más ejemplos

Los tres casos son ficticios. Despliega la pregunta que te interese.

<details>
<summary>Antes de invertir: las ventas crecieron un 20 %. ¿También crecieron si excluimos al cliente principal?</summary>

> Usa Strategy Is Criteria. Antes de invertir en Empresa X, quiero comparar sus informes anuales de 2024 y 2025. Las ventas consolidadas pasaron de 100 000 a 120 000 millones de KRW y las ventas al mismo cliente principal, de 20 000 a 40 000 millones. Solo seguiré estudiando la inversión si crecieron las ventas al resto de los clientes. ¿Se cumple esa condición? Cita la fecha de presentación y la tabla de cada informe si están disponibles. Señala qué datos faltan sin inventar referencias.

**Respuesta de ejemplo**

**No. Las ventas al resto de los clientes se mantuvieron en 80 000 millones de KRW.** Los 20 000 millones de aumento proceden del cliente principal. Con estas cifras, el análisis se detiene aquí. Sin los informes no puedo verificar las fechas ni las tablas.

| Ventas (millones de KRW) | 2024 | 2025 | Variación |
|---|---:|---:|---:|
| Total | 100 000 | 120 000 | +20 000 |
| Cliente principal | 20 000 | 40 000 | +20 000 |
| Resto de clientes | 80 000 | 80 000 | 0 |

**Método.** El árbol de temas (F089) separa las ventas al cliente principal de las ventas al resto. Así se ve de dónde viene el crecimiento.

**Qué comprobar.** Revisa la nota sobre clientes principales de ambos informes para confirmar que se trata del mismo cliente y que las ventas se calcularon con el mismo criterio.

**¿Aún no tienes las cifras?** Adjunta los dos informes anuales públicos o sus enlaces y pregunta:

> Busca en los dos informes anuales de [empresa] las ventas consolidadas y las ventas al cliente principal. Compara las cifras de ambos años. Si no puedes confirmar que se trata del mismo cliente, dime qué información falta.

</details>

<details>
<summary>¿Cuánto me faltará al mes para cubrir los costes si vendo 90 cafés al día?</summary>

> Quiero abrir una segunda cafetería. Preveo vender 90 cafés al día durante 25 días al mes. Cada café se vende a 5 000 KRW y el proveedor confirma que los ingredientes y el envase cuestan 2 500 KRW por café. Los costes fijos mensuales son de 6 000 000 KRW. ¿Cuánto me faltará al mes para cubrir los costes? Respóndeme ahora.

**Te faltarán 375 000 KRW al mes.** Cada café deja 2 500 KRW. A 90 cafés al día durante 25 días, te quedarán 5 625 000 KRW para cubrir los 6 000 000 KRW de costes fijos.

**Método.** Con el precio confirmado, el punto de equilibrio (F077) es de 96 cafés al día. Faltan 6 cafés diarios × 2 500 KRW × 25 días = 375 000 KRW al mes.

</details>

<details>
<summary>¿Qué proveedor elegir si la oferta más barata llega tarde?</summary>

> Usa Strategy Is Criteria. Tenemos dos ofertas en firme para el mismo pedido. La entrega en un máximo de 10 días naturales es obligatoria. Entre quienes cumplan el plazo, elige el precio total más bajo. A ofrece 9 millones de KRW y entrega en 14 días. B ofrece 10 millones de KRW y entrega en 8 días. ¿A quién elegimos?

**Respuesta de ejemplo**

**Elige a B.** Es el único que cumple el plazo. La oferta de A es un millón de KRW más barata y la entrega se retrasaría 4 días.

**Método.** La matriz de decisión (F097) compara las ofertas con los mismos criterios. Primero se descartan las que incumplen el plazo y luego se compara el precio total.

**Qué comprobar.** Vuelve a considerar a A solo si confirma que puede entregar en 10 días naturales o menos por los mismos 9 millones de KRW.

</details>

## Agentes compatibles

[Descarga el ZIP](https://github.com/strategycriteria-ai/strategy_criteria/archive/refs/heads/main.zip) sin iniciar sesión en GitHub. Descomprímelo y cambia el nombre de la carpeta `strategy_criteria-main` a `strategy-is-criteria`.

**Elige una sola herramienta**

- [Claude](docs/installation.md#claude-hosted) · Vuelve a comprimir la carpeta en formato ZIP y súbela desde **Plugins → Add → Upload plugin**.
- [Cursor](docs/installation.md#cursor) · Coloca la carpeta `strategy-is-criteria` en `.cursor/skills/` dentro de tu proyecto.
- [ChatGPT](docs/installation.md#chatgpt) · Si tienes la opción habilitada, ve a **Plugins → Skills → Add → Upload**.

**¿Usas Grok Bot o Muse (Meta)?** No necesitas instalar nada en tu equipo. Adjunta `strategy-is-criteria.txt` al chat. Si solo tienes el ZIP, descomprímelo y [prepara el archivo adjunto](docs/installation.md#chat-file) con el contenido de la carpeta.

> Usa Strategy Is Criteria del archivo adjunto para responder a esta pregunta: [tu pregunta]. Si no puedes leer el marco de análisis que necesitas, dime qué falta.

**¿Ya tienes el ZIP?** Consulta [cómo instalarlo desde el ZIP](docs/installation.md#install-from-a-zip) y sigue las [instrucciones para tu agente](docs/installation.md#platform-setup).

<details>
<summary>Instalar con Git en macOS o Linux</summary>

Ejecuta estos comandos una sola vez. Si usas Windows, consulta las [instrucciones para PowerShell](docs/installation.md#shared-checkout).

```bash
mkdir -p ~/.agents/skills
git clone https://github.com/strategycriteria-ai/strategy_criteria.git ~/.agents/skills/strategy-is-criteria
test -f ~/.agents/skills/strategy-is-criteria/SKILL.md
```

</details>

**Protege la información confidencial.** Anonimiza los datos personales y usa rangos para las cifras sensibles. Omite los secretos comerciales, la información financiera sin publicar y el texto de los contratos.

| Agente | [Cómo empezar](docs/installation.md) |
|---|---|
| Claude Code | [`/strategy-is-criteria`](docs/installation.md#claude-code) |
| Claude hosted | Activa la [herramienta que has subido](docs/installation.md#claude-hosted) y haz tu pregunta. |
| ChatGPT | [Sube la habilidad](docs/installation.md#chatgpt) si tu espacio de trabajo lo permite. |
| Codex | [`$strategy-is-criteria`](docs/installation.md#codex) |
| Cursor | Pide al agente que use [`strategy-is-criteria`](docs/installation.md#cursor). |
| Gemini CLI | Ejecuta [`/skills list`](docs/installation.md#gemini-cli) y pídela por su nombre. |
| OpenClaw | [`/skill strategy-is-criteria`](docs/installation.md#openclaw) |
| OpenCode | Pide que use [`strategy-is-criteria`](docs/installation.md#opencode). |
| Hermes Agent | [`/strategy-is-criteria`](docs/installation.md#hermes-agent) |
| Grok Bot | [Adjunta el archivo al chat](docs/installation.md#grok-bot). Una vez probado el procedimiento, puedes guardarlo como una habilidad privada llamada `strategy-is-criteria`. |
| Muse | [Adjunta el archivo al chat](docs/installation.md#muse) y haz tu pregunta. No hace falta instalarlo en Muse. |

OpenClaw · `openclaw skills check` · [Configurar `OPENCLAW_STATE_DIR`](docs/installation.md#openclaw)

## El libro

En *CRITERIA: 비즈니스 판단의 기준* («Criterios para tomar decisiones empresariales»), Joonmo Park y Eungang Choi presentan los 100 métodos de análisis que utiliza Strategy Is Criteria. No necesitas comprar el libro para usar la herramienta.

En el [ejemplo de la campaña](#strategy-is-criteria), la pregunta clave es cuántos clientes deben pagar por primera vez para cumplir el límite de gasto. Hacen falta 60. Con 50 confirmados, hay que verificar los 10 restantes. Si uno no corresponde a una primera compra, el coste supera el límite.

## Seis etapas de decisión y seis áreas de análisis

Puedes centrarte en una tarea concreta, como comparar dos proveedores, o abordar la decisión completa en varios intercambios. Para retomarla más adelante, pide el resumen de la decisión, `strategy_state`, e inclúyelo en tu próximo mensaje junto con los datos nuevos.

<details>
<summary>Cómo se utilizan los 100 marcos de análisis</summary>

El análisis completo consta de seis etapas. Primero se formula la pregunta, se revisan los datos y se identifican las limitaciones. A continuación se comparan las opciones, se comprueban los cálculos y se fijan las condiciones para dar el visto bueno.

Las seis áreas agrupan los [100 marcos de análisis](references/tool-index.md) por tema. Cada marco se explica en una ficha breve. El agente utiliza hasta tres fichas por respuesta.

| Área | Fichas |
|---|---|
| Entorno y sector | [F001–F015](references/domain-1-external-industry.md) |
| Clientes y mercados | [F016–F035](references/domain-2-customer-market.md) |
| Capacidades y operaciones | [F036–F055](references/domain-3-capability-operations.md) |
| Organización y cambio | [F056–F070](references/domain-4-organization-change.md) |
| Finanzas e inversión | [F071–F085](references/domain-5-finance-investment.md) |
| Resolución de problemas y toma de decisiones | [F086–F100](references/domain-6-problem-decision.md) |

</details>

## Para saber más

- [Cómo se trabaja con información incompleta](references/lay-path.md) · [Instrucciones completas](SKILL.md)
- [Mantenimiento y pruebas](docs/maintaining.md)

<details>
<summary>Fuente, créditos y fragmento original del ejemplo</summary>

Los marcos de análisis proceden de `criteria-business-judgment-frameworks-100-v2.55.pdf`. El repositorio no incluye el PDF.

- Page count: 288
- `PDF viewer page = printed footer + 2`
- SHA-256 `ed3d001b685b1fb05f2c7878b0ea83f15ea0aaf8fb6f08fd494a33908289eb59`

La evaluación utilizó perfiles ficticios de los conjuntos de datos [Nemotron-Personas-Korea](https://huggingface.co/datasets/nvidia/Nemotron-Personas-Korea) y [Nemotron-Personas-USA](https://huggingface.co/datasets/nvidia/Nemotron-Personas-USA) de NVIDIA, con licencia [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). El repositorio no incluye esos datos.

Estas son las dos frases originales en inglés sobre la primera evaluación de Harborlight.

```text
Preferred: bounded pilot within the approved limit.
Reversal threshold: prefer hold if no confirmed activation path fits the six-week limit.
```

</details>

## Licencia

Copyright (c) 2026 Joonmo Park, Eungang Choi

La licencia [MIT](LICENSE) cubre los archivos originales de la habilidad, las guías de los marcos de análisis, el código, la documentación y los diagramas del proyecto. Puedes usarlos con fines comerciales, modificarlos, redistribuirlos y venderlos. Toda copia o parte sustancial debe conservar el aviso de derechos de autor y el de autorización.

El libro, incluidos el manuscrito, el PDF, la cubierta y la maquetación, queda fuera de la licencia MIT. Se reservan todos los derechos sobre el libro. [Derechos sobre el libro y créditos de terceros](NOTICE).
