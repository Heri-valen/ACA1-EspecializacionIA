<script>
  import { onMount } from 'svelte'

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

  function pct(valor) { return `${(valor * 100).toFixed(1)} %` }
  function pct0(valor) { return `${(valor * 100).toFixed(2)} %` }
  function num(valor, d = 4) { return Number(valor).toFixed(d) }
</script>

<div class="app">
  <!-- ================= ENCABEZADO ================= -->
  <header class="encabezado">
    <div class="envoltura">
      <div class="encabezado__marca">
        <div class="encabezado__logo" aria-hidden="true">🚚</div>
        <div class="encabezado__titulo">
          <h1>Riesgo de entrega tardía en comercio electrónico</h1>
          <p>
            ACA 1 · Aprendizaje Automático y Redes Neuronales · Comparación de tres modelos
            (regresión logística, bosque aleatorio y red neuronal multicapa) sobre el dataset
            público Brazilian E-Commerce de Olist. Interfaz Svelte 5 sobre la API de inferencia
            en Python.
          </p>
          <p class="encabezado__meta">
            CUN · Especialización en Inteligencia Artificial · Docente: Hamilton Rivera Flor
          </p>
        </div>
      </div>
      <div class="encabezado__acciones">
        <button
          class="boton boton--icono"
          onclick={alternarTema}
          aria-label={tema === 'claro' ? 'Activar tema oscuro' : 'Activar tema claro'}
          title={tema === 'claro' ? 'Activar tema oscuro' : 'Activar tema claro'}
        >
          {tema === 'claro' ? '🌙' : '☀️'}
        </button>
      </div>
    </div>
  </header>

  <!-- ================= CUERPO ================= -->
  <div class="envoltura cuerpo">
    <!-- ---------- LATERAL ---------- -->
    <aside class="lateral" aria-label="Configuración del modelo">
      <section class="tarjeta">
        <div class="tarjeta__cabecera">
          <h2><span class="tarjeta__icono" aria-hidden="true">🤖</span> Modelo en operación</h2>
        </div>

        {#if meta}
          <div class="opciones" role="radiogroup" aria-label="Seleccione el modelo que responde la predicción">
            {#each Object.keys(meta.modelos) as nombre}
              <label class="opcion">
                <input type="radio" name="modelo" value={nombre} bind:group={modelo} />
                <span class="opcion__texto">
                  <span class="opcion__nombre">
                    <span class="opcion__rotulo">{nombre}</span>
                    {#if nombre === 'Bosque aleatorio'}
                      <span class="opcion__marca">Recomendado</span>
                    {/if}
                  </span>
                  <span class="opcion__desc">{DESCRIPCION_MODELO[nombre]}</span>
                </span>
              </label>
            {/each}
          </div>

          <div class="datos">
            <div class="dato"><span>Umbral operativo</span><span class="dato__valor">{num(umbral, 2)}</span></div>
            <div class="dato"><span>Tasa base del fenómeno</span><span class="dato__valor">{pct0(baseRate)}</span></div>
            <div class="dato"><span>Órdenes del corpus</span><span class="dato__valor">{meta.n_observaciones.toLocaleString('es-CO')}</span></div>
            <div class="dato"><span>Partición de prueba</span><span class="dato__valor">{meta.n_test.toLocaleString('es-CO')}</span></div>
          </div>

          <div class="leyenda">
            <b>Qué significa el resultado</b>
            <ul>
              <li>Probabilidad <b>&lt; {pct(baseRate)}</b>: por debajo de lo que ocurre sin modelo.</li>
              <li>Entre <b>{pct(baseRate)} y 25 %</b>: riesgo moderado, conviene revisar.</li>
              <li><b>&gt; 25 %</b>: riesgo alto, la orden debería tomar la revisión profunda.</li>
            </ul>
          </div>

          <p class="tarjeta__pie">
            Modelos reentrenados con el 100 % del corpus para el despliegue. Las métricas
            publicadas provienen de la partición 80/20 con umbral calibrado por validación
            cruzada fuera de muestra.
          </p>
        {:else}
          <div class="esqueleto esqueleto--medio"></div>
          <div class="esqueleto esqueleto--medio"></div>
          <div class="esqueleto esqueleto--texto"></div>
        {/if}
      </section>
    </aside>

    <!-- ---------- CONTENIDO ---------- -->
    <main class="contenido">
      <!-- ===== 1. FORMULARIO ===== -->
      <section class="tarjeta">
        <div class="tarjeta__cabecera">
          <h2><span class="tarjeta__icono" aria-hidden="true">📝</span> 1. Datos de la orden</h2>
          <span class="tarjeta__numero">20 variables · 4 categóricas</span>
        </div>

        {#if cargando}
          <div class="columnas">
            {#each Array(12) as _}
              <div class="esqueleto esqueleto--medio"></div>
            {/each}
          </div>
        {:else if !meta}
          <div class="aviso aviso--peligro" role="alert">
            <span class="aviso__icono" aria-hidden="true">⚠️</span>
            <span>No fue posible cargar los metadatos del proyecto. Verifique que la API de
              inferencia esté ejecutándose en <code>127.0.0.1:8000</code>.</span>
          </div>
        {:else}
          <p class="nota-intro">
            Los valores por defecto corresponden a la mediana de la distribución observada en el
            corpus. Ajuste los controles para describir la orden que quiere evaluar.
          </p>

          <div class="columnas">
            <!-- Columna 1: operación y logística -->
            <div class="grupo">
              <h3 class="grupo__titulo">Operación y logística</h3>
              {#each CAMPOS.slice(0, 8) as campo}
                <div class="campo">
                  <div class="campo__etiqueta">
                    <label for={campo.clave}>{campo.etiqueta}</label>
                    <span class="campo__valor">{valorMostrado(campo.clave, campo)}</span>
                  </div>
                  <input
                    id={campo.clave}
                    class="deslizador"
                    type="range"
                    min={meta.rangos[campo.clave].min}
                    max={meta.rangos[campo.clave].max}
                    step={paso(campo.clave, campo)}
                    style={`--pct: ${relleno(campo.clave)}`}
                    bind:value={valores[campo.clave]}
                  />
                  <div class="campo__pista">
                    <span>{num(meta.rangos[campo.clave].min, 1)}</span>
                    <span>{num(meta.rangos[campo.clave].max, 1)}</span>
                  </div>
                  <div class="campo__ayuda">{campo.ayuda}</div>
                </div>
              {/each}
            </div>

            <!-- Columna 2: plazos, pago y calendario -->
            <div class="grupo">
              <h3 class="grupo__titulo">Plazos y pago</h3>
              {#each CAMPOS.slice(8, 12) as campo}
                <div class="campo">
                  <div class="campo__etiqueta">
                    <label for={campo.clave}>{campo.etiqueta}</label>
                    <span class="campo__valor">{valorMostrado(campo.clave, campo)}</span>
                  </div>
                  <input
                    id={campo.clave}
                    class="deslizador"
                    type="range"
                    min={meta.rangos[campo.clave].min}
                    max={meta.rangos[campo.clave].max}
                    step={paso(campo.clave, campo)}
                    style={`--pct: ${relleno(campo.clave)}`}
                    bind:value={valores[campo.clave]}
                  />
                  <div class="campo__pista">
                    <span>{num(meta.rangos[campo.clave].min, 1)}</span>
                    <span>{num(meta.rangos[campo.clave].max, 1)}</span>
                  </div>
                  <div class="campo__ayuda">{campo.ayuda}</div>
                </div>
              {/each}

              <h3 class="grupo__titulo">Calendario</h3>
              {#each CAMPOS.slice(12, 15) as campo}
                <div class="campo">
                  <div class="campo__etiqueta">
                    <label for={campo.clave}>{campo.etiqueta}</label>
                    <span class="campo__valor">{valorMostrado(campo.clave, campo)}</span>
                  </div>
                  <input
                    id={campo.clave}
                    class="deslizador"
                    type="range"
                    min={meta.rangos[campo.clave].min}
                    max={meta.rangos[campo.clave].max}
                    step="1"
                    style={`--pct: ${relleno(campo.clave)}`}
                    bind:value={valores[campo.clave]}
                  />
                  <div class="campo__pista">
                    <span>{num(meta.rangos[campo.clave].min, 0)}</span>
                    <span>{num(meta.rangos[campo.clave].max, 0)}</span>
                  </div>
                  <div class="campo__ayuda">{campo.ayuda}</div>
                </div>
              {/each}
            </div>

            <!-- Columna 3: historial del vendedor y quincena -->
            <div class="grupo">
              <h3 class="grupo__titulo">Historial del vendedor</h3>
              {#each CAMPOS.slice(15, 18) as campo}
                <div class="campo">
                  <div class="campo__etiqueta">
                    <label for={campo.clave}>{campo.etiqueta}</label>
                    <span class="campo__valor">{valorMostrado(campo.clave, campo)}</span>
                  </div>
                  <input
                    id={campo.clave}
                    class="deslizador"
                    type="range"
                    min={meta.rangos[campo.clave].min}
                    max={meta.rangos[campo.clave].max}
                    step={paso(campo.clave, campo)}
                    style={`--pct: ${relleno(campo.clave)}`}
                    bind:value={valores[campo.clave]}
                  />
                  <div class="campo__pista">
                    <span>{num(meta.rangos[campo.clave].min, 2)}</span>
                    <span>{num(meta.rangos[campo.clave].max, 2)}</span>
                  </div>
                  <div class="campo__ayuda">{campo.ayuda}</div>
                </div>
              {/each}

              <h3 class="grupo__titulo">Quincena</h3>
              <div class="campo">
                <div class="campo__etiqueta">
                  <label for="es_quinta">Semana de quincena</label>
                </div>
                <select id="es_quinta" class="lista" bind:value={valores.es_quinta}>
                  <option value={0}>No</option>
                  <option value={1}>Sí (semanas 13 a 15 del calendario ISO)</option>
                </select>
                <div class="campo__ayuda">
                  En Brasil la quincena salarial concentra la demanda de las dos últimas semanas
                  del mes.
                </div>
              </div>

              <div class="campo">
                <div class="campo__etiqueta">
                  <label for="dias_al_viernes">Días hasta el viernes</label>
                  <span class="campo__valor">{valorMostrado('dias_al_viernes', CAMPOS[18])}</span>
                </div>
                <input
                  id="dias_al_viernes"
                  class="deslizador"
                  type="range"
                  min={meta.rangos.dias_al_viernes.min}
                  max={meta.rangos.dias_al_viernes.max}
                  step="1"
                  style={`--pct: ${relleno('dias_al_viernes')}`}
                  bind:value={valores.dias_al_viernes}
                />
                <div class="campo__pista">
                  <span>{num(meta.rangos.dias_al_viernes.min, 0)}</span>
                  <span>{num(meta.rangos.dias_al_viernes.max, 0)}</span>
                </div>
                <div class="campo__ayuda">
                  Días que faltan para el viernes, cierre logística de la semana.
                </div>
              </div>
            </div>

            <!-- Columna 4: geografía y producto -->
            <div class="grupo">
              <h3 class="grupo__titulo">Geografía y producto</h3>
              {#each CATEGORICAS as campo}
                <div class="campo">
                  <div class="campo__etiqueta">
                    <label for={campo.clave}>{campo.etiqueta}</label>
                  </div>
                  <select id={campo.clave} class="lista" bind:value={categorias[campo.clave]}>
                    {#each meta.rangos.categorias_disponibles[campo.clave] as opcion}
                      <option value={opcion}>{etiquetaCategoria(campo.clave, opcion)}</option>
                    {/each}
                  </select>
                  <div class="campo__ayuda">{campo.ayuda}</div>
                </div>
              {/each}
            </div>
          </div>

          <div class="fila_botones">
            <button class="boton boton--primario" onclick={calcular} disabled={calculando}>
              {calculando ? '⏳ Calculando…' : '🎯 Calcular riesgo de retraso'}
            </button>
            <button
              class="boton boton--fantasma"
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
        <div class="aviso aviso--peligro" role="alert">
          <span class="aviso__icono" aria-hidden="true">⚠️</span>
          <span><b>Error:</b> {error}</span>
        </div>
      {/if}

      {#if resultado && prediccionActual && nivelActual}
        <section class="tarjeta">
          <div class="tarjeta__cabecera">
            <h2><span class="tarjeta__icono" aria-hidden="true">🎯</span> 2. Resultado de la simulación</h2>
            <span class="tarjeta__numero">{modelo}</span>
          </div>

          <div class="metricas">
            <div class="metrica metrica--{nivelActual.clave}">
              <div class="metrica__titulo">Probabilidad de entrega tardía</div>
              <div class="metrica__valor">{pct(prediccionActual.probabilidad)}</div>
              <div class="metrica__pie">
                Nivel de riesgo:
                <span class="insignia insignia--{nivelActual.clave}">
                  {nivelActual.icono} {nivelActual.texto}
                </span>
              </div>
            </div>
            <div class="metrica">
              <div class="metrica__titulo">Decisión del modelo</div>
              <div class="metrica__valor metrica__valor--texto">{prediccionActual.decision}</div>
              <div class="metrica__pie">
                Umbral operativo: {num(prediccionActual.umbral_operativo, 2)}
              </div>
            </div>
            <div class="metrica">
              <div class="metrica__titulo">Comparación con la tasa base</div>
              <div class="metrica__valor">
                {resultado.diferencia_vs_base >= 0 ? '+' : ''}{(resultado.diferencia_vs_base * 100).toFixed(1)} p.p.
              </div>
              <div class="metrica__pie">Tasa base: {pct0(baseRate)}</div>
            </div>
          </div>

          <div class="aviso">
            <span class="aviso__icono" aria-hidden="true">ℹ️</span>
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
            <div class="aviso aviso--atencion">
              <span class="aviso__icono" aria-hidden="true">⚖️</span>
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

          <h3 class="grupo__titulo grupo__titulo--suelto">Los tres modelos ante la misma orden</h3>
          <div class="tabla-marco">
            <table>
              <thead>
                <tr>
                  <th scope="col">Modelo</th>
                  <th scope="col" class="num">Probabilidad de retraso</th>
                  <th scope="col" class="num">Umbral operativo</th>
                  <th scope="col">Decisión</th>
                </tr>
              </thead>
              <tbody>
                {#each resultado.predicciones as fila}
                  <tr class={fila.modelo === 'Bosque aleatorio' ? 'destacado' : ''}>
                    <td>{fila.modelo}</td>
                    <td class="num">{pct(fila.probabilidad)}</td>
                    <td class="num">{num(fila.umbral_operativo, 2)}</td>
                    <td>{fila.decision}</td>
                  </tr>
                {/each}
              </tbody>
            </table>
          </div>

          <h3 class="grupo__titulo grupo__titulo--suelto">Qué hacer con esta orden</h3>
          <ul class="lista-interpretacion">
            <li>
              El modelo <b>{modelo}</b> estima <b>{pct(prediccionActual.probabilidad)}</b> de
              probabilidad de entrega tardía; la línea base del conjunto es {pct0(baseRate)}.
            </li>
            <li>
              El factor de mayor peso en el modelo es el <b>plazo prometido de entrega</b>: en esta
              orden son {num(valores.dias_promesa, 1)} días, frente a una mediana del corpus de
              {num(meta.rangos.dias_promesa.mediana, 1)} días.
            </li>
            <li>
              El historial del vendedor aporta {pct(valores.retraso_hist_vendedor)} de proporción
              histórica de retrasos, {num(valores.dias_preparacion_vendedor, 1)} días medios de
              preparación y {valores.pedidos_vendedor_14d} pedidos en los últimos 14 días.
            </li>
            <li>
              La decisión final de despacho y la comunicación con el prestador siguen siendo de la
              persona responsable: el modelo ordena la cola de revisión, no sustituye el juicio.
            </li>
          </ul>
        </section>
      {/if}

      <!-- ===== 3. EVIDENCIA ===== -->
      {#if meta}
        <section class="tarjeta">
          <div class="tarjeta__cabecera">
            <h2><span class="tarjeta__icono" aria-hidden="true">📊</span> 3. Evidencia del modelo</h2>
          </div>

          <div class="pestanas" role="tablist" aria-label="Evidencia del modelo">
            {#each PESTANAS as item}
              <button
                role="tab"
                id="pestana-{item.id}"
                aria-selected={pestana === item.id}
                aria-controls="panel-{item.id}"
                onclick={() => (pestana = item.id)}
              >
                {item.titulo}
              </button>
            {/each}
          </div>

          <div id="panel-{pestana}" role="tabpanel" aria-labelledby="pestana-{pestana}">
            {#if pestana === 'desempeno'}
              <p class="nota-intro">
                Partición estratificada 80/20 sobre {meta.n_observaciones.toLocaleString('es-CO')}
                órdenes ({meta.n_train.toLocaleString('es-CO')} de entrenamiento y
                {meta.n_test.toLocaleString('es-CO')} de prueba). El umbral de cada modelo se
                calibró por validación cruzada fuera de muestra y luego se aplicó intacto al
                conjunto de prueba.
              </p>
              <div class="tabla-marco">
                <table>
                  <thead>
                    <tr>
                      <th scope="col">Modelo</th>
                      <th scope="col" class="num">Exactitud</th>
                      <th scope="col" class="num">Exactitud equilibrada</th>
                      <th scope="col" class="num">Precisión</th>
                      <th scope="col" class="num">Exhaustividad</th>
                      <th scope="col" class="num">F1</th>
                      <th scope="col" class="num">AUC ROC</th>
                      <th scope="col" class="num">Umbral</th>
                    </tr>
                  </thead>
                  <tbody>
                    {#each meta.metricas as fila}
                      <tr class={fila.modelo === 'Bosque aleatorio' ? 'destacado' : ''}>
                        <td>{fila.modelo}</td>
                        <td class="num">{num(fila.accuracy)}</td>
                        <td class="num">{num(fila.balanced_accuracy)}</td>
                        <td class="num">{num(fila.precision)}</td>
                        <td class="num">{num(fila.recall)}</td>
                        <td class="num">{num(fila.f1)}</td>
                        <td class="num">{num(fila.roc_auc)}</td>
                        <td class="num">{num(fila.umbral_operativo, 2)}</td>
                      </tr>
                    {/each}
                  </tbody>
                </table>
              </div>
              <figure class="figura">
                <img src="./figuras/fig04_metricas.png" alt="Comparación de los tres modelos" />
                <figcaption>
                  Figura 4. Comparación de los tres modelos en el punto de operación elegido.
                </figcaption>
              </figure>

            {:else if pestana === 'curvas'}
              <figure class="figura">
                <img src="./figuras/fig05_roc_pr.png" alt="Curvas ROC y de precisión-recall" />
                <figcaption>
                  Figura 5. Curvas ROC y de precisión-recall sobre el conjunto de prueba.
                </figcaption>
              </figure>
              <figure class="figura">
                <img src="./figuras/fig08_matriz_confusion.png" alt="Matriz de confusión del bosque aleatorio" />
                <figcaption>
                  Figura 8. Matriz de confusión en el punto de operación del bosque aleatorio.
                </figcaption>
              </figure>

            {:else if pestana === 'explicabilidad'}
              <figure class="figura">
                <img src="./figuras/fig07_permutacion.png" alt="Importancia por permutación" />
                <figcaption>
                  Figura 7. Importancia por permutación: cuánto cae el AUC cuando se desordena una
                  variable.
                </figcaption>
              </figure>
              <h3 class="grupo__titulo grupo__titulo--suelto">
                Coeficientes de la regresión logística (modelo interpretable de referencia)
              </h3>
              <div class="tabla-marco">
                <table>
                  <thead>
                    <tr>
                      <th scope="col">Variable</th>
                      <th scope="col" class="num">Coeficiente</th>
                      <th scope="col" class="num">Riesgo relativo</th>
                      <th scope="col">Sentido</th>
                    </tr>
                  </thead>
                  <tbody>
                    {#each meta.coeficientes.slice(0, 12) as fila}
                      <tr>
                        <td>{fila.variable}</td>
                        <td class="num">{Number(fila.coeficiente).toFixed(3)}</td>
                        <td class="num">{Math.exp(fila.coeficiente).toFixed(3)}</td>
                        <td>{fila.coeficiente > 0 ? 'Aumenta el riesgo' : 'Reduce el riesgo'}</td>
                      </tr>
                    {/each}
                  </tbody>
                </table>
              </div>

            {:else}
              <p class="nota-intro">
                Ordenando las órdenes por probabilidad de retraso y revisando primero un
                porcentaje del total, este es el porcentaje de retrasos que se captura.
              </p>
              <figure class="figura">
                <img src="./figuras/fig09_ganancia.png" alt="Curva de ganancia acumulada" />
                <figcaption>Figura 9. Ganancia acumulada y lift por decil.</figcaption>
              </figure>
              <div class="tabla-marco">
                <table>
                  <thead>
                    <tr>
                      <th scope="col">Decil</th>
                      <th scope="col" class="num">Pedidos priorizados</th>
                      <th scope="col" class="num">Retrasos capturados</th>
                      <th scope="col" class="num">Tasa de retraso del segmento</th>
                      <th scope="col" class="num">Lift</th>
                    </tr>
                  </thead>
                  <tbody>
                    {#each meta.ganancia as fila}
                      <tr>
                        <td>{fila.segmento}</td>
                        <td class="num">{pct(fila.pedidos_priorizados_pct)}</td>
                        <td class="num">{pct(fila.retrasos_capturados_acum_pct)}</td>
                        <td class="num">{pct(fila.tasa_retraso_del_segmento)}</td>
                        <td class="num">{num(fila.lift)}</td>
                      </tr>
                    {/each}
                  </tbody>
                </table>
              </div>

              <h3 class="grupo__titulo grupo__titulo--suelto">
                Validación temporal (entrenamiento 2017 → prueba 2018)
              </h3>
              <p class="nota-intro">
                El desempeño cae de forma notable al evaluar fuera del período de entrenamiento. El
                equipo lo declara como hallazgo: antes de operar el modelo hace falta recalibrarlo
                con datos del período de destino.
              </p>
              <div class="tabla-marco">
                <table>
                  <thead>
                    <tr>
                      <th scope="col">Modelo</th>
                      <th scope="col" class="num">AUC temporal</th>
                      <th scope="col" class="num">F1 temporal</th>
                      <th scope="col" class="num">Exhaustividad temporal</th>
                      <th scope="col" class="num">Precisión temporal</th>
                    </tr>
                  </thead>
                  <tbody>
                    {#each meta.validacion_temporal as fila}
                      <tr>
                        <td>{fila.modelo}</td>
                        <td class="num">{num(fila.roc_auc_temporal)}</td>
                        <td class="num">{num(fila.f1_temporal)}</td>
                        <td class="num">{num(fila.recall_temporal)}</td>
                        <td class="num">{num(fila.precision_temporal)}</td>
                      </tr>
                    {/each}
                  </tbody>
                </table>
              </div>
            {/if}
          </div>
        </section>
      {/if}

      <p class="pie">
        Equipo ACA 1 · Aprendizaje Automático y Redes Neuronales · CUN, Especialización en
        Inteligencia Artificial · La interfaz Svelte consume la API de inferencia que carga el
        preprocesador y los tres modelos guardados por el notebook; ninguna cifra se calcula de
        nuevo en el navegador. La misma funcionalidad está disponible en la versión de Streamlit,
        con los mismos artefactos.
      </p>
    </main>
  </div>
</div>
