# Marco normativo y de política pública de IA y protección de datos personales en Colombia

### Verificación de fuentes para un informe académico sobre un sistema de IA de prevalidación del registro de cuentas bancarias de prestadores de salud en la ADRES

**Fecha de verificación:** 15 de noviembre de 2026
**Método:** consulta directa (fetch/HTTP) a normogramas y sedes oficiales. Cada URL de la tabla fue abierta y su contenido contrastado con el texto de la norma citada. Se indica expresamente cuando una URL no pudo abrirse o cuando el dato proviene de una fuente secundaria.

> **Advertencia metodológica.** Durante la verificación aparecieron **cuatro errores materiales** en las premisas del encargo, que se corrigen en el Anexo A. Los más graves: el CONPES de IA **no es de 2022 sino de 2025**, y la resolución de la ADRES sobre cuentas bancarias **no es de 2026 sino de 2025**. Un informe que reproduzca las premisas originales quedaría con citas falsas.

---

## (a) Tabla de normas y documentos verificados

### Bloque 1 — Protección de datos personales

| # | Nombre exacto | Número / año | Entidad emisora | Fecha / D.O. | URL verificada | Estado |
|---|---|---|---|---|---|---|
| 1 | *Por la cual se dictan disposiciones generales para la protección de datos personales* | **Ley Estatutaria 1581 de 2012** | Congreso de la República | 17 oct 2012 / D.O. 48.587 de 18 oct 2012 | http://www.secretariasenado.gov.co/senado/basedoc/ley_1581_2012.html | **NORMA VIGENTE** (ley estatutaria) |
| 2 | *Por la cual se dictan las disposiciones generales del hábeas data y se regula el manejo de la información contenida en bases de datos personales, en especial la financiera, crediticia, comercial, de servicios y la proveniente de terceros países* | **Ley Estatutaria 1266 de 2008** | Congreso de la República | **31 dic 2008** / D.O. 47.219 de 31 dic 2008 | http://www.secretariasenado.gov.co/senado/basedoc/ley_1266_2008.html | **NORMA VIGENTE** |
| 3 | *Por el cual se reglamenta parcialmente la Ley 1581 de 2012* | **Decreto 1377 de 2013** | Presidencia de la República (MinCIT) | 27 jun 2013 | https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=53646 | **NORMA VIGENTE**, compilada |
| 4 | *Decreto Único Reglamentario del Sector Comercio, Industria y Turismo* — contiene el régimen compilado de datos personales (arts. 2.2.2.25.x, p. ej. **2.2.2.25.6.1**, deber de responsabilidad demostrada) | **Decreto 1074 de 2015** | Presidencia de la República | 26 may 2015 / D.O. 49.523 | https://normograma.mintic.gov.co/mintic/compilacion/docs/decreto_1074_2015.htm | **NORMA VIGENTE** |
| 5 | *Decreto Único Reglamentario del Sector de Inclusión Social y Reconciliación* | **Decreto 1084 de 2015** | Presidencia de la República | 2015 | https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=77715 | VIGENTE, pero **NO regula datos personales** (ver Anexo A) |
| 6 | Decreto 2952 de 2010 (reglamentario, compilado en el Decreto 1074 de 2015) | Decreto 2952 de 2010 | Presidencia | 2010 | Citado en la Circular 002/2024 SIC (nota 14); no abierto directamente | VIGENTE (compilado) |

**Sobre el llamado "Decreto 1414 de 2023":** **no existe** como norma de protección de datos personales ni de tratamiento por entidades públicas. Ver Anexo A y sección (d).

**Sobre la Ley 1266 de 2008 y los datos bancarios (pertinencia):** es pertinente de forma **limitada y condicionada**. Su ámbito es la *información financiera, crediticia, comercial y de servicios* destinada a evaluar riesgo (Corte Constitucional, C-1011 de 2008, citada en la propia Circular 002/2024). El registro operativo de una cuenta bancaria para efectos de giro **no** es, en sí, un dato de riesgo crediticio; el régimen aplicable es principalmente la Ley 1581 de 2012. Cobra relevancia si el sistema de IA **perfila financieramente** al prestador (cartera, glosas, siniestralidad), caso en el cual se activan el art. **19A** de la Ley 1266 (responsabilidad demostrada: "deben ser capaces de demostrar") y el deber de reportar a la Superintendencia Financiera/SIC según el rol.

### Bloque 2 — Autoridad de control (SIC): guías, circulares y sanciones

| # | Nombre exacto | Número / año | Entidad emisora | Fecha / D.O. | URL verificada | Estado |
|---|---|---|---|---|---|---|
| 7 | *Lineamientos sobre el Tratamiento de Datos personales en Sistemas de Inteligencia Artificial* | **Circular Externa 002 de 2024** | **Superintendencia de Industria y Comercio (SIC)** — Delegatura para la Protección de Datos Personales; firma la Superintendente Cielo Elainné Rusinque Urrego | **21 ago 2024** / D.O. 52.856 de 22 ago 2024 | https://normograma.crcom.gov.co/crc/compilacion/docs/circular_superindustria_0002_2024.htm · alt. gov.co: https://normograma.mintic.gov.co/mintic/compilacion/docs/circular_superindustria_0002_2024.htm | **VIGENTE — EXISTE Y FUE VERIFICADA.** Instrucción de la autoridad de control |
| 8 | Funciones de la SIC como autoridad de datos: art. 21 literales a) y e) de la Ley 1581 de 2012; numeral 55 del art. 1 del **Decreto 4886 de 2011**, modificado por el **Decreto 092 de 2022** | — | Presidencia | 2011 / 2022 | Citados en la Circular 002/2024 (no abiertos directamente) | VIGENTE |
| 9 | Régimen sancionatorio: **art. 23 de la Ley 1581 de 2012** (multas hasta 2.000 SMLMV, suspensión, cierre) y **art. 24** (criterios de graduación) | Ley 1581 de 2012, arts. 23-24 | Congreso | 2012 | http://www.secretariasenado.gov.co/senado/basedoc/ley_1581_2012.html | VIGENTE — **con límite clave** (ver Hallazgo 2) |

**Contenido de la Circular 002 de 2024 (verificado en el texto completo).** No es una guía indicativa: es una **instrucción** ("esta Superintendencia… instruye… en los siguientes términos") con diez numerales:

- **I.** Ponderación obligatoria con cuatro criterios: idoneidad, necesidad, razonabilidad y proporcionalidad en sentido estricto.
- **II.** **Principio de precaución:** ante falta de certeza sobre potenciales daños, "deberán abstenerse de realizar dicho Tratamiento o adoptar medidas precautorias o preventivas".
- **III.** Gestión de riesgos como elemento del principio de responsabilidad demostrada.
- **IV.** **Estudio de impacto de privacidad previo y documentado** cuando sea probable un alto riesgo, con tres contenidos mínimos (descripción de operaciones; evaluación y clasificación de riesgos; medidas previstas).
- **V.** Datos "veraces, completos, exactos, actualizados, comprobables y comprensibles"; prohibición de datos parciales o que induzcan a error.
- **VI.** Privacidad desde el diseño y por defecto; menciona la privacidad diferencial.
- **VII.** Derecho de acceso e información del titular en cualquier momento.
- **VIII.** Medidas tecnológicas, humanas, administrativas, físicas y contractuales, **auditables por la autoridad**.
- **IX.** Que un dato sea "accesible al público" **no** lo convierte en dato público.
- **X.** Estrategias demostrables para garantizar los derechos de los titulares.

**Advertencia para no confundir circulares:** existe también una **Circular Externa 002 de 2026 de la SIC**, pero su objeto es el **tratamiento de datos personales en procesos electorales** (perfilamiento, segmentación política), **no** la IA. No es la norma que busca el punto 2 del encargo.

### Bloque 3 — Política pública nacional de IA (soft law / documentos CONPES)

| # | Nombre exacto | Número / año | Entidad emisora | Fecha | URL verificada | Estado |
|---|---|---|---|---|---|---|
| 10 | *Política Nacional para la Transformación Digital e Inteligencia Artificial* | **Documento CONPES 3975** | DNP — Consejo Nacional de Política Económica y Social (con MinTIC y DAPRE) | **8 de noviembre de 2019** | https://colaboracion.dnp.gov.co/CDT/Conpes/Econ%C3%B3micos/3975.pdf | **POLÍTICA PÚBLICA VIGENTE** (no es ley) |
| 11 | *Política Nacional de Inteligencia Artificial* | **Documento CONPES 4144** | DNP — Consejo Nacional de Política Económica y Social (DNP, MinDefensa, MinTrabajo, MinCIT, MinEducación, MinTIC, MinCiencias, DAPRE) | **14 de febrero de 2025** | https://colaboracion.dnp.gov.co/CDT/Conpes/Econ%C3%B3micos/4144.pdf | **POLÍTICA PÚBLICA VIGENTE** |
| 12 | *Marco Ético para la Inteligencia Artificial en Colombia* | — (documento, **octubre de 2021**) | Presidencia de la República / MinTIC | oct 2021 | https://dapre.presidencia.gov.co/td/marco-etico-para-la-inteligencia-artificial-en-colombia-2021.pdf | **SOFT LAW.** URL responde HTTP 200; es PDF escaneado, por lo que **no cito su contenido literal** |
| 13 | *Uso responsable de la IA — Guía Ética para la Implementación, Desarrollo y Uso de Sistemas de Inteligencia Artificial en Entidades Públicas de Colombia* | — (publicada **31 dic 2025**) | **Presidencia de la República** (Alto Consultor para la Transformación Digital), con DNP, MinTIC, MinCiencias y CRC | dic 2025 | https://colaboracion.dnp.gov.co/CDT/Desarrollo%20Digital/Publicaciones/Gui%CC%81a%20Etica%20IA%20final_v00.pdf | **SOFT LAW / lineamiento** (no vinculante) |
| 14 | Nota oficial de lanzamiento de la Guía Ética | — | DNP | 31 dic 2025 | https://dnp.gov.co/Prensa_/Noticias/Paginas/gobierno-impulsa-guia-etica-de-inteligencia-artificial.aspx | Fuente de contexto |
| 15 | Artículo institucional sobre el CONPES 4144 (6 ejes, 100+ acciones, $479.000 millones, aprobado 14 feb 2025) | — | DNP, Revista Planeación y Desarrollo No. 21 | 16 may 2025 | https://www.dnp.gov.co/publicaciones/Planeacion/Paginas/conpes-4144-hoja-de-ruta-colombia-inteligencia-artificial-retos-actuales-transformacion-futura.aspx | Fuente de contexto |

**Sobre la "Estrategia Nacional de IA":** **no existe** un documento colombiano con ese nombre exacto. El instrumento equivalente es el **CONPES 4144 de 2025**. A la fecha de verificación, el Gobierno tramita las **bases del PND 2026-2030** ("Colombia, la Patria Milagro"), presentadas al Congreso el 13 de noviembre de 2026, que podrían actualizar la hoja de ruta; **no verifiqué su contenido en materia de IA**.

### Bloque 4 — Proyecto de ley de IA en el Congreso

| # | Identificación | Autores | Estado | URL verificada |
|---|---|---|---|---|
| 16 | **Proyecto de Ley No. 043 de 2025 Senado — 324 de 2025 Cámara.** *"Por medio de la cual se regula la inteligencia artificial en Colombia para garantizar su desarrollo ético, responsable, competitivo e innovador, y se dictan otras disposiciones"* | Iniciativa **gubernamental**: Yesenia Olaya Requene (MinCiencias), José Daniel Rojas Medellín (MinEducación), Julián Ruperto Molina Gómez | Radicado **28 jul 2025**; publicado (Gacetas 1300/25 y 1390/25); ponencia para primer y tercer debate **12 dic 2025** (Gacetas 2348/25, 2349/25 y 84/26); **ARCHIVADO POR TRÁNSITO DE LEGISLATURA el 20 de junio de 2026** (art. 190, Ley 5 de 1992) | https://congresovisible.uniandes.edu.co/proyectos-de-ley/ppor-medio-de-la-cual-se-regula-la-inteligencia-artificial-en-colombia-para-garantizar-su-desarrollo-etico-responsable-competitivo-e-innovador-y-se-dictan-otras-disposiciones-regula-la-inteligencia-artificial/14674/ |
| 17 | **Proyecto de Ley No. 025 de 2026 Cámara.** Regula la IA "para garantizar su desarrollo ético y responsable". Retoma el articulado del 324/2025 | **36 Representantes** (Aída Marina Quilcué Vivas, Alexandra Pineda Ortiz, Alfredo Mondragón Garzón, David Alejandro Toro Ramírez, Gabriel Becerra Yáñez, María Fernanda Carrascal Rojas, entre otros) y **8 Senadores** (Alex Xavier Flórez Hernández, Carlos Alberto Benavides Mora, David Ricardo Racero Mayorca, Diana Carolina Corcho Mejía, Isabel Cristina Zuleta López, entre otros) | **EN TRÁMITE.** Radicado **21 de julio de 2026**; publicado en **Gaceta del Congreso No. 878 de 2026**; ponencia para **primer debate en Comisión Sexta de Cámara** (ponentes: David Alejandro Toro Ramírez —coordinador—, Laura Isabel Vera Zapata y Mauricio Andrés Toro Orjuela, quien reemplazó a Melissa Orrego Eusse el 3 sep 2026) | https://www.camara.gov.co/wp-content/uploads/2026/09/proyectos-ley/publicaciones/proyecto-36127/PPD-PL-025-26C-CON-FIRMAS.pdf |

**Consecuencia jurídica del archivo:** al haberse archivado por tránsito de legislatura (y no suspendido), el trámite **no puede retomarse** en el punto en que quedó; una eventual ley exige texto nuevo y agotar los debates desde el inicio. La ponencia del PL 025 de 2026 confirma que la iniciativa busca que la **SIC** ejerza "de manera residual" la inspección, vigilancia y control en la materia.

### Bloque 5 — Decisiones administrativas automatizadas, acto administrativo y motivación

| # | Nombre exacto | Número / año | Entidad emisora | Fecha / D.O. | URL verificada | Estado |
|---|---|---|---|---|---|---|
| 18 | *Código de Procedimiento Administrativo y de lo Contencioso Administrativo (CPACA)* | **Ley 1437 de 2011** | Congreso | 18 ene 2011 / D.O. 47.956; rige desde 2 jul 2012 | http://www.secretariasenado.gov.co/senado/basedoc/ley_1437_2011.html (arts. 1-41) · http://www.secretariasenado.gov.co/senado/basedoc/ley_1437_2011_pr001.html (arts. 42 y ss.) | **NORMA VIGENTE** (con reformas de la Ley 2080 de 2021) |
| 19 | *Por medio de la cual se regula el derecho fundamental de petición y se sustituye un título del CPACA* | **Ley 1755 de 2015** | Congreso | 30 jun 2015 / D.O. 49.559 | http://www.secretariasenado.gov.co/senado/basedoc/ley_1755_2015.html | **NORMA VIGENTE** |
| 20 | *Ley de Transparencia y del Derecho de Acceso a la Información Pública Nacional* | **Ley 1712 de 2014** | Congreso | 6 mar 2014 / D.O. 49.084 | http://www.secretariasenado.gov.co/senado/basedoc/ley_1712_2014.html | **NORMA VIGENTE** |
| 21 | *Por la cual se adiciona el Título 20 al Decreto 1078 de 2015… para la digitalización y automatización de trámites y su realización en línea* | **Decreto 088 de 2022** (adiciona el **Decreto 1078 de 2015**, DUR Sector TIC) | MinTIC / Presidencia | 24 ene 2022 / D.O. 51.927 | https://apps.procuraduria.gov.co/normograma/compilacion/docs/decreto_0088_2022.htm | **NORMA VIGENTE** |
| 22 | *Por medio de la cual se establecen disposiciones transversales… en relación con la racionalización de trámites* (arts. 3, 5 y 6) | **Ley 2052 de 2020** | Congreso | 25 ago 2020 / D.O. 51.417 | http://www.secretariasenado.gov.co/senado/basedoc/ley_2052_2020.html | **NORMA VIGENTE** |
| 23 | Doctrina académica: *Análisis de la Automatización del Acto Administrativo en el Contexto de la Inteligencia Artificial* | García Correa, S. (2025) | Universidad de Antioquia, Especialización en Derecho Administrativo | 2025 | https://bibliotecadigital.udea.edu.co/server/api/core/bitstreams/f1a5004a-fcf9-4577-8ff0-2bc705d8b9fa/content | **DOCTRINA** (no vinculante) |

**Texto verificado de las disposiciones decisivas del CPACA:**

- **Art. 3:** principios de debido proceso, igualdad, imparcialidad, buena fe, transparencia, publicidad, eficacia, economía y celeridad (num. 13: "incentivarán el uso de las tecnologías de la información").
- **Art. 35:** "Los procedimientos administrativos se adelantarán por escrito, verbalmente, **o por medios electrónicos**".
- **Art. 42 (Contenido de la decisión):** "…se tomará la decisión, **que será motivada**. La decisión resolverá todas las peticiones que hayan sido oportunamente planteadas…".
- **Art. 44 (Decisiones discrecionales):** "…debe ser **adecuada a los fines de la norma que la autoriza, y proporcional a los hechos** que le sirven de causa".
- **Art. 57 (Acto administrativo electrónico):** válido "siempre y cuando se asegure su **autenticidad, integridad y disponibilidad**".
- **Arts. 58-60:** archivo electrónico, expediente electrónico (con "autenticidad, integridad y disponibilidad") y sede electrónica.
- **Arts. 74-80:** recursos de reposición, apelación y queja; **art. 80:** "deberá proferirse la **decisión motivada** que resuelva el recurso".
- **Arts. 83-84:** silencio administrativo (negativo como regla general; positivo solo por ley expresa).

**Definición legal de "automatización" (Decreto 088 de 2022, art. 2.2.20.3 num. 1):** "capacidad de un sistema para ejecutar una serie de tareas… que originalmente son realizadas por seres humanos y pasan a ser ejecutadas de manera autónoma por una máquina…". Y "trámites… totalmente automatizados": "…sin requerir la intervención humana". El Anexo 1 de ese decreto incluye, entre las técnicas admisibles, **IA, RPA, DPA y automatización inteligente**.

### Bloque 6 — Salud, giro de recursos y registro de cuentas en la ADRES

| # | Nombre exacto | Número / año | Entidad emisora | Fecha / D.O. | URL verificada | Estado |
|---|---|---|---|---|---|---|
| 24 | *Por medio de la cual se regula el derecho fundamental a la salud* | **Ley Estatutaria 1751 de 2015** | Congreso | 16 feb 2015 / D.O. 49.427 | http://www.secretariasenado.gov.co/senado/basedoc/ley_1751_2015.html | **NORMA VIGENTE** |
| 25 | *Por la cual se expide el Plan Nacional de Desarrollo 2014-2018* — **arts. 66 y 67 crean la ADRES** | **Ley 1753 de 2015** | Congreso | 2015 | http://www.secretariasenado.gov.co/senado/basedoc/ley_1753_2015.html | **NORMA VIGENTE** (base legal de la ADRES) |
| 26 | Funciones de la ADRES (art. 9, num. 7 y 12) | **Decreto 1429 de 2016** | Presidencia | 2016 | Citado en el "Considerando" de la Resolución 0150344 de 2025 | VIGENTE (citado) |
| 27 | *Decreto Único Reglamentario del Sector Salud y Protección Social* — **art. 2.6.4.3.2.3, parágrafo** (adicionado por el **Decreto 2265 de 2017**): "Las IPS y proveedores podrán realizar ante la ADRES el procedimiento de registro de cuentas bancarias para el giro directo, **en los términos que esta defina**" | **Decreto 780 de 2016** | Presidencia (MinSalud) | 2016 | https://www.minsalud.gov.co/Normatividad_Nuevo/Decreto%200780%20de%202016.pdf | **NORMA VIGENTE** (texto del parágrafo citado vía Resolución 0150344/2025; ver sección (d)) |
| 28 | *Por la cual se expide el Plan Nacional de Desarrollo 2022-2026* — **art. 150**: la ADRES realiza el giro directo en nombre de las EPS y EOC | **Ley 2294 de 2023** | Congreso | 2023 | http://www.secretariasenado.gov.co/senado/basedoc/ley_2294_2023.html | **NORMA VIGENTE** |
| 29 | *Por la cual se adicionan y modifican algunos artículos de las Leyes 1122 de 2007 y 1438 de 2011* — fortalece la capacidad sancionatoria de la Supersalud y el **reintegro de recursos apropiados o reconocidos sin justa causa** | **Ley 1949 de 2019** | Congreso | 8 ene 2019 / D.O. 50.830 | http://www.secretariasenado.gov.co/senado/basedoc/ley_1949_2019.html | **NORMA VIGENTE** — pertinente en control de recursos, **no** regula cuentas bancarias |
| 30 | *Por medio de la cual se establecen los requisitos, términos y condiciones para el registro y/o modificación de las cuentas bancarias de beneficiarios de los recursos que administra la ADRES* | **Resolución 0150344 de 2025** | **ADRES** — Director General | **13 de noviembre de 2025** | https://www.adres.gov.co/VUD/Documents/Resolucion_0150344_del_13112025.pdf · alt. normograma: https://cancilleria.gov.co/normograma/compilacion/docs/resolucion_adres_150344_2025.htm | **NORMA VIGENTE (acto administrativo general). ES DE 2025, NO DE 2026** |
| 31 | *Por la cual se modifica la Resolución 0150344 de 2025* (uniones temporales y consorcios) | **Resolución 0171480 de 2026** | ADRES — Directora de Gestión de Recursos Financieros de Salud encargada de las funciones de la Dirección General (Carmen Rocío Rangel Quintero) | **26 ago 2026** / D.O. 53.607 de 28 ago 2026 | https://normograma.mintic.gov.co/mintic/compilacion/docs/resolucion_adres_171480_2026.htm | **NORMA VIGENTE** |
| 32 | Resolución **0063609 de 2025** (20 jun 2025) — régimen anterior de cuentas bancarias | Resolución 0063609 de 2025 | ADRES | 20 jun 2025 | **DEROGADA** por la Resolución 0150344 de 2025 (así lo dice su propio considerando) | DEROGADA |
| 33 | Resolución **42993 de 2019** — régimen antecesor de registro de cuentas | Resolución 42993 de 2019 | ADRES | 2019 | Citada en el considerando de la Resolución 0150344 de 2025 | Antecesora (no verificada por separado) |
| 34 | Resolución **82395 de 2024** — condiciones técnicas y operativas del giro directo de presupuestos máximos | Resolución 82395 de 2024 | ADRES | 2024 | Citada en la Resolución 0150344 de 2025 | VIGENTE (citada) |
| 35 | **Decreto 489 de 2024** — porcentajes y condiciones del giro directo de UPC y presupuestos máximos | Decreto 489 de 2024 | Presidencia / MinSalud | 16 abr 2024 | Citado en la Resolución 0150344 de 2025 | VIGENTE (citado) |
| 36 | SARLAFT sector salud: **art. 31 lit. b) de la Ley 2195 de 2022**; **art. 2.14.2 del Decreto 1068 de 2015** (reporte a la UIAF); **Circular Externa 20211700000005-5 de 2021** de la Supersalud | — | Congreso / Presidencia / Supersalud | 2022 / 2015 / 2021 | Citados en el considerando de la Resolución 0150344 de 2025 (base del DIES-FR01/FR02) | VIGENTE |
| 37 | Marco antitrámites: **art. 1 num. 2 de la Ley 962 de 2005** (mod. art. 39 del Decreto Ley 019 de 2012); **art. 3 del Decreto Ley 2106 de 2019**; **Resolución 455 de 2021 del DAFP** (concepto favorable Rad. 20255010264571 del 30 may 2025) | — | Congreso / Presidencia / DAFP | 2005 / 2012 / 2019 / 2021 | Citados en el considerando de la Resolución 0150344 de 2025 | VIGENTE |
| 38 | Página oficial del trámite | — | ADRES | — | https://www.adres.gov.co/tramites/clinicas-hospitales/registro-cuentas-bancarias | Fuente institucional |

**Artículos de la Resolución 0150344 de 2025 relevantes para el sistema de IA (texto verificado):**

- **Art. 2 (ámbito):** personas jurídicas **públicas**, privadas y mixtas y personas naturales beneficiarias de los recursos de la ADRES (compensación, prestaciones económicas, devolución de aportes, servicios y tecnologías no financiadas con UPC, reclamaciones, indemnizaciones, giros COVID, sentencias, etc.).
- **Art. 4 (plazo):** solicitudes en los **primeros 20 días calendario** de cada mes; **subsanación por única vez dentro de los 5 días** siguientes a la notificación; si no cumple → **rechazo**.
- **Art. 5 (causales de rechazo):** "la ADRES **podrá rechazar de manera motivada** el registro y/o modificación… si, como resultado de las validaciones realizadas por la entidad, hubiere lugar a ello".
- **Art. 8 (requisitos):** 10 numerales (existencia y representación legal ≤3 meses; composición accionaria ≤1 año; actos de creación y posesión para entidades públicas; personería jurídica para ESAL; RUT ≤3 meses; **certificación bancaria** de entidad vigilada por la SFC ≤3 meses; **DIES-FR02** obligatorio para personas jurídicas privadas/mixtas; **DIES-FR01** solo "cuando la ADRES lo considere pertinente" — discrecional).
- **Art. 8, parágrafo 2:** solo cuentas de ahorro/corriente en entidades vigiladas por la SFC; **prohibidas** cuentas en patrimonios autónomos, encargos fiduciarios o fondos de inversión colectiva.
- **Art. 9 (19 causales de rechazo).** Especialmente el **num. 8**: "Cuando producto de las **validaciones** que se hagan con la información disponible en las **bases de datos que administra la ADRES** o de las **verificaciones con terceros**, se identifiquen **inconsistencias e irregularidades**". Y el num. 2-3 (REPS y clase de prestador).
- **Art. 10-13 (giro directo):** beneficiarios, documentos exigidos y causales específicas de rechazo.
- **Art. 14 (depuración):** las IPS o proveedores que durante **un año** no sean beneficiarios del giro directo autorizado por EPS/EOC **serán excluidos** de la base de datos de registro de terceros.

### Bloque 7 — Archivo y gestión documental

| # | Nombre exacto | Número / año | Entidad emisora | Fecha / D.O. | URL verificada | Estado |
|---|---|---|---|---|---|---|
| 39 | *Por medio de la cual se dicta la Ley General de Archivos y se dictan otras disposiciones* | **Ley 594 de 2000** | Congreso | 14 jul 2000 / D.O. 44.093 de 20 jul 2000 | http://www.secretariasenado.gov.co/senado/basedoc/ley_0594_2000.html | **NORMA VIGENTE** |
| 40 | *Por el cual se establece el Acuerdo Único de la Función Archivística, se definen los criterios técnicos y jurídicos para su implementación en el Estado Colombiano* | **Acuerdo 001 de 2024** | Archivo General de la Nación — Consejo Directivo | **29 de febrero de 2024** | https://normativa.archivogeneral.gov.co/acuerdo-no-001-del-2024/ · PDF: https://normativa.archivogeneral.gov.co/wp-content/uploads/2024/04/2024-02_29_AcuerdoAGN-FIRMADO.pdf | **VIGENTE** ("ESTADO DE VIGENCIA: Vigente") |
| 41 | *Por el cual se reglamenta el procedimiento para… las Tablas de Retención Documental — TRD y Tablas de Valoración Documental — TVD* | **Acuerdo 004 de 2019** | Archivo General de la Nación | 30 abr 2019 | https://normativa.archivogeneral.gov.co/acuerdo-004-de-2019/ | **DEROGADO** por el Acuerdo 001 de 2024 |
| 42 | *Decreto Reglamentario Único del Sector Cultura* — arts. 2.8.2.1.9 y 2.8.2.2.x (Consejos Territoriales de Archivos, TRD/TVD) | **Decreto 1080 de 2015** | Presidencia | 26 may 2015 | https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=76833 | VIGENTE |
| 43 | Documento y expediente electrónico (arts. 55, 56, 58, 59 y 60 del CPACA) | Ley 1437 de 2011 | Congreso | 2011 (mod. Ley 2080 de 2021) | http://www.secretariasenado.gov.co/senado/basedoc/ley_1437_2011_pr001.html | VIGENTE |

---

## (b) Distinción: NORMA VIGENTE / POLÍTICA PÚBLICA / PROYECTO DE LEY

### 1. NORMAS JURÍDICAS VINCULANTES Y VIGENTES (obligan a la ADRES)

| Materia | Norma | Nivel |
|---|---|---|
| Protección de datos personales | **Ley Estatutaria 1581 de 2012** | Ley estatutaria (jerarquía reforzada) |
| Hábeas data financiero | **Ley Estatutaria 1266 de 2008** | Ley estatutaria |
| Reglamentación de datos | **Decreto 1377 de 2013**, compilado en **Decreto 1074 de 2015** (arts. 2.2.2.25.x) | Decreto reglamentario |
| Instrucción de la autoridad de control sobre IA | **Circular Externa 002 de 2024 SIC** | Acto administrativo de carácter general (instrucción) |
| Procedimiento administrativo, acto motivado, notificación, recursos | **Ley 1437 de 2011 (CPACA)**, mod. Ley 2080 de 2021 | Ley |
| Derecho de petición | **Ley 1755 de 2015** | Ley |
| Transparencia y acceso a la información | **Ley 1712 de 2014** | Ley |
| Digitalización y automatización de trámites | **Ley 2052 de 2020** + **Decreto 088 de 2022** (Decreto 1078 de 2015, Título 20) | Ley + decreto reglamentario |
| Giro de recursos y registro de cuentas | **Ley 1753 de 2015** (arts. 66-67), **Decreto 780 de 2016** (art. 2.6.4.3.2.3 par.), **Ley 2294 de 2023** (art. 150), **Decreto 489 de 2024** | Ley + decreto |
| Acto administrativo específico de la ADRES | **Resolución 0150344 de 2025**, modificada por la **Resolución 0171480 de 2026** | Acto administrativo general |
| SARLAFT / prevención LA-FT | **Ley 2195 de 2022** (art. 31 lit. b), **Decreto 1068 de 2015** (art. 2.14.2), **Circular Externa 20211700000005-5 Supersalud** | Ley + decreto + circular |
| Archivo y gestión documental | **Ley 594 de 2000**, **Acuerdo AGN 001 de 2024**, **Decreto 1080 de 2015** | Ley + acuerdo + decreto |

### 2. POLÍTICA PÚBLICA Y SOFT LAW (orientan, no son exigibles judicialmente como norma)

| Documento | Año | Naturaleza | ¿Vinculante? |
|---|---|---|---|
| **CONPES 3975** — Política Nacional para la Transformación Digital e IA | 2019 (8 nov) | Documento de política del CONPES | **NO** en sentido estricto (es hoja de ruta con acciones e indicadores) |
| **CONPES 4144** — Política Nacional de Inteligencia Artificial | **2025 (14 feb)** | Documento de política del CONPES; 6 ejes, 100+ acciones a 2030, $479.000 millones | **NO** en sentido estricto |
| **Marco Ético para la IA en Colombia** | **2021 (oct)** | Marco ético | **NO** |
| **Guía Ética para la Implementación, Desarrollo y Uso de Sistemas de IA en Entidades Públicas** | **2025 (31 dic)** | Guía / lineamiento | **NO** (pero es el estándar de referencia del Gobierno para entidades públicas) |
| Doctrina académica (p. ej. García Correa, 2025, UdeA) | 2025 | Doctrina | **NO** |

### 3. PROYECTO DE LEY EN TRÁMITE

| Proyecto | Estado | Órgano |
|---|---|---|
| **PL 043 de 2025 Senado / 324 de 2025 Cámara** | **ARCHIVADO** (20 jun 2026) por tránsito de legislatura | Congreso |
| **PL 025 de 2026 Cámara** | **EN TRÁMITE** — radicado 21 jul 2026, Gaceta 878/2026, ponencia para primer debate en Comisión Sexta | Congreso |

> **No existe una ley de inteligencia artificial en Colombia a la fecha de este informe.** Todo lo que se afirme sobre "obligaciones legales de IA" debe apoyarse en la Ley 1581 de 2012, la Circular 002 de 2024 de la SIC y el CPACA, no en una ley de IA.

---

## (c) Hallazgos concretos: qué obliga o restringe a un sistema de IA que decide sobre cuentas bancarias y recursos públicos

**1. El rechazo del registro de una cuenta bancaria es un acto administrativo que debe ser MOTIVADO; una IA no puede sustituirlo.**
El art. 5 de la Resolución 0150344 de 2025 exige rechazo "de manera motivada", y el art. 42 del CPACA ordena que la decisión "será motivada". Por tanto, un modelo que produzca un score o una etiqueta ("rechazado") **no puede ser la decisión**: puede ser el insumo de un acto administrativo motivado, firmado por servidor competente, notificado (CPACA arts. 66-69) y recurrible (arts. 74-80). Diseñar el sistema como "decisor automático" vicia de nulidad el acto por falta de motivación y por violación del debido proceso (CPACA art. 3 num. 1).

**2. La SIC NO puede multar a la ADRES: el riesgo real es disciplinario, de nulidad y patrimonial.**
El **parágrafo del art. 23 de la Ley 1581 de 2012** dispone que las sanciones (multas hasta 2.000 SMLMV, suspensión, cierre) **"sólo aplican para las personas de naturaleza privada"**; si la SIC advierte incumplimiento de una **autoridad pública**, remite la actuación a la **Procuraduría General de la Nación**. Pero la SIC **sí conserva** la potestad de "impartir instrucciones" (art. 21 lit. a y e), de modo que la **Circular 002 de 2024 es de cumplimiento exigible** y su inobservancia alimenta el riesgo disciplinario. Conclusión para el informe: el *compliance* de IA de la ADRES es, ante todo, disciplinario y de nulidad, no multatorio.

**3. La Circular 002 de 2024 impone un ESTUDIO DE IMPACTO DE PRIVACIDAD previo y documentado, más una ponderación de cuatro pasos.**
Un sistema que cruza REPS, RUT, certificados bancarios, composición accionaria, listas restrictivas y bases de datos propias de la ADRES trata datos personales (de representantes legales, profesionales independientes, beneficiarios personas naturales) y, por tanto, exige: (i) ponderación idoneidad/necesidad/razonabilidad/proporcionalidad; (ii) EIP documentado **antes** del diseño cuando el riesgo sea alto; (iii) evaluación y clasificación de riesgos; (iv) medidas auditables. El incumplimiento del EIP es el hallazgo más fácil de imputar en una investigación disciplinaria.

**4. Cuando se identifican "inconsistencias e irregularidades" la decisión es DISCRECIONAL y, por tanto, exige proporcionalidad y reglas objetivas predefinidas.**
El art. 9 num. 8 de la Resolución 0150344 de 2025 habilita el rechazo por validaciones e "inconsistencias e irregularidades" — concepto abierto. El art. 44 del CPACA exige que toda decisión discrecional sea "adecuada a los fines de la norma que la autoriza, y proporcional a los hechos que le sirven de causa". Sumado al art. 9 de la Circular 002 de 2024 ("accesible al público" ≠ "público"), esto obliga a: documentar el umbral, la fuente de cada dato, la regla de decisión y la posibilidad de contradicción. Un rechazo por un falso positivo de una base de terceros es, a la vez, violación del principio de veracidad (Ley 1581, art. 4 lit. d) y del debido proceso.

**5. La base de licitud de una entidad pública NO exime de los demás principios ni del deber de informar.**
El art. 10 lit. a) de la Ley 1581 de 2012 exime de **autorización** cuando la información es "requerida por una entidad pública o administrativa en ejercicio de sus funciones legales", y el lit. b) cuando es dato público. Pero eso **solo levanta la autorización**, no la ley: subsisten finalidad, veracidad, seguridad, transparencia, confidencialidad (art. 4) y el deber de informar al titular (art. 12). Además, si el sistema infiere datos de salud (cartera, glosas, siniestralidad, condición de paciente) se activa el régimen reforzado de **datos sensibles** (arts. 5 y 6), que exige autorización explícita salvo las excepciones taxativas.

**6. El derecho de acceso y rectificación es incompatible con una "caja negra": sin explicabilidad no hay hábeas data.**
Los arts. 8, 14 y 15 de la Ley 1581 de 2012 imponen consulta (10 días hábiles) y reclamo (15 días hábiles) con deber de responder de fondo. La Circular 002 de 2024 (num. VII y X) exige información "en cualquier momento y sin restricciones". La Guía Ética de 2025 añade, como lineamiento, "transparencia y explicabilidad", "mecanismos de supervisión, mejora continua y **apelación**" y "auditabilidad". Un modelo sin registro de variables, versión y umbral hace **imposible** responder un reclamo y, por tanto, incumple la ley.

**7. La automatización es válida para la GESTIÓN INTERNA, pero el acto sigue siendo humano y motivado; el estándar de política es "human-in-the-loop".**
El Decreto 088 de 2022 (Decreto 1078 de 2015, Título 20) autoriza y promueve la automatización "sin intervención humana" de la **gestión interna** de trámites, e incluye la IA entre las técnicas. Pero el CPACA no se desplaza: la decisión que pone fin a la actuación es un acto administrativo (art. 42), notificable (arts. 66-69) y recurrible (arts. 74-80). La **Guía Ética de 2025** (soft law) lo formula expresamente: "La decisión humana es central: la IA apoya la gestión pública, pero **no reemplaza la toma de decisiones humanas**". El diseño defendible es: IA para **prevalidar y priorizar**, decisión final humana, con trazas.

**8. Transparencia activa y archivo: el sistema debe producir prueba y ser publicable.**
La Ley 1712 de 2014 obliga a publicar procedimientos, requisitos y actos; la reserva es excepcional y taxativa (CPACA art. 24; Ley 1712 arts. 18-19), por lo que "el algoritmo es reservado" no es una excusa válida. Además, si el trámite es electrónico, el CPACA exige archivo y expediente electrónico con "autenticidad, integridad y disponibilidad" (arts. 57-59), y la entidad debe aplicar **TRD** conforme al **Acuerdo AGN 001 de 2024** (vigente; el Acuerdo 004 de 2019 está derogado). Sin expediente electrónico no hay defensa en un recurso ni en un control fiscal.

**9 (complementario). El registro de cuentas está funcionalmente atado al SARLAFT y a la UIAF.**
La Resolución 0150344 de 2025 fundamenta los formatos DIES-FR01/FR02 en la **Ley 2195 de 2022** (art. 31 lit. b) y en el **art. 2.14.2 del Decreto 1068 de 2015** (reporte a la UIAF), y exige certificados SARLAFT/SICOF de las EPS. Un sistema de prevalidación que produzca "señales de alerta" debe integrarse con el SARLAFT y con el reporte a la UIAF, y sus umbrales deben estar documentados: la propia resolución reconoce que el DIES-FR01 para personas naturales se pide "de manera discrecional… cuando se identifique una señal de alerta o un factor de riesgo".

---

## (d) Lo que NO pude verificar (declaración expresa)

1. **"Decreto 1414 de 2023" sobre datos personales o tratamiento por entidades públicas: NO EXISTE / NO VERIFICADO.** No encontré ninguna norma con ese número y esa materia en Función Pública, SUIN-Juriscol, SIC ni normogramas oficiales. La única referencia a un "Decreto 1414" que apareció en las búsquedas corresponde a un decreto de **reorientación de regalías para reconstrucción**, ajeno a datos personales. **No debe citarse.**
2. **"Resolución 0150344 de 2026" de la ADRES: NO EXISTE con ese año.** La resolución con ese número es la **0150344 del 13 de noviembre de 2025**. Sí existe una **Resolución 0171480 de 2026** (26 ago 2026) que la modifica. La premisa del encargo mezcla número y año.
3. **CONPES 4144 de 2022: NO EXISTE.** El CONPES 4144 es de **2025** (14 de febrero). En 2022 no hubo CONPES de IA.
4. **"Marco Ético de IA para Colombia (2024)": la fecha es incorrecta.** El Marco Ético es de **octubre de 2021**. El documento de **diciembre de 2025** es la *Guía Ética para la Implementación, Desarrollo y Uso de Sistemas de IA en Entidades Públicas*.
5. **"Estrategia Nacional de IA": no encontré documento oficial con ese nombre.** El equivalente es el CONPES 4144 de 2025. No verifiqué las bases del PND 2026-2030 en materia de IA.
6. **Decreto 1084 de 2015 como compilatorio de datos personales: es un error.** Verifiqué el título en Función Pública: es el *Decreto Único Reglamentario del Sector de Inclusión Social y Reconciliación*. El compilatorio de datos personales es el **Decreto 1074 de 2015** (Sector Comercio, Industria y Turismo).
7. **Texto consolidado del Decreto 780 de 2016 con las adiciones del Decreto 2265 de 2017.** El PDF oficial de MinSalud que abrí no contiene el art. 2.6.4.3.2.3 (parece ser el texto original de 2016, sin las adiciones posteriores). La cita del parágrafo la obtuve **del considerando de la Resolución 0150344 de 2025**, que lo transcribe; no abrí una versión consolidada y actualizada.
8. **Concepto o pronunciamiento del Consejo de Estado o de Función Pública específicamente sobre "actos administrativos automatizados": NO LO ENCONTRÉ.** Lo que existe y verifiqué es: (i) el marco legal (CPACA arts. 42, 44, 57-59, 80); (ii) la definición reglamentaria de automatización (Decreto 088 de 2022); (iii) el lineamiento de la Guía Ética 2025; y (iv) **doctrina académica** (García Correa, 2025, Universidad de Antioquia). **No hay, a la fecha, jurisprudencia de unificación ni concepto vinculante sobre el punto.** Cualquier afirmación en contrario sería inventada.
9. **Contenido literal del Marco Ético de 2021.** La URL responde HTTP 200, pero es un PDF escaneado del que no pude extraer texto; no cito frases textuales de ese documento.
10. **Estado del PL 025 de 2026 con posterioridad a septiembre de 2026.** Verifiqué la radicación (21 jul 2026), la publicación (Gaceta 878/2026) y la ponencia para primer debate (septiembre de 2026). **No verifiqué si ya fue votado en primer debate, aprobado, acumulado o archivado** a noviembre de 2026. Tampoco consulté el expediente en la Secretaría General del Senado.
11. **Normas citadas pero no abiertas directamente:** Decreto 4886 de 2011 y Decreto 092 de 2022 (funciones SIC), Decreto 2952 de 2010, Decreto 255 de 2022, Decreto 1429 de 2016 (funciones ADRES), Decreto 489 de 2024, Resolución ADRES 82395 de 2024, Resolución ADRES 42993 de 2019, Resolución 455 de 2021 del DAFP, Ley 2195 de 2022, Decreto 1068 de 2015 y Circular Externa 20211700000005-5 de la Supersalud. Todas aparecen **transcritas o citadas en fuentes oficiales que sí abrí** (Circular 002/2024 SIC y Resolución 0150344/2025), pero **no verifiqué sus textos originales**.
12. **Circular Externa 002 de 2026 de la SIC** (datos personales en procesos electorales): confirmé su existencia por fuentes secundarias y blogs jurídicos, **no abrí el texto oficial**. Se advierte para que no se confunda con la Circular 002 de 2024 sobre IA.
13. **Existencia de una "Guía" o "Circular" adicional de la SIC sobre tratamientos automatizados distinta de la Circular 002 de 2024:** no la encontré. La SIC sí tiene un **sandbox regulatorio** de privacidad desde el diseño (documento de 2021), pero no lo verifiqué en su versión vigente.

---

## Anexo A — Correcciones a las premisas del encargo

| Premisa del encargo | Verificación | Corrección |
|---|---|---|
| "CONPES 4144 de 2022 (Política Nacional de IA?)" | **FALSO en el año** | **CONPES 4144 de 2025**, *Política Nacional de Inteligencia Artificial*, aprobado el **14 de febrero de 2025** |
| "Decreto 1084 de 2015 compilatorio" (de datos personales) | **FALSO** | El compilatorio es el **Decreto 1074 de 2015** (Comercio, Industria y Turismo), arts. 2.2.2.25.x. El Decreto 1084 de 2015 es de **Inclusión Social y Reconciliación** |
| "Decreto 1414 de 2023" sobre datos personales | **NO VERIFICADO / INEXISTENTE** | No citarlo. No hay norma con ese número y materia |
| "Marco Ético de IA para Colombia (2024?)" | **FALSO en el año** | **Octubre de 2021**. La guía de 2025 es otro documento (DNP/Presidencia) |
| "Resolución 0150344 de 2026" de la ADRES | **FALSO en el año** | **Resolución 0150344 de 2025** (13 nov 2025). La de 2026 es la **0171480** (26 ago 2026), que la modifica |
| "¿Existe una Estrategia Nacional de IA?" | **NO con ese nombre** | El instrumento es el CONPES 4144 de 2025 |
| "Ley 1949?" (¿de giro de recursos?) | **EXISTE, pero otra materia** | **Ley 1949 de 2019**: fortalece la capacidad sancionatoria de la Supersalud y el reintegro de recursos apropiados sin justa causa. **No** regula cuentas bancarias ni giro directo |
| "Acuerdo AGN" (sin número) | **Hay que precisar cuál** | El vigente es el **Acuerdo AGN 001 de 2024**; el **Acuerdo 004 de 2019 está derogado** |

---

## Anexo B — Cómo citar cada pieza en el informe académico (sugerencia)

- Para el **régimen de datos**: Ley Estatutaria 1581 de 2012, arts. 4, 5, 6, 8, 10, 12, 14, 15, 17, 21 y 23 (parágrafo), y Decreto 1074 de 2015, arts. 2.2.2.25.x.
- Para la **IA y datos**: SIC, Circular Externa 002 de 2024, numerales I a X (citar por numeral, no por página).
- Para el **procedimiento**: Ley 1437 de 2011, arts. 3, 35, 42, 44, 57, 58, 59, 74 y 80.
- Para el **trámite concreto**: ADRES, Resolución 0150344 de 2025, arts. 2, 4, 5, 8 (par. 2), 9 (num. 8), 10-14; y Resolución 0171480 de 2026.
- Para la **política**: CONPES 4144 de 2025 (citar por eje estratégico) y Guía Ética 2025 (citar como *soft law*, aclarando que no es vinculante).
- Para el **proyecto de ley**: PL 025 de 2026 Cámara, Gaceta 878 de 2026, ponencia de primer debate (Comisión Sexta). Aclarar que **no es ley vigente**.
- Para el **archivo**: Ley 594 de 2000 y Acuerdo AGN 001 de 2024.

---

*Documento generado como insumo de investigación. Todas las URLs fueron verificadas el 15 de noviembre de 2026. Las citas de contenido corresponden al texto de las fuentes indicadas; cuando el dato proviene de una fuente secundaria oficial, se advierte en la sección (d).*
