from chatterbot import ChatBot, constants
from chatterbot.trainers import ListTrainer
from chatterbot.languages import SPA
import spacy

# ── Setup ──────────────────────────────────────────────────────────────
constants.DEFAULT_LANGUAGE_TO_SPACY_MODEL_MAP['es'] = 'es_core_news_md'

nlp = spacy.load('es_core_news_md')
print(f"✅ Modelo cargado: {nlp.meta['name']} - {nlp.meta['lang']}")

chat = ChatBot(
    "TecNM Lerdo Bot",
    tagger_language=SPA,
    preprocessors=['chatterbot.preprocessors.clean_whitespace'],
    read_only=False
)

# ── Menús ──────────────────────────────────────────────────────────────
menu_opciones = {
    "1": "¿Qué carreras ofrecen?",
    "2": "¿Cómo es el proceso de admisión?",
    "3": "¿Cuánto cuesta la inscripción?",
    "4": "¿Dónde están ubicados?",
    "5": "¿Cuáles son las fechas importantes?",
}

carreras_opciones = {
    "1": "Háblame de Ingeniería en Sistemas Computacionales",
    "2": "Háblame de Ingeniería Industrial",
    "3": "Háblame de Ingeniería Electrónica",
    "4": "Háblame de Ingeniería Electromecánica",
    "5": "Háblame de Ingeniería Ambiental",
    "6": "Háblame de Ingeniería en Gestión Empresarial",
    "7": "Háblame de Ingeniería Informática",
    "8": "Háblame de Ingeniería en Sistemas Automotrices",
}

def mostrar_menu():
    print("\n╔══════════════════════════════════════╗")
    print("║   🎓 TecNM Lerdo - Asistente Virtual  ║")
    print("╚══════════════════════════════════════╝")
    print("¿Sobre qué tema quieres saber?")
    print("  1. 📚 Carreras disponibles")
    print("  2. 📝 Proceso de admisión")
    print("  3. 💰 Costos y becas")
    print("  4. 📍 Ubicación y contacto")
    print("  5. 🗓️  Fechas importantes")
    print("  6. ✍️  Escribir mi propia pregunta")
    print("  0. 🚪 Salir")

def mostrar_submenu_carreras():
    print("\n¿Sobre cuál carrera quieres saber más?")
    print("  1. 💻 Ing. en Sistemas Computacionales")
    print("  2. 🏭 Ing. Industrial")
    print("  3. ⚡ Ing. Electrónica")
    print("  4. ⚙️  Ing. Electromecánica")
    print("  5. 🌿 Ing. Ambiental")
    print("  6. 📊 Ing. en Gestión Empresarial")
    print("  7. 🖥️  Ing. Informática")
    print("  8. 🚗 Ing. en Sistemas Automotrices")
    print("  0. 🔙 Regresar al menú principal")


# ── Entrenamiento Principal ────────────────────────────────────────────
trainer = ListTrainer(chat)

# Saludos
trainer.train([
    "Hola",
    "¡Hola! Bienvenido al asistente del TecNM Lerdo. ¿En qué puedo ayudarte?",
    "Buenos días",
    "¡Buenos días! ¿En qué te puedo ayudar?",
    "Buenas tardes",
    "¡Buenas tardes! ¿Cómo puedo orientarte?",
])

# Despedidas
trainer.train([
    "Adiós",
    "Hasta luego, que tengas un excelente día.",
    "Nos vemos",
    "¡Hasta pronto!",
    "Gracias",
    "De nada, estoy para servirte. ¡Hasta luego!",
])

# Información del bot
trainer.train([
    "¿Cómo te llamas?",
    "Soy el asistente virtual del TecNM Campus Lerdo.",
    "¿Quién eres?",
    "Soy un asistente virtual creado para orientarte sobre el TecNM Campus Lerdo.",
])

# Carreras disponibles
trainer.train([
    "¿Qué carreras ofrecen?",
    "Ofrecemos las siguientes carreras:\n- Ing. en Sistemas Automotrices\n- Ing. en Gestión Empresarial\n- Ing. Ambiental\n- Ing. Informática\n- Ing. Electromecánica\n- Ing. Electrónica\n- Ing. Industrial\n- Ing. en Sistemas Computacionales",
])

# Admisión
trainer.train([
    "¿Cómo es el proceso de admisión?",
    "Para admisión debes: 1) Registrarte en línea, 2) Presentar examen de admisión, 3) Entregar documentación. Más info en: https://www.lerdo.tecnm.mx",
])

# Costos
trainer.train([
    "¿Cuánto cuesta la inscripción?",
    "El costo de inscripción varía cada semestre. Consulta los montos actualizados en: https://www.lerdo.tecnm.mx o acude a oficinas escolares.",
])

# Ubicación
trainer.train([
    "¿Dónde están ubicados?",
    "Estamos en Lerdo, Durango.\nAv. Tecnológico N° 1555-Km. 14.5, Placido Domingo, 35150 Lerdo, Dgo.\nTeléfono: +52 871 725 5802",
])

# Fechas importantes
trainer.train([
    "¿Cuáles son las fechas importantes?",
    "Las fechas de inscripción, exámenes y eventos se publican en: https://www.lerdo.tecnm.mx",
])


# ── Entrenamiento por Carrera ──────────────────────────────────────────

# Ing. en Sistemas Automotrices
trainer.train([
    "Háblame de Ingeniería en Sistemas Automotrices",
    "La Ing. en Sistemas Automotrices forma profesionales en diseño, desarrollo y mantenimiento de sistemas automotrices. Se estudian motores, transmisiones, control de vehículos y automatización.",
])
trainer.train([
    "¿Cuál es el plan de estudios de Ing. en Sistemas Automotrices?",
    "Puedes ver y descargar la retícula en: https://www.lerdo.tecnm.mx/ing-en-sistemas-automotrices/reticula-isau-2013-240-anio-2026",
])

# Ing. en Gestión Empresarial
trainer.train([
    "Háblame de Ingeniería en Gestión Empresarial",
    "La Ing. en Gestión Empresarial forma profesionales para la gestión e innovación de procesos empresariales, diseño de sistemas estratégicos de negocios y optimización de recursos en entornos globales.",
])
trainer.train([
    "¿Cuál es el plan de estudios de Ing. en Gestión Empresarial?",
    "Puedes ver y descargar el plan en: https://www.lerdo.tecnm.mx/ing-en-gestion-empresarial/plan-de-estudios-igem-2009-201",
])

# Ing. Ambiental
trainer.train([
    "Háblame de Ingeniería Ambiental",
    "La Ing. Ambiental forma profesionistas éticos y analíticos para identificar y proponer soluciones a problemas ambientales, buscando la protección, conservación y mejoramiento del ambiente bajo un marco legal.",
])
trainer.train([
    "¿Cuál es el plan de estudios de Ing. Ambiental?",
    "Puedes consultar el plan de estudios en: https://www.lerdo.tecnm.mx/ing-ambiental",
])

# Ing. Informática
trainer.train([
    "Háblame de Ingeniería Informática",
    "La Ing. Informática forma expertos en desarrollo de software, administración de sistemas y tecnologías de información aplicadas a la solución de problemas empresariales.",
])
trainer.train([
    "¿Cuál es el plan de estudios de Ing. Informática?",
    "Puedes consultar el plan de estudios en: https://www.lerdo.tecnm.mx/ing-informatica",
])

# Ing. Electromecánica
trainer.train([
    "Háblame de Ingeniería Electromecánica",
    "La Ing. Electromecánica integra conocimientos de electricidad y mecánica para el diseño, operación y mantenimiento de sistemas industriales automatizados.",
])
trainer.train([
    "¿Cuál es el plan de estudios de Ing. Electromecánica?",
    "Puedes consultar el plan de estudios en: https://www.lerdo.tecnm.mx/ing-electromecanica",
])

# Ing. Electrónica
trainer.train([
    "Háblame de Ingeniería Electrónica",
    "La Ing. Electrónica forma ingenieros capaces de diseñar, desarrollar y mantener sistemas electrónicos para la industria, telecomunicaciones y automatización.",
])
trainer.train([
    "¿Cuál es el plan de estudios de Ing. Electrónica?",
    "Puedes consultar el plan de estudios en: https://www.lerdo.tecnm.mx/ing-electronica",
])

# Ing. Industrial
trainer.train([
    "Háblame de Ingeniería Industrial",
    "La Ing. Industrial optimiza procesos productivos, recursos humanos y sistemas de manufactura para mejorar la eficiencia y productividad en empresas.",
])
trainer.train([
    "¿Cuál es el plan de estudios de Ing. Industrial?",
    "Puedes consultar el plan de estudios en: https://www.lerdo.tecnm.mx/ing-industrial",
])

# Ing. en Sistemas Computacionales
trainer.train([
    "Háblame de Ingeniería en Sistemas Computacionales",
    "La Ing. en Sistemas Computacionales forma profesionales en desarrollo de software, redes, bases de datos e inteligencia artificial aplicada.",
])
trainer.train([
    "¿Cuál es el plan de estudios de Ing. en Sistemas Computacionales?",
    "Puedes consultar el plan de estudios en: https://www.lerdo.tecnm.mx/ing-en-sistemas-computacionales",
])

print("✅ Entrenamiento completado\n")


# ── Bucle Principal ────────────────────────────────────────────────────
while True:
    try:
        mostrar_menu()
        user_input = input("\nTú: ").strip()

        # Salir
        if user_input == "0" or user_input.lower() in ['salir', 'exit', 'adios', 'adiós']:
            print("\nBot: ¡Hasta luego! 👋")
            break

        # Opción 1: Submenú de carreras
        elif user_input == "1":
            print("\nBot: Ofrecemos las siguientes carreras:")
            print("  - Ing. en Sistemas Computacionales")
            print("  - Ing. Industrial")
            print("  - Ing. Electrónica")
            print("  - Ing. Electromecánica")
            print("  - Ing. Ambiental")
            print("  - Ing. en Gestión Empresarial")
            print("  - Ing. Informática")
            print("  - Ing. en Sistemas Automotrices")

            mostrar_submenu_carreras()
            sub_input = input("\nTú: ").strip()

            if sub_input == "0":
                pass  # Regresa al menú principal
            elif sub_input in carreras_opciones:
                pregunta = carreras_opciones[sub_input]
                bot_response = chat.get_response(pregunta)
                print(f"\nBot: {bot_response}")

                # Preguntar si quiere ver el plan de estudios
                print("\n¿Deseas ver el plan de estudios? (s/n)")
                ver_plan = input("Tú: ").strip().lower()
                if ver_plan == "s":
                    pregunta_plan = pregunta.replace("Háblame de", "¿Cuál es el plan de estudios de") + "?"
                    plan_response = chat.get_response(pregunta_plan)
                    print(f"\nBot: {plan_response}")
            else:
                print("\nBot: Opción no válida, regresando al menú principal.")

        # Opciones 2-5: respuesta directa del bot
        elif user_input in menu_opciones:
            pregunta = menu_opciones[user_input]
            bot_response = chat.get_response(pregunta)
            print(f"\nBot: {bot_response}")

        # Opción 6: pregunta libre
        elif user_input == "6":
            pregunta_libre = input("\nEscribe tu pregunta: ").strip()
            bot_response = chat.get_response(pregunta_libre)
            print(f"\nBot: {bot_response}")

        # Texto libre directo (sin elegir opción del menú)
        else:
            bot_response = chat.get_response(user_input)
            print(f"\nBot: {bot_response}")

    except KeyboardInterrupt:
        print("\n\nBot: ¡Hasta pronto! 👋")
        break
    except Exception as e:
        print(f"\n⚠️  Error: {e}")
        break