<script>
  import { onMount, tick } from 'svelte'
  import { fly, scale } from 'svelte/transition'
  import { cubicOut } from 'svelte/easing'
  import Contador from './lib/Contador.svelte'

  // Origen de la API. Vacío = mismo origen (el backend sirve el front).
  // Con VITE_API_URL = https://<backend> el front vive en otro servicio.
  const API_BASE = import.meta.env.VITE_API_URL ?? ''

  // ---------------------------------------------------------------------------
  // Metadatos de las variables: etiqueta visible, tipo y explicación.
  // ---------------------------------------------------------------------------
  const CAMPOS = [
    { clave: 'valor_items', etiqueta: 'Valor total de los productos', tipo: 'flotante',
      ayuda: 'Suma de los precios de los ítems de la orden, en reales.' },
    { clave: 'flete', etiqueta: 'Costo del flete', tipo: 'flotante',
      ayuda: 'Valor cobrado por el envío.' },
    { clave: 'peso_total', etiqueta: 'Peso total del pedido', tipo: 'entero',
      ayuda: 'Suma del peso de los productos, en gramos.' },
    { clave: 'volumen_total', etiqueta: 'Volumen total del pedido', tipo: 'flotante',
      ayuda: 'Suma del volumen de los productos, en cm³.' },
    { clave: 'n_items', etiqueta: 'Número de productos', tipo: 'entero',
      ayuda: 'Cantidad de líneas de producto en la orden.' },
    { clave: 'n_vendedores', etiqueta: 'Número de vendedores', tipo: 'entero',
      ayuda: 'Vendedores que participan en la orden.' },
    { clave: 'fotos_prom', etiqueta: 'Fotos por producto', tipo: 'entero',
      ayuda: 'Promedio de fotografías publicadas en las fichas de producto.' },
    { clave: 'distancia_km', etiqueta: 'Distancia vendedor-comprador', tipo: 'flotante',
      ayuda: 'Distancia en línea recta entre el estado del vendedor y el del comprador.' },
    { clave: 'dias_promesa', etiqueta: 'Días prometidos de entrega', tipo: 'flotante',
      ayuda: 'Días entre la compra y la fecha estimada por el vendedor. Es la variable de mayor peso.' },
    { clave: 'dias_aprobacion', etiqueta: 'Días hasta la aprobación del pago', tipo: 'flotante',
      ayuda: 'Días entre la compra y la aprobación del pago.' },
    { clave: 'payment_value', etiqueta: 'Valor del pago', tipo: 'flotante',
      ayuda: 'Monto efectivamente pagado por la orden.' },
    { clave: 'payment_installments', etiqueta: 'Número de cuotas', tipo: 'entero',
      ayuda: 'Cuotas en que se dividió el pago.' },
    { clave: 'hora', etiqueta: 'Hora de la compra', tipo: 'entero',
      ayuda: 'Hora local de creación del pedido (0 a 23).' },
    { clave: 'dia_semana', etiqueta: 'Día de la semana', tipo: 'entero',
      ayuda: '0 = lunes, 6 = domingo.' },
    { clave: 'mes', etiqueta: 'Mes de la compra', tipo: 'entero',
      ayuda: 'Mes de creación del pedido (1 a 12).' },
    { clave: 'retraso_hist_vendedor', etiqueta: 'Proporción histórica de retrasos del vendedor', tipo: 'flotante',
      ayuda: 'Fracción de órdenes previas del mismo vendedor que se entregaron con retraso.' },
    { clave: 'dias_preparacion_vendedor', etiqueta: 'Días medios de preparación del vendedor', tipo: 'flotante',
      ayuda: 'Promedio histórico de días entre la compra y la salida del pedido hacia el transportador.' },
    { clave: 'pedidos_vendedor_14d', etiqueta: 'Pedidos del vendedor en los últimos 14 días', tipo: 'entero',
      ayuda: 'Volumen reciente de pedidos del mismo vendedor en una ventana de 14 días.' },
    { clave: 'dias_al_viernes', etiqueta: 'Días hasta el viernes', tipo: 'entero',
      ayuda: 'Días que faltan para el viernes, cierre logístico de la semana.' }
  ]

  const CATEGORICAS = [
    { clave: 'product_category_name', etiqueta: 'Categoría del producto',
      ayuda: 'Categoría principal de la orden: la del producto de mayor precio.' },
    { clave: 'payment_type', etiqueta: 'Medio de pago', ayuda: 'Medio de pago del pedido principal.' },
    { clave: 'customer_state', etiqueta: 'Estado del comprador',
      ayuda: 'Estado de Brasil donde se encuentra el comprador.' },
    { clave: 'seller_state', etiqueta: 'Estado del vendedor',
      ayuda: 'Estado de Brasil donde se encuentra el vendedor.' }
  ]

  // Descripción de cada modelo, para la tarjeta de opción.
  const DESCRIPCION_MODELO = {
    'Regresión logística': 'Línea base interpretable: los coeficientes dicen qué empuja el retraso.',
    'Bosque aleatorio': 'Ensamble que capta no linealidades e interacciones. Es el recomendado.',
    'Red neuronal (MLP)': 'Referencia para contrastar si la red aporta sobre el ensamble.'
  }

  const TRAD_CATEGORIA = {
    cama_mesa_banho: 'Muebles, camas y baño', beleza_saude: 'Belleza y salud',
    esporte_lazer: 'Deporte y ocio', informatica_acessorios: 'Informática y accesorios',
    moveis_decoracao: 'Muebles y decoración', utilidades_domesticas: 'Artículos para el hogar',
    relogios_presentes: 'Relojes y regalos', telefonia: 'Telefonía', automotivo: 'Automotriz',
    brinquedos: 'Juguetes', cool_stuff: 'Nicho cool_stuff', ferramentas_jardim: 'Herramientas de jardín',
    outras_categorias: 'Otras categorías'
  }
  const TRAD_PAGO = {
    credit_card: 'Tarjeta de crédito', debit_card: 'Tarjeta de débito',
    boleto: 'Boleto bancario', voucher: 'Voucher', not_defined: 'Medio de pago no definido'
  }
  const TRAD_ESTADO = {
    AC: 'Acre', AL: 'Alagoas', AM: 'Amazonas', AP: 'Amapá', BA: 'Bahía', CE: 'Ceará',
    DF: 'Distrito Federal', ES: 'Espírito Santo', GO: 'Goiás', MA: 'Maranhão',
    MG: 'Minas Gerais', MS: 'Mato Grosso do Sul', MT: 'Mato Grosso', PA: 'Pará',
    PB: 'Paraíba', PE: 'Pernambuco', PI: 'Piauí', PR: 'Paraná', RJ: 'Río de Janeiro',
    RN: 'Rio Grande do Norte', RO: 'Rondônia', RR: 'Roraima', RS: 'Río Grande do Sul',
    SC: 'Santa Catarina', SE: 'Sergipe', SP: 'São Paulo', TO: 'Tocantins'
  }

  const PESTANAS = [
    { id: 'desempeno', titulo: 'Desempeño comparativo' },
    { id: 'curvas', titulo: 'Curva ROC y precisión-recall' },
    { id: 'explicabilidad', titulo: 'Explicabilidad' },
    { id: 'contexto', titulo: 'Contexto y ganancia' }
  ]

  // ---------------------------------------------------------------------------
  // Clases compartidas (Tailwind CSS v4)
  // ---------------------------------------------------------------------------
  const TARJETA =
    'rounded-2xl border border-slate-200/90 bg-white/95 shadow-sm shadow-slate-900/[0.04] ' +
    'backdrop-blur-sm dark:border-slate-800 dark:bg-slate-900/85 dark:shadow-black/20'

  const ETIQUETA_GRUPO =
    'mb-4 border-b border-slate-200 pb-2 text-[11px] font-bold uppercase tracking-[0.12em] ' +
    'text-marca-600 dark:border-slate-800 dark:text-sky-300'

  const SUBTITULO =
    'mb-3 mt-6 text-[11px] font-bold uppercase tracking-[0.12em] text-marca-600 dark:text-sky-300'

  const NOTA_INTRO = 'mb-4 text-[13px] leading-relaxed text-slate-600 dark:text-slate-300'

  const TH_NUM = 'px-4 py-2.5 text-right font-semibold'
  const TD_NUM = 'px-4 py-2.5 text-right tabular-nums'

  const INSIGNIA_NIVEL = {
    ok: 'bg-emerald-50 text-emerald-700 ring-emerald-600/20 dark:bg-emerald-500/10 dark:text-emerald-300 dark:ring-emerald-400/25',
    alerta: 'bg-amber-50 text-amber-800 ring-amber-600/20 dark:bg-amber-500/10 dark:text-amber-300 dark:ring-amber-400/25',
    peligro: 'bg-rose-50 text-rose-700 ring-rose-600/20 dark:bg-rose-500/10 dark:text-rose-300 dark:ring-rose-400/25'
  }

  const BARRA_NIVEL = {
    ok: 'bg-emerald-500',
    alerta: 'bg-amber-500',
    peligro: 'bg-rose-500'
  }

  const RELLENO_NIVEL = {
    ok: 'from-emerald-400 to-emerald-500',
    alerta: 'from-amber-400 to-amber-500',
    peligro: 'from-rose-400 to-rose-500'
  }

  const COLOR_VALOR = {
    ok: 'text-emerald-700 dark:text-emerald-300',
    alerta: 'text-amber-700 dark:text-amber-300',
    peligro: 'text-rose-700 dark:text-rose-300'
  }

  // Si el sistema pide menos movimiento, las transiciones duran 0 y las
  // animaciones CSS quedan apagadas por la regla de app.css.
  const movimientoReducido = typeof window !== 'undefined' &&
    window.matchMedia('(prefers-reduced-motion: reduce)').matches
  const duracionTransicion = (ms) => (movimientoReducido ? 0 : ms)

  // ---------------------------------------------------------------------------
  // Estado
  // ---------------------------------------------------------------------------
  let meta = $state(null)
  let cargando = $state(true)
  let error = $state(null)
  let modelo = $state('Bosque aleatorio')
  let valores = $state({})
  let categorias = $state({})
  let resultado = $state(null)
  let calculando = $state(false)
  let pestana = $state('desempeno')
  let tema = $state('claro')

  const umbral = $derived(meta ? meta.modelos[modelo].umbral_operativo : 0)
  const baseRate = $derived(meta ? meta.base_rate : 0)
  const prediccionActual = $derived(
    resultado ? resultado.predicciones.find((p) => p.modelo === modelo) : null
  )
  const nivelActual = $derived(
    prediccionActual ? nivelDeRiesgo(prediccionActual.probabilidad) : null
  )

  function nivelDeRiesgo(probabilidad) {
    if (probabilidad < baseRate) return { clave: 'ok', texto: 'Bajo', icono: '🟢' }
    if (probabilidad <= 0.25) return { clave: 'alerta', texto: 'Moderado', icono: '🟡' }
    return { clave: 'peligro', texto: 'Alto', icono: '🔴' }
  }

  onMount(async () => {
    // Tema: preferencia guardada, o la del sistema si no hay ninguna.
    const guardado = localStorage.getItem('aca1-tema')
    const preferido = window.matchMedia('(prefers-color-scheme: dark)').matches ? 'oscuro' : 'claro'
    tema = guardado || preferido
    aplicarTema()

    try {
      const respuesta = await fetch(`${API_BASE}/api/meta`)
      if (!respuesta.ok) throw new Error('La API no respondió con los metadatos del proyecto.')
      meta = await respuesta.json()
      // Valores por defecto: la mediana observada en el corpus.
      for (const campo of CAMPOS) {
        const rango = meta.rangos[campo.clave]
        valores[campo.clave] = campo.tipo === 'entero'
          ? Math.round(rango.mediana) : Number(rango.mediana.toFixed(2))
      }
      valores.es_quinta = 0
      for (const campo of CATEGORICAS) {
        const disponibles = meta.rangos.categorias_disponibles[campo.clave]
        categorias[campo.clave] = disponibles[0]
      }
    } catch (e) {
      error = e.message
    } finally {
      cargando = false
    }
  })

  function aplicarTema() {
    document.documentElement.setAttribute('data-theme', tema)
    localStorage.setItem('aca1-tema', tema)
  }

  function alternarTema() {
    tema = tema === 'claro' ? 'oscuro' : 'claro'
    aplicarTema()
  }

  async function calcular() {
    calculando = true
    error = null
    try {
      const respuesta = await fetch(`${API_BASE}/api/predict`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ ...valores, ...categorias })
      })
      if (!respuesta.ok) throw new Error('La API no pudo calcular la predicción.')
      resultado = await respuesta.json()
      await tick()
      document.getElementById('resultado')?.scrollIntoView({
        block: 'start',
        behavior: movimientoReducido ? 'instant' : 'smooth'
      })
    } catch (e) {
      error = e.message
    } finally {
      calculando = false
    }
  }

  function etiquetaCategoria(clave, valor) {
    if (clave === 'product_category_name') return `${valor} · ${TRAD_CATEGORIA[valor] ?? valor}`
    if (clave === 'payment_type') return `${valor} · ${TRAD_PAGO[valor] ?? valor}`
    return `${valor} · ${TRAD_ESTADO[valor] ?? valor}`
  }

  // Porcentaje de relleno del deslizador, para pintar la pista.
  function relleno(clave) {
    const rango = meta?.rangos?.[clave]
    if (!rango) return '50%'
    const v = Number(valores[clave])
    const pct = ((v - rango.min) / (rango.max - rango.min)) * 100
    return `${Math.max(0, Math.min(100, pct))}%`
  }

  function paso(clave, campo) {
    const rango = meta.rangos[clave]
    return campo.tipo === 'entero' ? 1 : (rango.max - rango.min) / 200
  }

  function valorMostrado(clave, campo) {
    const v = Number(valores[clave])
    return campo.tipo === 'entero' ? String(Math.round(v)) : v.toFixed(2)
  }

  // Decimales con que se muestran los extremos de la pista.
  function decimalesPista(campo) {
    if (campo.tipo === 'entero') return 0
    return campo.clave === 'retraso_hist_vendedor' || campo.clave === 'dias_preparacion_vendedor'
      ? 2 : 1
  }

  function pct(valor) { return `${(valor * 100).toFixed(1)} %` }
  function pct0(valor) { return `${(valor * 100).toFixed(2)} %` }
  function num(valor, d = 4) { return Number(valor).toFixed(d) }
</script>

<!-- ===================== SNIPPETS DE FORMULARIO ===================== -->
{#snippet deslizador(campo)}
  <div class="space-y-1.5">
    <div class="flex items-baseline justify-between gap-2">
      <label for={campo.clave} class="text-[13px] font-semibold text-slate-800 dark:text-slate-100">
        {campo.etiqueta}
      </label>
      <span class="shrink-0 text-[13px] font-bold tabular-nums text-marca-600 dark:text-sky-300">
        {valorMostrado(campo.clave, campo)}
      </span>
    </div>
    <input
      id={campo.clave}
      class="slider"
      type="range"
      min={meta.rangos[campo.clave].min}
      max={meta.rangos[campo.clave].max}
      step={paso(campo.clave, campo)}
      style={`--pct: ${relleno(campo.clave)}`}
      bind:value={valores[campo.clave]}
    />
    <div class="flex justify-between text-[11px] tabular-nums text-slate-400 dark:text-slate-500">
      <span>{num(meta.rangos[campo.clave].min, decimalesPista(campo))}</span>
      <span>{num(meta.rangos[campo.clave].max, decimalesPista(campo))}</span>
    </div>
    <p class="text-[11.5px] leading-snug text-slate-500 dark:text-slate-400">{campo.ayuda}</p>
  </div>
{/snippet}

{#snippet seleccionCategoria(campo)}
  <div class="space-y-1.5">
    <label for={campo.clave} class="block text-[13px] font-semibold text-slate-800 dark:text-slate-100">
      {campo.etiqueta}
    </label>
    <select
      id={campo.clave}
      class="w-full rounded-lg border border-slate-300 bg-white px-3 py-2 text-[13px] text-slate-800 shadow-sm transition hover:border-marca-400 focus:border-marca-500 focus:outline-none focus:ring-2 focus:ring-marca-400/40 dark:border-slate-600 dark:bg-slate-800 dark:text-slate-100 dark:hover:border-sky-400"
      bind:value={categorias[campo.clave]}
    >
      {#each meta.rangos.categorias_disponibles[campo.clave] as opcion}
        <option value={opcion}>{etiquetaCategoria(campo.clave, opcion)}</option>
      {/each}
    </select>
    <p class="text-[11.5px] leading-snug text-slate-500 dark:text-slate-400">{campo.ayuda}</p>
  </div>
{/snippet}

<div class="relative isolate flex min-h-screen flex-col">
  <!-- Fondo ambiental (decorativo, animación lenta y desactivada con reduced-motion) -->
  <div class="pointer-events-none fixed inset-0 -z-10 overflow-hidden" aria-hidden="true">
    <div class="absolute -top-40 right-[-8%] h-[30rem] w-[30rem] rounded-full bg-sky-300/30 blur-3xl motion-safe:animate-[flotar_20s_ease-in-out_infinite] dark:bg-sky-500/15"></div>
    <div class="absolute -left-40 top-[28rem] h-[26rem] w-[26rem] rounded-full bg-indigo-300/25 blur-3xl motion-safe:animate-[flotar_26s_ease-in-out_infinite_reverse] dark:bg-indigo-500/10"></div>
  </div>

  <!-- ================= ENCABEZADO ================= -->
  <header class="z-30 border-b border-slate-200/80 bg-white/80 shadow-sm shadow-slate-900/[0.03] backdrop-blur-md sm:sticky sm:top-0 dark:border-slate-800 dark:bg-slate-950/80">
    <div class="h-0.5 w-full bg-gradient-to-r from-marca-700 via-sky-400 to-indigo-400 dark:from-sky-500 dark:via-indigo-400 dark:to-fuchsia-400"></div>
    <div class="mx-auto w-full max-w-[1500px] px-4 py-3 sm:px-6 lg:px-8">
      <div class="flex items-start gap-3">
        <div class="mt-0.5 grid h-10 w-10 shrink-0 place-items-center rounded-xl bg-gradient-to-br from-marca-800 to-marca-500 text-lg text-white shadow-md shadow-marca-900/20 transition-transform duration-500 hover:-rotate-6 hover:scale-105 sm:h-11 sm:w-11 sm:text-xl" aria-hidden="true">🚚</div>
        <div class="min-w-0 flex-1">
          <div class="flex items-start justify-between gap-3">
            <h1 class="text-[17px] font-extrabold leading-snug tracking-tight text-marca-900 sm:text-xl dark:text-slate-50">
              Riesgo de entrega tardía en comercio electrónico
            </h1>
            <button
              class="grid h-9 w-9 shrink-0 place-items-center rounded-xl border border-slate-200 bg-white text-slate-600 shadow-sm transition-all duration-300 hover:rotate-6 hover:border-marca-300 hover:bg-marca-50 hover:text-marca-700 active:scale-90 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-marca-400 sm:h-10 sm:w-10 dark:border-slate-700 dark:bg-slate-900 dark:text-slate-300 dark:hover:border-sky-500 dark:hover:bg-slate-800 dark:hover:text-sky-300"
              onclick={alternarTema}
              aria-label={tema === 'claro' ? 'Activar tema oscuro' : 'Activar tema claro'}
              title={tema === 'claro' ? 'Activar tema oscuro' : 'Activar tema claro'}
            >
              {#if tema === 'claro'}
                <span in:scale={{ start: 0.4, duration: duracionTransicion(240), opacity: 0 }} class="grid place-items-center">
                  <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" class="h-5 w-5" aria-hidden="true">
                    <path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z" />
                  </svg>
                </span>
              {:else}
                <span in:scale={{ start: 0.4, duration: duracionTransicion(240), opacity: 0 }} class="grid place-items-center">
                  <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" class="h-5 w-5" aria-hidden="true">
                    <circle cx="12" cy="12" r="4" />
                    <path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M4.93 19.07l1.41-1.41M17.66 6.34l1.41-1.41" />
                  </svg>
                </span>
              {/if}
            </button>
          </div>
          <p class="mt-0.5 hidden max-w-5xl text-[12.5px] leading-relaxed text-slate-600 sm:block dark:text-slate-300">
            ACA 1 · Aprendizaje Automático y Redes Neuronales · Comparación de tres modelos
            (regresión logística, bosque aleatorio y red neuronal multicapa) sobre el dataset
            público Brazilian E-Commerce de Olist. Interfaz Svelte 5 con Tailwind CSS sobre la API
            de inferencia en Python.
          </p>
          <p class="mt-1 text-[10.5px] font-semibold uppercase tracking-[0.08em] text-amber-600 sm:text-[11px] dark:text-amber-300">
            CUN · Especialización en Inteligencia Artificial · Docente: Hamilton Rivera Flor
          </p>
        </div>
      </div>
    </div>
  </header>

  <!-- ================= CUERPO ================= -->
  <div class="mx-auto grid w-full max-w-[1500px] flex-1 grid-cols-1 gap-6 px-4 py-6 sm:px-6 lg:px-8 xl:grid-cols-[320px_minmax(0,1fr)]">
    <!-- ---------- LATERAL ---------- -->
    <aside class="min-w-0" aria-label="Configuración del modelo">
      <section class={`${TARJETA} aparecer p-5 transition-shadow duration-300 hover:shadow-md xl:sticky xl:top-[8.75rem] xl:max-h-[calc(100vh-9.75rem)] xl:overflow-y-auto xl:overscroll-contain`}>
        <h2 class="mb-4 flex items-center gap-2.5 text-[15px] font-bold text-marca-900 dark:text-slate-50">
          <span class="grid h-7 w-7 place-items-center rounded-lg bg-marca-50 text-sm dark:bg-marca-900/60" aria-hidden="true">🤖</span>
          Modelo en operación
        </h2>

        {#if meta}
          <div class="space-y-2" role="radiogroup" aria-label="Seleccione el modelo que responde la predicción">
            {#each Object.keys(meta.modelos) as nombre}
              <label class="group relative flex cursor-pointer items-start gap-3 rounded-xl border border-slate-200 bg-slate-50/70 p-3.5 pl-4 transition-all duration-200 hover:-translate-y-0.5 hover:border-marca-300 hover:bg-marca-50/60 active:translate-y-px has-[:checked]:border-marca-500 has-[:checked]:bg-marca-50 has-[:checked]:shadow-[inset_3px_0_0_var(--color-marca-600)] focus-within:ring-2 focus-within:ring-marca-400/60 dark:border-slate-700 dark:bg-slate-800/50 dark:hover:border-sky-500/70 dark:hover:bg-slate-800 dark:has-[:checked]:border-sky-400 dark:has-[:checked]:bg-marca-900/40 dark:has-[:checked]:shadow-[inset_3px_0_0_var(--color-sky-400)]">
                <input
                  type="radio"
                  name="modelo"
                  value={nombre}
                  bind:group={modelo}
                  class="mt-0.5 h-4 w-4 shrink-0 accent-marca-600 dark:accent-sky-400"
                />
                <span class="min-w-0 flex-1">
                  <span class="flex flex-wrap items-baseline gap-2 text-[14px] font-semibold leading-snug text-slate-800 dark:text-slate-100">
                    <span class="min-w-0">{nombre}</span>
                    {#if nombre === 'Bosque aleatorio'}
                      <span class="shrink-0 rounded-full bg-emerald-50 px-2 py-0.5 text-[10px] font-bold uppercase tracking-wider text-emerald-700 ring-1 ring-inset ring-emerald-600/20 dark:bg-emerald-500/10 dark:text-emerald-300 dark:ring-emerald-400/25">
                        Recomendado
                      </span>
                    {/if}
                  </span>
                  <span class="mt-1 block text-[12.5px] leading-snug text-slate-500 dark:text-slate-400">
                    {DESCRIPCION_MODELO[nombre]}
                  </span>
                </span>
              </label>
            {/each}
          </div>

          <div class="mt-4 divide-y divide-dashed divide-slate-200 text-[13px] dark:divide-slate-700/80">
            <div class="flex items-baseline justify-between gap-3 py-2 text-slate-600 dark:text-slate-300">
              <span>Umbral operativo</span>
              <span class="font-bold tabular-nums text-marca-800 dark:text-sky-200">{num(umbral, 2)}</span>
            </div>
            <div class="flex items-baseline justify-between gap-3 py-2 text-slate-600 dark:text-slate-300">
              <span>Tasa base del fenómeno</span>
              <span class="font-bold tabular-nums text-marca-800 dark:text-sky-200">{pct0(baseRate)}</span>
            </div>
            <div class="flex items-baseline justify-between gap-3 py-2 text-slate-600 dark:text-slate-300">
              <span>Órdenes del corpus</span>
              <span class="font-bold tabular-nums text-marca-800 dark:text-sky-200">{meta.n_observaciones.toLocaleString('es-CO')}</span>
            </div>
            <div class="flex items-baseline justify-between gap-3 py-2 text-slate-600 dark:text-slate-300">
              <span>Partición de prueba</span>
              <span class="font-bold tabular-nums text-marca-800 dark:text-sky-200">{meta.n_test.toLocaleString('es-CO')}</span>
            </div>
          </div>

          <div class="mt-4 rounded-xl border border-slate-200 bg-slate-50 p-3.5 text-[12.5px] leading-relaxed text-slate-600 dark:border-slate-700 dark:bg-slate-800/50 dark:text-slate-300">
            <b class="text-slate-800 dark:text-slate-100">Qué significa el resultado</b>
            <ul class="mt-1.5 list-disc space-y-1 pl-4">
              <li>Probabilidad <b class="font-semibold text-slate-800 dark:text-slate-100">&lt; {pct(baseRate)}</b>: por debajo de lo que ocurre sin modelo.</li>
              <li>Entre <b class="font-semibold text-slate-800 dark:text-slate-100">{pct(baseRate)} y 25 %</b>: riesgo moderado, conviene revisar.</li>
              <li><b class="font-semibold text-slate-800 dark:text-slate-100">&gt; 25 %</b>: riesgo alto, la orden debería tomar la revisión profunda.</li>
            </ul>
          </div>

          <p class="mt-4 border-t border-slate-200 pt-3 text-xs leading-relaxed text-slate-500 dark:border-slate-800 dark:text-slate-400">
            Modelos reentrenados con el 100 % del corpus para el despliegue. Las métricas
            publicadas provienen de la partición 80/20 con umbral calibrado por validación
            cruzada fuera de muestra.
          </p>
        {:else}
          <div class="space-y-2.5">
            <div class="esqueleto h-[68px]"></div>
            <div class="esqueleto h-[68px]"></div>
            <div class="esqueleto h-16"></div>
          </div>
        {/if}
      </section>
    </aside>

    <!-- ---------- CONTENIDO ---------- -->
    <main class="flex min-w-0 flex-col gap-6">
      <!-- ===== 1. FORMULARIO ===== -->
      <section class={`${TARJETA} aparecer p-5 transition-shadow duration-300 hover:shadow-md sm:p-6`} style="animation-delay: 70ms">
        <div class="mb-5 flex flex-wrap items-start gap-3 border-b border-slate-200 pb-4 dark:border-slate-800">
          <div class="flex items-center gap-3">
            <span class="grid h-9 w-9 shrink-0 place-items-center rounded-xl bg-gradient-to-br from-marca-700 to-marca-500 text-sm font-bold text-white shadow-sm shadow-marca-700/20 dark:from-sky-400 dark:to-sky-300 dark:text-slate-950">1</span>
            <h2 class="text-lg font-bold tracking-tight text-marca-900 dark:text-slate-50">Datos de la orden</h2>
          </div>
          <span class="ml-auto self-center rounded-full border border-slate-200 bg-slate-50 px-3 py-1 text-[11px] font-semibold uppercase tracking-wider text-slate-500 dark:border-slate-700 dark:bg-slate-800/70 dark:text-slate-300">
            20 variables · 4 categóricas
          </span>
        </div>

        {#if cargando}
          <div class="grid gap-4 md:grid-cols-2 2xl:grid-cols-4">
            {#each Array(12) as _}
              <div class="esqueleto h-16"></div>
            {/each}
          </div>
        {:else if !meta}
          <div class="flex items-start gap-3 rounded-xl border border-rose-300 bg-rose-50 p-4 text-[13px] leading-relaxed text-rose-800 dark:border-rose-500/30 dark:bg-rose-500/10 dark:text-rose-200" role="alert">
            <span class="text-base leading-none" aria-hidden="true">⚠️</span>
            <span>No fue posible cargar los metadatos del proyecto. Verifique que la API de
              inferencia esté ejecutándose en <code class="rounded bg-rose-100 px-1 py-0.5 font-mono text-[12px] dark:bg-rose-500/20">127.0.0.1:8000</code>.</span>
          </div>
        {:else}
          <p class={NOTA_INTRO}>
            Los valores por defecto corresponden a la mediana de la distribución observada en el
            corpus. Ajuste los controles para describir la orden que quiere evaluar.
          </p>

          <div class="grid gap-x-8 gap-y-8 md:grid-cols-2 2xl:grid-cols-4">
            <!-- Columna 1: operación y logística -->
            <div>
              <h3 class={ETIQUETA_GRUPO}>Operación y logística</h3>
              <div class="space-y-5">
                {#each CAMPOS.slice(0, 8) as campo}
                  {@render deslizador(campo)}
                {/each}
              </div>
            </div>

            <!-- Columna 2: plazos, pago y calendario -->
            <div>
              <h3 class={ETIQUETA_GRUPO}>Plazos y pago</h3>
              <div class="space-y-5">
                {#each CAMPOS.slice(8, 12) as campo}
                  {@render deslizador(campo)}
                {/each}
              </div>
              <h3 class={`${ETIQUETA_GRUPO} mt-8`}>Calendario</h3>
              <div class="space-y-5">
                {#each CAMPOS.slice(12, 15) as campo}
                  {@render deslizador(campo)}
                {/each}
              </div>
            </div>

            <!-- Columna 3: historial del vendedor y quincena -->
            <div>
              <h3 class={ETIQUETA_GRUPO}>Historial del vendedor</h3>
              <div class="space-y-5">
                {#each CAMPOS.slice(15, 18) as campo}
                  {@render deslizador(campo)}
                {/each}
              </div>

              <h3 class={`${ETIQUETA_GRUPO} mt-8`}>Quincena</h3>
              <div class="space-y-5">
                <div class="space-y-1.5">
                  <label for="es_quinta" class="block text-[13px] font-semibold text-slate-800 dark:text-slate-100">
                    Semana de quincena
                  </label>
                  <select
                    id="es_quinta"
                    class="w-full rounded-lg border border-slate-300 bg-white px-3 py-2 text-[13px] text-slate-800 shadow-sm transition hover:border-marca-400 focus:border-marca-500 focus:outline-none focus:ring-2 focus:ring-marca-400/40 dark:border-slate-600 dark:bg-slate-800 dark:text-slate-100 dark:hover:border-sky-400"
                    bind:value={valores.es_quinta}
                  >
                    <option value={0}>No</option>
                    <option value={1}>Sí (semanas 13 a 15 del calendario ISO)</option>
                  </select>
                  <p class="text-[11.5px] leading-snug text-slate-500 dark:text-slate-400">
                    En Brasil la quincena salarial concentra la demanda de las dos últimas semanas
                    del mes.
                  </p>
                </div>

                {@render deslizador(CAMPOS[18])}
              </div>
            </div>

            <!-- Columna 4: geografía y producto -->
            <div>
              <h3 class={ETIQUETA_GRUPO}>Geografía y producto</h3>
              <div class="space-y-5">
                {#each CATEGORICAS as campo}
                  {@render seleccionCategoria(campo)}
                {/each}
              </div>
            </div>
          </div>

          <div class="mt-6 flex flex-wrap gap-3 border-t border-slate-200 pt-5 dark:border-slate-800">
            <button
              class="group inline-flex min-h-11 items-center justify-center gap-2 rounded-xl bg-gradient-to-br from-marca-700 to-marca-600 px-6 text-sm font-semibold text-white shadow-md shadow-marca-900/25 transition-all duration-200 hover:-translate-y-0.5 hover:from-marca-600 hover:to-marca-500 hover:shadow-lg hover:shadow-marca-700/30 active:translate-y-0 active:scale-[0.98] focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-marca-400 focus-visible:ring-offset-2 disabled:cursor-progress disabled:opacity-60 disabled:hover:translate-y-0 disabled:hover:shadow-md dark:bg-gradient-to-br dark:from-sky-400 dark:to-sky-300 dark:text-slate-950 dark:hover:from-sky-300 dark:hover:to-sky-200 dark:focus-visible:ring-offset-slate-950"
              onclick={calcular}
              disabled={calculando}
            >
              {#if calculando}
                <span class="h-4 w-4 animate-spin rounded-full border-2 border-current border-t-transparent" aria-hidden="true"></span> Calculando…
              {:else}
                <span class="transition-transform duration-300 group-hover:scale-110" aria-hidden="true">🎯</span> Calcular riesgo de retraso
              {/if}
            </button>
            <button
              class="inline-flex min-h-11 items-center justify-center rounded-xl border border-slate-300 bg-white px-5 text-sm font-semibold text-slate-600 transition-all duration-200 hover:-translate-y-0.5 hover:border-marca-400 hover:text-marca-700 active:translate-y-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-marca-400 disabled:cursor-not-allowed disabled:opacity-45 disabled:hover:translate-y-0 dark:border-slate-700 dark:bg-slate-900 dark:text-slate-300 dark:hover:border-sky-500 dark:hover:text-sky-300"
              onclick={() => { resultado = null; error = null }}
              disabled={!resultado && !error}
            >
              Limpiar resultado
            </button>
          </div>
        {/if}
      </section>

      <!-- ===== 2. RESULTADO ===== -->
      {#if error && !cargando}
        <div class="flex items-start gap-3 rounded-xl border border-rose-300 bg-rose-50 p-4 text-[13px] leading-relaxed text-rose-800 dark:border-rose-500/30 dark:bg-rose-500/10 dark:text-rose-200" role="alert">
          <span class="text-base leading-none" aria-hidden="true">⚠️</span>
          <span><b class="font-semibold">Error:</b> {error}</span>
        </div>
      {/if}

      {#if resultado && prediccionActual && nivelActual}
        {#key resultado}
          <section
            id="resultado"
            in:fly={{ y: 18, duration: duracionTransicion(380), easing: cubicOut }}
            class={`${TARJETA} scroll-mt-4 p-5 transition-shadow duration-300 hover:shadow-md sm:scroll-mt-36 sm:p-6`}
          >
          <div class="mb-5 flex flex-wrap items-start gap-3 border-b border-slate-200 pb-4 dark:border-slate-800">
            <div class="flex items-center gap-3">
              <span class="grid h-9 w-9 shrink-0 place-items-center rounded-xl bg-gradient-to-br from-marca-700 to-marca-500 text-sm font-bold text-white shadow-sm shadow-marca-700/20 dark:from-sky-400 dark:to-sky-300 dark:text-slate-950">2</span>
              <h2 class="text-lg font-bold tracking-tight text-marca-900 dark:text-slate-50">Resultado de la simulación</h2>
            </div>
            <span class="ml-auto self-center rounded-full border border-slate-200 bg-slate-50 px-3 py-1 text-[11px] font-semibold uppercase tracking-wider text-slate-500 dark:border-slate-700 dark:bg-slate-800/70 dark:text-slate-300">
              {modelo}
            </span>
          </div>

          <div class="mb-5 grid gap-4 sm:grid-cols-3">
            <div class="relative overflow-hidden rounded-xl border border-slate-200 bg-gradient-to-b from-white to-slate-50 p-4 pl-5 transition-all duration-300 hover:-translate-y-0.5 hover:shadow-md dark:border-slate-700 dark:from-slate-900 dark:to-slate-800/70">
              <span class={`absolute inset-y-0 left-0 w-1 ${BARRA_NIVEL[nivelActual.clave]}`} aria-hidden="true"></span>
              <div class="text-[11px] font-bold uppercase tracking-wider text-slate-500 dark:text-slate-400">Probabilidad de entrega tardía</div>
              <div class={`mt-1 text-[34px] font-extrabold leading-none tracking-tight tabular-nums ${COLOR_VALOR[nivelActual.clave]}`}>
                <Contador valor={prediccionActual.probabilidad * 100} decimales={1} sufijo=" %" duracion={850} />
              </div>
              <div class="mt-3 flex flex-wrap items-center gap-1.5 text-[12.5px] text-slate-600 dark:text-slate-300">
                <span>Nivel de riesgo:</span>
                <span class={`inline-flex items-center gap-1 rounded-full px-2.5 py-0.5 text-[12px] font-bold ring-1 ring-inset ${INSIGNIA_NIVEL[nivelActual.clave]}`}>
                  <span aria-hidden="true">{nivelActual.icono}</span> {nivelActual.texto}
                </span>
              </div>
              <!-- Medidor de riesgo: relleno animado + marcas de tasa base y umbral -->
              <div class="relative mt-3 h-2 rounded-full bg-slate-200/90 dark:bg-slate-700/60">
                <div
                  class={`medidor absolute inset-y-0 left-0 rounded-full bg-gradient-to-r ${RELLENO_NIVEL[nivelActual.clave]}`}
                  style={`width: ${Math.min(100, Math.max(0, prediccionActual.probabilidad * 100))}%`}
                ></div>
                <span class="absolute -top-1 h-4 w-0.5 -translate-x-1/2 rounded-full bg-slate-600/80 dark:bg-white/70" style={`left: ${Math.min(100, baseRate * 100)}%`}></span>
                <span class="absolute -top-1 h-4 w-0.5 -translate-x-1/2 rounded-full bg-slate-900 dark:bg-white" style={`left: ${Math.min(100, prediccionActual.umbral_operativo * 100)}%`}></span>
              </div>
              <div class="mt-1.5 flex flex-wrap items-center gap-x-3 gap-y-0.5 text-[10.5px] text-slate-500 dark:text-slate-400">
                <span class="inline-flex items-center gap-1"><span class="h-2.5 w-0.5 rounded-full bg-slate-600/80 dark:bg-white/70"></span>Tasa base {pct0(baseRate)}</span>
                <span class="inline-flex items-center gap-1"><span class="h-2.5 w-0.5 rounded-full bg-slate-900 dark:bg-white"></span>Umbral {num(prediccionActual.umbral_operativo, 2)}</span>
              </div>
            </div>

            <div class="relative overflow-hidden rounded-xl border border-slate-200 bg-gradient-to-b from-white to-slate-50 p-4 pl-5 transition-all duration-300 hover:-translate-y-0.5 hover:shadow-md dark:border-slate-700 dark:from-slate-900 dark:to-slate-800/70">
              <span class="absolute inset-y-0 left-0 w-1 bg-marca-500" aria-hidden="true"></span>
              <div class="text-[11px] font-bold uppercase tracking-wider text-slate-500 dark:text-slate-400">Decisión del modelo</div>
              <div class="mt-1 text-[26px] font-extrabold leading-tight tracking-tight text-marca-900 dark:text-slate-50">
                {prediccionActual.decision}
              </div>
              <div class="mt-2 text-[12.5px] text-slate-600 dark:text-slate-300">
                Umbral operativo: {num(prediccionActual.umbral_operativo, 2)}
              </div>
            </div>

            <div class="relative overflow-hidden rounded-xl border border-slate-200 bg-gradient-to-b from-white to-slate-50 p-4 pl-5 transition-all duration-300 hover:-translate-y-0.5 hover:shadow-md dark:border-slate-700 dark:from-slate-900 dark:to-slate-800/70">
              <span class="absolute inset-y-0 left-0 w-1 bg-marca-500" aria-hidden="true"></span>
              <div class="text-[11px] font-bold uppercase tracking-wider text-slate-500 dark:text-slate-400">Comparación con la tasa base</div>
              <div class="mt-1 text-[34px] font-extrabold leading-none tracking-tight text-marca-900 tabular-nums dark:text-slate-50">
                <Contador valor={resultado.diferencia_vs_base * 100} decimales={1} prefijo={resultado.diferencia_vs_base >= 0 ? '+' : ''} sufijo=" p.p." duracion={850} />
              </div>
              <div class="mt-2 text-[12.5px] text-slate-600 dark:text-slate-300">Tasa base: {pct0(baseRate)}</div>
            </div>
          </div>

          <div class="mb-4 flex items-start gap-3 rounded-xl border border-marca-200 bg-marca-50/70 p-3.5 text-[13px] leading-relaxed text-marca-900 dark:border-marca-500/30 dark:bg-marca-900/30 dark:text-slate-200">
            <span class="text-base leading-none" aria-hidden="true">ℹ️</span>
            <span>
              {#if resultado.nivel_riesgo === 'Bajo'}
                El riesgo no supera la tasa base del fenómeno: la orden puede seguir el flujo
                ordinario de revisión asistida.
              {:else if resultado.nivel_riesgo === 'Moderado'}
                Conviene una revisión abreviada antes del despacho: se verifican los campos
                críticos del expediente y se confirma la promesa de entrega con el vendedor.
              {:else}
                La orden debe tomar la revisión profunda antes de radicarse: se valida la
                documentación y se confirma la fecha de entrega con el vendedor.
              {/if}
            </span>
          </div>

          {#if prediccionActual.probabilidad >= 0.25 && prediccionActual.probabilidad < prediccionActual.umbral_operativo}
            <div class="mb-4 flex items-start gap-3 rounded-xl border border-amber-300 bg-amber-50 p-3.5 text-[13px] leading-relaxed text-amber-900 dark:border-amber-500/30 dark:bg-amber-500/10 dark:text-amber-200">
              <span class="text-base leading-none" aria-hidden="true">⚖️</span>
              <span>
                El nivel de riesgo es alto frente a la tasa base, pero la probabilidad
                ({pct(prediccionActual.probabilidad)}) queda por debajo del umbral operativo del
                modelo ({num(prediccionActual.umbral_operativo, 2)}), de modo que el modelo no la
                marca como retraso. La explicación está en el punto de operación: con una
                exhaustividad de 42,8 % el modelo prefiere descartar más casos que revisarlos, y
                por eso el umbral quedó en 0,49 y no en 0,50. Si el equipo quiere capturar más
                retrasos, ese umbral debe recalibrarse con revisión humana; no se cambia sobre
                la marcha.
              </span>
            </div>
          {/if}

          <h3 class={SUBTITULO}>Los tres modelos ante la misma orden</h3>
          <div class="overflow-x-auto rounded-xl border border-slate-200 dark:border-slate-700">
            <table class="w-full border-collapse text-left text-[13px]">
              <thead class="bg-slate-50 text-[11px] uppercase tracking-wider text-slate-500 dark:bg-slate-800/70 dark:text-slate-400">
                <tr>
                  <th scope="col" class="px-4 py-2.5 font-semibold">Modelo</th>
                  <th scope="col" class={TH_NUM}>Probabilidad de retraso</th>
                  <th scope="col" class={TH_NUM}>Umbral operativo</th>
                  <th scope="col" class="px-4 py-2.5 font-semibold">Decisión</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-slate-100 dark:divide-slate-800">
                {#each resultado.predicciones as fila}
                  <tr class={fila.modelo === 'Bosque aleatorio' ? 'bg-sky-50/70 font-medium dark:bg-sky-500/10' : ''}>
                    <td class="px-4 py-2.5">{fila.modelo}</td>
                    <td class={TD_NUM}>{pct(fila.probabilidad)}</td>
                    <td class={TD_NUM}>{num(fila.umbral_operativo, 2)}</td>
                    <td class="px-4 py-2.5">{fila.decision}</td>
                  </tr>
                {/each}
              </tbody>
            </table>
          </div>

          <h3 class={SUBTITULO}>Qué hacer con esta orden</h3>
          <ul class="space-y-2 text-[13px] leading-relaxed text-slate-600 dark:text-slate-300">
            <li class="flex gap-2.5">
              <span class="mt-[7px] h-1.5 w-1.5 shrink-0 rounded-full bg-marca-500 dark:bg-sky-400" aria-hidden="true"></span>
              <span>El modelo <b class="font-semibold text-slate-800 dark:text-slate-100">{modelo}</b> estima <b class="font-semibold text-slate-800 dark:text-slate-100">{pct(prediccionActual.probabilidad)}</b> de
                probabilidad de entrega tardía; la línea base del conjunto es {pct0(baseRate)}.</span>
            </li>
            <li class="flex gap-2.5">
              <span class="mt-[7px] h-1.5 w-1.5 shrink-0 rounded-full bg-marca-500 dark:bg-sky-400" aria-hidden="true"></span>
              <span>El factor de mayor peso en el modelo es el <b class="font-semibold text-slate-800 dark:text-slate-100">plazo prometido de entrega</b>: en esta
                orden son {num(valores.dias_promesa, 1)} días, frente a una mediana del corpus de
                {num(meta.rangos.dias_promesa.mediana, 1)} días.</span>
            </li>
            <li class="flex gap-2.5">
              <span class="mt-[7px] h-1.5 w-1.5 shrink-0 rounded-full bg-marca-500 dark:bg-sky-400" aria-hidden="true"></span>
              <span>El historial del vendedor aporta {pct(valores.retraso_hist_vendedor)} de proporción
                histórica de retrasos, {num(valores.dias_preparacion_vendedor, 1)} días medios de
                preparación y {valores.pedidos_vendedor_14d} pedidos en los últimos 14 días.</span>
            </li>
            <li class="flex gap-2.5">
              <span class="mt-[7px] h-1.5 w-1.5 shrink-0 rounded-full bg-marca-500 dark:bg-sky-400" aria-hidden="true"></span>
              <span>La decisión final de despacho y la comunicación con el prestador siguen siendo de la
                persona responsable: el modelo ordena la cola de revisión, no sustituye el juicio.</span>
            </li>
          </ul>
          </section>
        {/key}
      {/if}

      <!-- ===== 3. EVIDENCIA ===== -->
      {#if meta}
        <section class={`${TARJETA} aparecer p-5 transition-shadow duration-300 hover:shadow-md sm:p-6`} style="animation-delay: 140ms">
          <div class="mb-5 flex flex-wrap items-start gap-3 border-b border-slate-200 pb-4 dark:border-slate-800">
            <div class="flex items-center gap-3">
              <span class="grid h-9 w-9 shrink-0 place-items-center rounded-xl bg-gradient-to-br from-marca-700 to-marca-500 text-sm font-bold text-white shadow-sm shadow-marca-700/20 dark:from-sky-400 dark:to-sky-300 dark:text-slate-950">3</span>
              <h2 class="text-lg font-bold tracking-tight text-marca-900 dark:text-slate-50">Evidencia del modelo</h2>
            </div>
          </div>

          <div class="mb-5 flex flex-wrap gap-1.5 rounded-xl border border-slate-200 bg-slate-100/70 p-1.5 dark:border-slate-800 dark:bg-slate-800/50" role="tablist" aria-label="Evidencia del modelo">
            {#each PESTANAS as item}
              <button
                role="tab"
                id="pestana-{item.id}"
                aria-selected={pestana === item.id}
                aria-controls="panel-{item.id}"
                onclick={() => (pestana = item.id)}
                class="flex-1 whitespace-nowrap rounded-lg px-3 py-2 text-[12.5px] font-semibold transition-all duration-200 hover:-translate-y-px active:scale-[0.98] focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-marca-400 {pestana === item.id
                  ? 'bg-white text-marca-800 shadow-sm ring-1 ring-slate-200 dark:bg-slate-900 dark:text-sky-200 dark:ring-slate-700'
                  : 'text-slate-500 hover:bg-white/60 hover:text-slate-800 dark:text-slate-400 dark:hover:bg-slate-800 dark:hover:text-slate-200'}"
              >
                {item.titulo}
              </button>
            {/each}
          </div>

          {#key pestana}
            <div
              id="panel-{pestana}"
              role="tabpanel"
              aria-labelledby="pestana-{pestana}"
              in:fly={{ y: 10, duration: duracionTransicion(260), easing: cubicOut }}
            >
            {#if pestana === 'desempeno'}
              <p class={NOTA_INTRO}>
                Partición estratificada 80/20 sobre {meta.n_observaciones.toLocaleString('es-CO')}
                órdenes ({meta.n_train.toLocaleString('es-CO')} de entrenamiento y
                {meta.n_test.toLocaleString('es-CO')} de prueba). El umbral de cada modelo se
                calibró por validación cruzada fuera de muestra y luego se aplicó intacto al
                conjunto de prueba.
              </p>
              <div class="overflow-x-auto rounded-xl border border-slate-200 dark:border-slate-700">
                <table class="w-full border-collapse text-left text-[13px]">
                  <thead class="bg-slate-50 text-[11px] uppercase tracking-wider text-slate-500 dark:bg-slate-800/70 dark:text-slate-400">
                    <tr>
                      <th scope="col" class="px-4 py-2.5 font-semibold">Modelo</th>
                      <th scope="col" class={TH_NUM}>Exactitud</th>
                      <th scope="col" class={TH_NUM}>Exactitud equilibrada</th>
                      <th scope="col" class={TH_NUM}>Precisión</th>
                      <th scope="col" class={TH_NUM}>Exhaustividad</th>
                      <th scope="col" class={TH_NUM}>F1</th>
                      <th scope="col" class={TH_NUM}>AUC ROC</th>
                      <th scope="col" class={TH_NUM}>Umbral</th>
                    </tr>
                  </thead>
                  <tbody class="divide-y divide-slate-100 dark:divide-slate-800">
                    {#each meta.metricas as fila}
                      <tr class={fila.modelo === 'Bosque aleatorio' ? 'bg-sky-50/70 font-medium dark:bg-sky-500/10' : ''}>
                        <td class="px-4 py-2.5">{fila.modelo}</td>
                        <td class={TD_NUM}>{num(fila.accuracy)}</td>
                        <td class={TD_NUM}>{num(fila.balanced_accuracy)}</td>
                        <td class={TD_NUM}>{num(fila.precision)}</td>
                        <td class={TD_NUM}>{num(fila.recall)}</td>
                        <td class={TD_NUM}>{num(fila.f1)}</td>
                        <td class={TD_NUM}>{num(fila.roc_auc)}</td>
                        <td class={TD_NUM}>{num(fila.umbral_operativo, 2)}</td>
                      </tr>
                    {/each}
                  </tbody>
                </table>
              </div>
              <figure class="mt-5 overflow-hidden rounded-xl border border-slate-200 bg-white shadow-sm dark:border-slate-700">
                <img src="./figuras/fig04_metricas.png" alt="Comparación de los tres modelos" class="block w-full transition-transform duration-500 ease-out hover:scale-[1.015]" loading="lazy" />
                <figcaption class="border-t border-slate-200 bg-slate-50 px-4 py-2.5 text-[12px] text-slate-500 dark:border-slate-700 dark:bg-slate-800/60 dark:text-slate-400">
                  Figura 4. Comparación de los tres modelos en el punto de operación elegido.
                </figcaption>
              </figure>

            {:else if pestana === 'curvas'}
              <div class="space-y-5">
                <figure class="overflow-hidden rounded-xl border border-slate-200 bg-white shadow-sm dark:border-slate-700">
                  <img src="./figuras/fig05_roc_pr.png" alt="Curvas ROC y de precisión-recall" class="block w-full transition-transform duration-500 ease-out hover:scale-[1.015]" loading="lazy" />
                  <figcaption class="border-t border-slate-200 bg-slate-50 px-4 py-2.5 text-[12px] text-slate-500 dark:border-slate-700 dark:bg-slate-800/60 dark:text-slate-400">
                    Figura 5. Curvas ROC y de precisión-recall sobre el conjunto de prueba.
                  </figcaption>
                </figure>
                <figure class="overflow-hidden rounded-xl border border-slate-200 bg-white shadow-sm dark:border-slate-700">
                  <img src="./figuras/fig08_matriz_confusion.png" alt="Matriz de confusión del bosque aleatorio" class="block w-full transition-transform duration-500 ease-out hover:scale-[1.015]" loading="lazy" />
                  <figcaption class="border-t border-slate-200 bg-slate-50 px-4 py-2.5 text-[12px] text-slate-500 dark:border-slate-700 dark:bg-slate-800/60 dark:text-slate-400">
                    Figura 8. Matriz de confusión en el punto de operación del bosque aleatorio.
                  </figcaption>
                </figure>
              </div>

            {:else if pestana === 'explicabilidad'}
              <figure class="overflow-hidden rounded-xl border border-slate-200 bg-white shadow-sm dark:border-slate-700">
                <img src="./figuras/fig07_permutacion.png" alt="Importancia por permutación" class="block w-full transition-transform duration-500 ease-out hover:scale-[1.015]" loading="lazy" />
                <figcaption class="border-t border-slate-200 bg-slate-50 px-4 py-2.5 text-[12px] text-slate-500 dark:border-slate-700 dark:bg-slate-800/60 dark:text-slate-400">
                  Figura 7. Importancia por permutación: cuánto cae el AUC cuando se desordena una
                  variable.
                </figcaption>
              </figure>
              <h3 class={SUBTITULO}>
                Coeficientes de la regresión logística (modelo interpretable de referencia)
              </h3>
              <div class="overflow-x-auto rounded-xl border border-slate-200 dark:border-slate-700">
                <table class="w-full border-collapse text-left text-[13px]">
                  <thead class="bg-slate-50 text-[11px] uppercase tracking-wider text-slate-500 dark:bg-slate-800/70 dark:text-slate-400">
                    <tr>
                      <th scope="col" class="px-4 py-2.5 font-semibold">Variable</th>
                      <th scope="col" class={TH_NUM}>Coeficiente</th>
                      <th scope="col" class={TH_NUM}>Riesgo relativo</th>
                      <th scope="col" class="px-4 py-2.5 font-semibold">Sentido</th>
                    </tr>
                  </thead>
                  <tbody class="divide-y divide-slate-100 dark:divide-slate-800">
                    {#each meta.coeficientes.slice(0, 12) as fila}
                      <tr>
                        <td class="px-4 py-2.5">{fila.variable}</td>
                        <td class={TD_NUM}>{Number(fila.coeficiente).toFixed(3)}</td>
                        <td class={TD_NUM}>{Math.exp(fila.coeficiente).toFixed(3)}</td>
                        <td class="px-4 py-2.5">{fila.coeficiente > 0 ? 'Aumenta el riesgo' : 'Reduce el riesgo'}</td>
                      </tr>
                    {/each}
                  </tbody>
                </table>
              </div>

            {:else}
              <p class={NOTA_INTRO}>
                Ordenando las órdenes por probabilidad de retraso y revisando primero un
                porcentaje del total, este es el porcentaje de retrasos que se captura.
              </p>
              <figure class="mb-5 overflow-hidden rounded-xl border border-slate-200 bg-white shadow-sm dark:border-slate-700">
                <img src="./figuras/fig09_ganancia.png" alt="Curva de ganancia acumulada" class="block w-full transition-transform duration-500 ease-out hover:scale-[1.015]" loading="lazy" />
                <figcaption class="border-t border-slate-200 bg-slate-50 px-4 py-2.5 text-[12px] text-slate-500 dark:border-slate-700 dark:bg-slate-800/60 dark:text-slate-400">
                  Figura 9. Ganancia acumulada y lift por decil.
                </figcaption>
              </figure>
              <div class="overflow-x-auto rounded-xl border border-slate-200 dark:border-slate-700">
                <table class="w-full border-collapse text-left text-[13px]">
                  <thead class="bg-slate-50 text-[11px] uppercase tracking-wider text-slate-500 dark:bg-slate-800/70 dark:text-slate-400">
                    <tr>
                      <th scope="col" class="px-4 py-2.5 font-semibold">Decil</th>
                      <th scope="col" class={TH_NUM}>Pedidos priorizados</th>
                      <th scope="col" class={TH_NUM}>Retrasos capturados</th>
                      <th scope="col" class={TH_NUM}>Tasa de retraso del segmento</th>
                      <th scope="col" class={TH_NUM}>Lift</th>
                    </tr>
                  </thead>
                  <tbody class="divide-y divide-slate-100 dark:divide-slate-800">
                    {#each meta.ganancia as fila}
                      <tr>
                        <td class="px-4 py-2.5">{fila.segmento}</td>
                        <td class={TD_NUM}>{pct(fila.pedidos_priorizados_pct)}</td>
                        <td class={TD_NUM}>{pct(fila.retrasos_capturados_acum_pct)}</td>
                        <td class={TD_NUM}>{pct(fila.tasa_retraso_del_segmento)}</td>
                        <td class={TD_NUM}>{num(fila.lift)}</td>
                      </tr>
                    {/each}
                  </tbody>
                </table>
              </div>

              <h3 class={SUBTITULO}>
                Validación temporal (entrenamiento 2017 → prueba 2018)
              </h3>
              <p class={NOTA_INTRO}>
                El desempeño cae de forma notable al evaluar fuera del período de entrenamiento. El
                equipo lo declara como hallazgo: antes de operar el modelo hace falta recalibrarlo
                con datos del período de destino.
              </p>
              <div class="overflow-x-auto rounded-xl border border-slate-200 dark:border-slate-700">
                <table class="w-full border-collapse text-left text-[13px]">
                  <thead class="bg-slate-50 text-[11px] uppercase tracking-wider text-slate-500 dark:bg-slate-800/70 dark:text-slate-400">
                    <tr>
                      <th scope="col" class="px-4 py-2.5 font-semibold">Modelo</th>
                      <th scope="col" class={TH_NUM}>AUC temporal</th>
                      <th scope="col" class={TH_NUM}>F1 temporal</th>
                      <th scope="col" class={TH_NUM}>Exhaustividad temporal</th>
                      <th scope="col" class={TH_NUM}>Precisión temporal</th>
                    </tr>
                  </thead>
                  <tbody class="divide-y divide-slate-100 dark:divide-slate-800">
                    {#each meta.validacion_temporal as fila}
                      <tr>
                        <td class="px-4 py-2.5">{fila.modelo}</td>
                        <td class={TD_NUM}>{num(fila.roc_auc_temporal)}</td>
                        <td class={TD_NUM}>{num(fila.f1_temporal)}</td>
                        <td class={TD_NUM}>{num(fila.recall_temporal)}</td>
                        <td class={TD_NUM}>{num(fila.precision_temporal)}</td>
                      </tr>
                    {/each}
                  </tbody>
                </table>
              </div>
            {/if}
            </div>
          {/key}
        </section>
      {/if}

      <footer class="mx-auto max-w-4xl px-2 pb-4 text-center text-xs leading-relaxed text-slate-500 dark:text-slate-400">
        Equipo ACA 1 · Aprendizaje Automático y Redes Neuronales · CUN, Especialización en
        Inteligencia Artificial · La interfaz Svelte 5 con Tailwind CSS consume la API de
        inferencia que carga el preprocesador y los tres modelos guardados por el notebook;
        ninguna cifra se calcula de nuevo en el navegador. La misma funcionalidad está disponible
        en la versión de Streamlit, con los mismos artefactos.
      </footer>
    </main>
  </div>
</div>
