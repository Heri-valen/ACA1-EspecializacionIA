<script>
  // Número que se aproxima a su valor con una curva de salida (count-up).
  // Se usa en las métricas del resultado; si el sistema pide menos movimiento,
  // muestra el valor final de inmediato.
  let { valor = 0, decimales = 1, prefijo = '', sufijo = '', duracion = 750 } = $props()

  let mostrado = $state(0)

  $effect(() => {
    const destino = Number(valor) || 0
    const reducir = typeof window !== 'undefined' &&
      window.matchMedia('(prefers-reduced-motion: reduce)').matches
    if (reducir || duracion <= 0) {
      mostrado = destino
      return
    }
    const desde = mostrado
    if (desde === destino) return
    const inicio = performance.now()
    let raf = 0
    const paso = (t) => {
      const k = Math.min(1, (t - inicio) / duracion)
      const suave = 1 - Math.pow(1 - k, 3) // easeOutCubic
      mostrado = desde + (destino - desde) * suave
      if (k < 1) raf = requestAnimationFrame(paso)
    }
    raf = requestAnimationFrame(paso)
    return () => cancelAnimationFrame(raf)
  })

  const texto = $derived(
    `${prefijo}${decimales === 0 ? Math.round(mostrado) : mostrado.toFixed(decimales)}${sufijo}`
  )
</script>

<span class="tabular-nums">{texto}</span>
