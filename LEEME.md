# ACA 1 · Computación en la nube para sistemas inteligentes (ESP326, Grupo 22)

Corporación Unificada Nacional de Educación Superior — CUN
Escuela de Ingeniería · Especialización en Inteligencia Artificial

Esta rama (`aca1-computacion-nube`) contiene **solo** este proyecto, con el
proyecto en la raíz del repositorio. El repositorio completo, con los dos ACA 1
del equipo, está en la rama `main`.

**Problema:** la ADRES habilita las cuentas bancarias de prestadores de servicios
de salud verificando visualmente cuatro a cinco documentos heterogéneos. La
revisión no tiene criterio de orden y la entidad no tiene equipo de datos ni de
plataforma.

**Solución:** arquitectura en AWS de servicios administrados (PaaS y SaaS) que
extrae, cruce y ordena las radicaciones por riesgo. **USD 366,06 al mes**
(0,49 USD por hora de revisión liberada), con la excepción documentada de que
Amazon Textract no existe en `sa-east-1` y obliga a ejecutar el OCR en
`us-east-1`.

Integrantes: Anderson Javier Silva Fonseca · Heriberto Valencia Muñoz ·
Juan Diego Rubio Yasno · Lina María Bastidas Figueroa · Lizanyury Blanco Gaián.
Docente: Héctor Jaime Estrada Toledo. Periodo ESP35/II/2: apertura 07/12/2026,
cierre 27/12/2026.

## Contenido

| Archivo | Qué es |
|---|---|
| `ACA1_ComputacionNube_ADRES_AWS.docx` / `.pdf` | Informe de 11 páginas: portada + **8 de contenido** + referencias. 6 tablas, Figura 1, 15 referencias APA 7 |
| `FIGURA_1_arquitectura_ADRES_AWS.png` | Arquitectura de 8 componentes, editable desde `figura_1_arquitectura_aws.svg` |
| `Guion_Video_ACA1_ESP326.docx` / `.pdf` | Guion cronometrado de 5:00 (676 palabras a 135 ppm) con reparto de turnos entre los 5 integrantes |
| `build_aca_nube.py`, `generar_figura_arquitectura.py`, `apa_docx.py` | Código que regenera el documento y la figura |
| `investigacion/aws_servicios_precios.md` | Informe de investigación: 65 URL y 99 filas de precios, con su fuente |
| `investigacion/marco-normativo-IA-ADRES.md` | Marco normativo aplicable (Ley 1581 de 2012, Circular Externa 002 de 2024 de la SIC) |

## Regenerar el documento

```bash
python3 build_aca_nube.py          # requiere python-docx
soffice --headless --convert-to pdf --outdir . ACA1_ComputacionNube_ADRES_AWS.docx
```

## Pendiente antes de entregar

El documento tiene el marcador `[ENLACE DE YOUTUBE — PENDIENTE]` en el apartado
«Video de sustentación». Hay que pegarlo una vez publicado el video.

## Nota sobre el uso de la IA

Todo el material es de elaboración propia del equipo. Los datos son públicos y
las cifras del informe están verificadas contra la Price List API de Amazon Web
Services con fecha de publicación de diciembre de 2026. Los precios que se citan
son on-demand públicos, sin capa gratuita, sin descuentos y sin Savings Plans;
Textract se cotizó en `us-east-1` porque no existe en `sa-east-1`, y los precios
de Bedrock verificados en `sa-east-1` son idénticos.
