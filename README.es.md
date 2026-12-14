# Strategy Is Criteria

[한국어](README.md) | [English](README.en.md) | [简体中文](README.zh-CN.md) | [Español](README.es.md) | [Français](README.fr.md)

Strategy Is Criteria es una habilidad para agentes de IA que te ayuda a decidir qué hacer y qué datos comprobar. El agente elige el método de análisis. Tras [configurar tu agente](#agentes-compatibles), pega esta pregunta en un chat nuevo.

**Elige una sola herramienta.**

- [Claude](docs/installation.md#claude-hosted)
- [Cursor](docs/installation.md#cursor)
- [ChatGPT](docs/installation.md#chatgpt)

**Pregunta para copiar (caso ficticio)**

```text
Usa Strategy Is Criteria.
¿Alquilo un segundo local?
Solo firmaré si cubro los costes
con los 90 cafés diarios que preveo.

Abriré 25 días al mes. Costes fijos:
6 000 000 KRW al mes.
Precio por café: 5 000 KRW.
Ingredientes y envase por café:
2 000 o 2 500 KRW. El proveedor
lo confirmará el viernes.
Dame una respuesta breve ahora.
```

**Respuesta de ejemplo · Espera a recibir el presupuesto antes de firmar.**

| Coste por café | Mínimo diario | Con 90 cafés |
|---|---:|---:|
| 2 000 KRW | 80 | +10 cafés |
| 2 500 KRW | 96 | −6 cafés |

**El viernes**, pide el presupuesto al proveedor. Si confirma un coste de 2 000 KRW por café, vuelve a plantearte la firma.

[Instalación y agentes compatibles](#agentes-compatibles) · [Probar el ejemplo](#inicio-rápido) · [Más ejemplos](#más-ejemplos) · [El libro](#el-libro)

Las guías y los documentos de referencia enlazados están en inglés.

## Antes de empezar

Sigue las [instrucciones para tu agente](#agentes-compatibles) y cuéntale qué tienes que decidir, para cuándo y qué datos has podido confirmar.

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

Si no indicas el formato, el agente te pregunta una sola vez cuál prefieres, salvo que añadas «Respóndeme ahora». En ese caso, recibes directamente un informe de una página.

- **Informe.** «¿Nos conviene abrir un segundo local este trimestre? Respóndeme ahora con un informe escrito. Explica qué podría cambiar la recomendación y qué conviene comprobar primero».
- **Presentación.** «Prepara una presentación para explicar al equipo si nos conviene abrir un segundo local este trimestre».
- **Cambio de formato.** «Convierte el informe anterior en diapositivas. Mantén la recomendación y las condiciones de las que depende».

Para una presentación, el agente propone primero los títulos de 5 a 7 diapositivas y espera tu aprobación. Si añades «Respóndeme ahora», entrega la presentación completa de una vez. Solo puedes obtener un archivo `.pptx` si la aplicación que utilizas permite crearlo.

La recomendación puede ser **seguir adelante**, **esperar** o **descartar la propuesta**. El informe y la primera diapositiva usan el mismo veredicto. La falta de datos no es motivo para descartarla ni para titular la diapositiva como un rechazo. Si una sola comprobación basta para decidir, el agente solo pide esa.

**Segundo local · La misma recomendación en el informe y en la primera diapositiva**

> **Esperar.** Decide cuando hayas comprobado cuántos pedidos se pagan al día y a cuánto ascienden los costes fijos mensuales.
>
> Pedidos pagados al día: `[Por confirmar]`. Costes fijos mensuales: `[Por confirmar]`.
>
> **Siguiente paso.** Pide al arrendador un presupuesto que separe el alquiler de los gastos fijos mensuales. Plazo: [Por confirmar].

[Detalles de los formatos](references/output-formats.md)

## Más ejemplos

Los tres casos son ficticios. Despliega la pregunta que te interese. Para la cafetería, sigue en el chat del [primer ejemplo](#strategy-is-criteria).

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
<summary>Segunda cafetería: ¿qué cambia al llegar el presupuesto del viernes?</summary>

> El proveedor me ha confirmado este viernes que los ingredientes y el envase cuestan 2 500 KRW por café. Lo demás no cambia. Si vendo 90 cafés al día, ¿cuánto me faltará al mes para cubrir los costes? Respóndeme ahora.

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

En el [ejemplo de la cafetería](#strategy-is-criteria), uno de esos métodos, el cálculo del punto de equilibrio, permite saber si basta con vender 90 cafés al día. Con un coste variable de 2 000 KRW por café, cubres los costes a partir de 80. Si el coste sube a 2 500 KRW, necesitas vender 96 al día y los 90 previstos ya no bastan.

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
