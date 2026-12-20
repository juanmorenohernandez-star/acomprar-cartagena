# -*- coding: utf-8 -*-
"""
¡A Comprar, Cartagena! - Genera la voz natural del Altavoz.
Usa la voz neuronal "Salomé" (español de Colombia) del servicio de voz en línea de Microsoft
a través del paquete libre edge-tts. Necesita internet y Python 3.
Guarda cada frase como voz_NOMBRE.mp3 en la misma carpeta donde está este archivo
(debe ser C:\\ACompraCartagena). Reemplaza los clips robóticos.
"""
import asyncio, os, sys

VOZ = "es-CO-SalomeNeural"     # otras opciones: es-CO-GonzaloNeural (hombre), es-MX-DaliaNeural
VELOCIDAD = "-4%"
TONO = "+0Hz"

FRASES = [
    ("bienvenida", "¡Bienvenidos al Centro Comercial Bahía Popa! ¡Ajá, a comprar se dijo!"),
    ("turno_blanco", "Turno de Blanco."),
    ("lista_blanco", "¡Blanco ya tiene todas sus compras! Corre, corre, para el parqueadero."),
    ("gana_blanco", "¡Blanco llegó al parqueadero y gana la partida! ¡Qué nota!"),
    ("turno_rojo", "Turno de Rojo."),
    ("lista_rojo", "¡Rojo ya tiene todas sus compras! Corre, corre, para el parqueadero."),
    ("gana_rojo", "¡Rojo llegó al parqueadero y gana la partida! ¡Qué nota!"),
    ("turno_azul", "Turno de Azul."),
    ("lista_azul", "¡Azul ya tiene todas sus compras! Corre, corre, para el parqueadero."),
    ("gana_azul", "¡Azul llegó al parqueadero y gana la partida! ¡Qué nota!"),
    ("turno_verde", "Turno de Verde."),
    ("lista_verde", "¡Verde ya tiene todas sus compras! Corre, corre, para el parqueadero."),
    ("gana_verde", "¡Verde llegó al parqueadero y gana la partida! ¡Qué nota!"),
    ("avanza_2", "Avanza hasta dos casillas."),
    ("avanza_3", "Avanza hasta tres casillas."),
    ("avanza_4", "Avanza hasta cuatro casillas."),
    ("avanza_5", "Avanza hasta cinco casillas."),
    ("avanza_6", "Avanza hasta seis casillas."),
    ("avanza_7", "Avanza hasta siete casillas."),
    ("avanza_8", "Avanza hasta ocho casillas."),
    ("avanza_9", "Avanza hasta nueve casillas."),
    ("avanza_10", "Avanza hasta diez casillas."),
    ("avanza_11", "Avanza hasta once casillas."),
    ("avanza_12", "Avanza hasta doce casillas."),
    ("banos", "Ve directo a los baños del primer piso."),
    ("cine", "¡Plan de cine! Tú y un amigo van a Cinema Murallas, y cada uno gana una ficha de comida."),
    ("mueve_amigo", "Avanza, y después pon el peón de otro jugador donde quieras."),
    ("jugueteria", "Avanza, y manda a otro jugador a la Juguetería La Popa."),
    ("heladeria", "Avanza, y manda a otro jugador a la Heladería El Muelle."),
    ("alarma", "¡Uy! Sonó la alarma de seguridad. Quédate quieto este turno."),
    ("todos_cajero", "¡Todo el mundo al cajero del segundo piso!"),
    ("oferta_01", "¡Atención, clientes! Ahora hay oferta en Sombreros El Corralito."),
    ("liq_01", "¡Atención! Sombreros El Corralito entró en liquidación."),
    ("oferta_02", "¡Atención, clientes! Ahora hay oferta en Arepa'e Huevo Express."),
    ("liq_02", "¡Atención! Arepa'e Huevo Express entró en liquidación."),
    ("oferta_03", "¡Atención, clientes! Ahora hay oferta en Parlantes La Champeta."),
    ("liq_03", "¡Atención! Parlantes La Champeta entró en liquidación."),
    ("oferta_04", "¡Atención, clientes! Ahora hay oferta en Zapatería Getsemaní."),
    ("liq_04", "¡Atención! Zapatería Getsemaní entró en liquidación."),
    ("oferta_05", "¡Atención, clientes! Ahora hay oferta en Óptica Bocagrande."),
    ("liq_05", "¡Atención! Óptica Bocagrande entró en liquidación."),
    ("oferta_06", "¡Atención, clientes! Ahora hay oferta en Cocadas de la Esquina."),
    ("liq_06", "¡Atención! Cocadas de la Esquina entró en liquidación."),
    ("oferta_07", "¡Atención, clientes! Ahora hay oferta en Boutique Palenquera."),
    ("liq_07", "¡Atención! Boutique Palenquera entró en liquidación."),
    ("oferta_08", "¡Atención, clientes! Ahora hay oferta en Joyería Esmeralda."),
    ("liq_08", "¡Atención! Joyería Esmeralda entró en liquidación."),
    ("oferta_09", "¡Atención, clientes! Ahora hay oferta en Papelería El Cabrero."),
    ("liq_09", "¡Atención! Papelería El Cabrero entró en liquidación."),
    ("oferta_10", "¡Atención, clientes! Ahora hay oferta en TecnoBahía."),
    ("liq_10", "¡Atención! TecnoBahía entró en liquidación."),
    ("oferta_11", "¡Atención, clientes! Ahora hay oferta en Juguetería La Popa."),
    ("liq_11", "¡Atención! Juguetería La Popa entró en liquidación."),
    ("oferta_12", "¡Atención, clientes! Ahora hay oferta en Deportes Manga."),
    ("liq_12", "¡Atención! Deportes Manga entró en liquidación."),
    ("oferta_13", "¡Atención, clientes! Ahora hay oferta en Librería Macondo."),
    ("liq_13", "¡Atención! Librería Macondo entró en liquidación."),
    ("oferta_14", "¡Atención, clientes! Ahora hay oferta en Perfumería Brisa Marina."),
    ("liq_14", "¡Atención! Perfumería Brisa Marina entró en liquidación."),
    ("oferta_15", "¡Atención, clientes! Ahora hay oferta en Cinema Murallas."),
    ("liq_15", "¡Atención! Cinema Murallas entró en liquidación."),
    ("oferta_16", "¡Atención, clientes! Ahora hay oferta en Heladería El Muelle."),
    ("liq_16", "¡Atención! Heladería El Muelle entró en liquidación."),
    ("oferta_17", "¡Atención, clientes! Ahora hay oferta en Hogar Cielo y Mar."),
    ("liq_17", "¡Atención! Hogar Cielo y Mar entró en liquidación."),
    ("oferta_18", "¡Atención, clientes! Ahora hay oferta en Mascotas La Ciénaga."),
    ("liq_18", "¡Atención! Mascotas La Ciénaga entró en liquidación."),
    ("compra_ok", "¡Listo! Gracias por su compra."),
    ("compra_sorpresa", "¡Sorpresa! Le cobramos precio de liquidación."),
    ("compra_agotado", "Uy, se acabó. Vuelva más tarde."),
    ("compra_fila", "¡Eche, qué fila tan larga! Mejor vuelva después."),
    ("compra_sistema", "Se cayó el sistema de la caja. Intente en otro turno."),
    ("cajero", "Retire su dinero. Gracias por usar el cajero."),
    ("cajero_poco", "Ya va mucho rato en el cajero: solo le damos veinte."),
    ("comida", "¡Qué rico! Con esa energía avanzas tres casillas más.")
]

async def main():
    carpeta = os.path.dirname(os.path.abspath(__file__))
    log = open(os.path.join(carpeta, "registro_voz.txt"), "w", encoding="utf-8")
    def anota(t):
        print(t); log.write(t + "\n"); log.flush()
    anota(f"Carpeta de destino: {carpeta}")
    anota(f"Python: {sys.version.split()[0]}")
    try:
        import edge_tts
        anota(f"edge-tts: {getattr(edge_tts, '__version__', 'instalado')}")
    except ImportError:
        anota("ERROR: falta edge-tts. Instálalo con:  python -m pip install edge-tts")
        input("Presiona Enter para cerrar..."); sys.exit(1)
    try:
        import imageio_ffmpeg, subprocess
        FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
        anota("Convertidor de audio: listo")
    except Exception as e:
        anota(f"ERROR: falta el convertidor de audio ({e}). Instálalo con:  python -m pip install imageio-ffmpeg")
        input("Presiona Enter para cerrar..."); sys.exit(1)

    def convertir(origen, destino):
        """TTS reproduce mal el mp3 de 24 kHz mono: se pasa a 44,1 kHz estéreo."""
        r = subprocess.run([FFMPEG, "-y", "-loglevel", "error", "-i", origen, "-ar", "44100", "-ac", "2",
                            "-codec:a", "libmp3lame", "-b:a", "160k", destino], capture_output=True, text=True)
        if r.returncode != 0 or not os.path.exists(destino) or os.path.getsize(destino) < 1000:
            raise RuntimeError("no se pudo convertir: " + (r.stderr or "")[-200:])

    # la campanita también al formato estándar
    camp = os.path.join(carpeta, "voz_campana.mp3")
    if os.path.exists(camp):
        try:
            convertir(camp, camp + ".tmp.mp3"); os.replace(camp + ".tmp.mp3", camp); anota("voz_campana.mp3 convertida")
        except Exception as e:
            anota(f"   ERROR convirtiendo la campana: {e}")
    ok = 0
    for i, (nombre, texto) in enumerate(FRASES, 1):
        destino = os.path.join(carpeta, f"voz_{nombre}.mp3")
        temporal = destino + ".descarga.mp3"
        convertido = destino + ".44k.mp3"
        for intento in range(3):
            try:
                await edge_tts.Communicate(texto, VOZ, rate=VELOCIDAD, pitch=TONO).save(temporal)
                if os.path.getsize(temporal) < 1000:
                    raise RuntimeError("el audio llegó vacío")
                convertir(temporal, convertido)
                os.replace(convertido, destino)        # reemplaza la voz anterior
                os.remove(temporal)
                ok += 1
                anota(f"[{i:2d}/{len(FRASES)}] OK  voz_{nombre}.mp3  ->  {texto}")
                break
            except Exception as e:
                anota(f"   ERROR en {nombre} (intento {intento + 1}): {type(e).__name__}: {e}")
                await asyncio.sleep(2)
    anota("")
    anota(f"Listo: {ok} de {len(FRASES)} frases generadas en {carpeta}")
    if ok < len(FRASES):
        anota("Hubo errores: mándale a Claude una foto de esta ventana o el archivo registro_voz.txt")
    else:
        anota("Ahora cierra TTS, borra Documentos\\My Games\\Tabletop Simulator\\Mods\\Audio y vuelve a cargar la partida.")
    log.close()

asyncio.run(main())
