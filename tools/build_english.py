"""Build the English static pages from the Spanish source pages.

Run from the repository root: python3 tools/build_english.py
Requires lxml. The script fails when a visible Spanish string lacks a translation.
"""
from pathlib import Path
from lxml import html

PAGES = ("index", "support", "privacy", "terms")
PAIRS = """
SafeVR | Simulador VR de seguridad industrial y EPP|||SafeVR | Industrial safety and PPE training in VR
SafeVR | Seguridad industrial en VR|||SafeVR | Industrial safety in VR
SafeVR de C&S VR Lab: simulador de seguridad industrial en realidad virtual: inducción, EPP, prevención de riesgos, inspección y logística en Meta Quest. Proyecto en desarrollo.|||SafeVR by C&S VR Lab: an industrial safety simulator in virtual reality for induction, PPE, risk prevention, inspection and logistics on Meta Quest. Project in development.
SafeVR, identidad visual industrial|||SafeVR industrial visual identity
Política de privacidad | SafeVR|||Privacy policy | SafeVR
Soporte externo | SafeVR|||External support | SafeVR
Términos de servicio | SafeVR|||Terms of service | SafeVR
Proyecto|||Project
Experiencia|||Experience
Prácticas|||Training
Recorrido|||Explore
Galería|||Gallery
Tecnología|||Technology
Manuales|||Manuals
Soporte|||Support
C&S VR LAB / SEGURIDAD INDUSTRIAL|||C&S VR LAB / INDUSTRIAL SAFETY
Entrenamiento industrial en realidad virtual.|||Industrial training in virtual reality.
Inducción, preparación de EPP, prevención de riesgos y prácticas de inspección y logística.|||Induction, PPE preparation, risk prevention, inspection and logistics training.
Conocer SafeVR ↘|||Explore SafeVR ↘
● Proyecto en desarrollo|||● Project in development
Captura del simulador en Unity · No es un render promocional.|||Screenshot from the Unity simulator · Not a promotional render.
RECORRIDO INTERACTIVO|||INTERACTIVE TOUR
Explorá el predio de SafeVR.|||Explore the SafeVR site.
Tocá los pictogramas sobre el mapa. Las posiciones interiores son orientativas; los incidentes son ejemplos de entrenamiento.|||Select the icons on the map. Indoor positions are approximate; incidents are training examples.
Ingreso|||Entrance
Recepción|||Reception
Pañol|||Equipment room
Inspección|||Inspection
Control de acceso|||Access control
Carga y logística|||Loading and logistics
Nave industrial|||Industrial building
Tanque|||Tank
Pasarela|||Walkway
Incidentes|||Incidents
Vista general ↗|||Overview ↗
Capturas originales del entorno de Unity. Seleccioná nuevamente un pictograma para cerrar su ficha.|||Original screenshots from the Unity environment. Select an icon again to close its details.
01 / INDUCCIÓN|||01 / INDUCTION
Una visita industrial guiada.|||A guided industrial visit.
El guía virtual acompaña al participante desde el ingreso hasta recepción. La credencial y el DNI son simulados; no se captura el documento real. El recorrido incorpora destinos de teleport, plano de planta, tablet móvil y consignas de trabajo.|||The virtual guide accompanies participants from the entrance to reception. The badge and ID are simulated; no real identity document is captured. The visit includes teleport destinations, a floor plan, a mobile tablet and work instructions.
El objetivo es practicar decisiones y procedimientos de seguridad en un entorno industrial virtual, sin sustituir la capacitación práctica.|||The goal is to practice safety decisions and procedures in a virtual industrial setting without replacing hands-on training.
Recepción · Artbook de desarrollo|||Reception · Development artbook
02 / EQUIPAMIENTO|||02 / EQUIPMENT
Preparación, inspección y rezago.|||Preparation, inspection and disposal.
Doce tipos de elementos de protección personal, manipulación con Meta Interaction SDK, colocación por zonas corporales estimadas y alternativa mediante botones. La tablet representa el equipamiento en un espejo virtual; los guantes también cambian la apariencia de las manos.|||Twelve types of personal protective equipment, handled with Meta Interaction SDK, are placed in estimated body zones, with buttons as an alternative. The tablet shows the equipment in a virtual mirror; gloves also change how the hands look.
El ejercicio contempla revisión de muestras, defectos, descarte en contenedor rojo, reposición y confirmaciones de ajuste. No mide ajuste físico real ni utiliza seguimiento ocular.|||The exercise includes sample inspection, defects, disposal in a red bin, replacement and fit confirmations. It does not measure actual physical fit or use eye tracking.
Mi equipo en la tablet · Artbook de desarrollo|||My equipment on the tablet · Development artbook
03 / CONTROL DE ACCESO|||03 / ACCESS CONTROL
El molinete es un control intermedio.|||The turnstile is an intermediate checkpoint.
El arco contrasta el equipamiento con la orden asignada y comunica el estado de espera, revisión o autorización. La tablet explica los errores y permite corregirlos antes de pasar a la nave.|||The gate compares the selected equipment with the assigned work order and displays a waiting, review or authorized status. The tablet explains errors so participants can correct them before entering the industrial building.
El registro y la autorización son virtuales: no controlan accesos físicos reales.|||Registration and authorization are virtual; they do not control access to a real facility.
Validación y control de acceso · Artbook de desarrollo|||Validation and access control · Development artbook
04 / PREVENCIÓN|||04 / PREVENTION
Identificar, reportar y decidir.|||Identify, report and decide.
La inspección del depósito contempla escenarios sin incidente y casos de inundación, obstrucciones, chispas, vapor, fugas, humo e incendio. Se pueden reportar categorías de hallazgo y capturar fotografías virtuales temporales cuando el ejercicio lo permite.|||Warehouse inspection includes incident-free scenarios and cases involving flooding, obstructions, sparks, steam, leaks, smoke and fire. Participants can report categories of findings and take temporary virtual photos when the exercise allows it.
La decisión de iniciar, suspender o evacuar forma parte de una evaluación con hoja de análisis de trabajo seguro (ATS) simulada. Las reglas y ponderaciones requieren revisión de Higiene y Seguridad; no constituyen un ATS reglamentario.|||The decision to start, suspend or evacuate is part of an assessment using a simulated job safety analysis (JSA) sheet. The rules and scoring require review by occupational health and safety specialists; this is not a regulatory JSA.
Estación de inspección · Artbook de desarrollo|||Inspection station · Development artbook
05 / ÓRDENES DE TRABAJO|||05 / WORK ORDERS
Seis órdenes de entrenamiento.|||Six training work orders.
Diez órdenes de entrenamiento.|||Ten training work orders.
Soldadura en altura|||Welding at height
Preparación y controles previos de la orden.|||Preparation and checks before the work order.
Mantenimiento eléctrico|||Electrical maintenance
Selección de EPP y evaluación previa.|||PPE selection and preliminary assessment.
Operaciones químicas|||Chemical operations
Preparación y detector multigás simulado.|||Preparation and simulated multi-gas detector.
Inspección aérea interior|||Indoor aerial inspection
Práctica de vuelo y fotografía en nave.|||Flight and photography practice inside the building.
Inspección aérea exterior|||Outdoor aerial inspection
Práctica de vuelo y fotografía en predio.|||Flight and photography practice on site.
Logística|||Logistics
Preparación de pedidos y colocación de cajas.|||Order picking and box placement.
Tanque|||Tank
Inspección de protecciones y baliza del tanque.|||Inspection of the tank guards and warning beacon.
Autoelevador|||Forklift
Reconocimiento de mandos y entrega de un pallet.|||Controller familiarization and pallet delivery.
Extintor|||Fire extinguisher
Simulacro de respuesta ante un incidente.|||Simulated incident response.
Inspección de antena|||Antenna inspection
Tercera ruta de inspección con dron.|||Third drone inspection route.
Las diez órdenes comparten recepción, selección de EPP y evaluación previa. Nueve incluyen una práctica posterior; la orden química concluye con la evaluación previa. Las funciones documentadas en Unity requieren validación de interacción y rendimiento en Quest.|||All ten work orders share reception, PPE selection and preliminary assessment. Nine include a follow-up exercise; the chemical work order ends after the preliminary assessment. The features documented in Unity require interaction and performance validation on Quest.
Las órdenes A, B y C se centran en la preparación y evaluación previa; no se afirma que incluyan ejecución completa de soldadura, electricidad o tareas químicas. D1, D2 y L incorporan módulos de práctica descritos en la documentación de desarrollo.|||Orders A, B and C focus on preparation and preliminary assessment; they do not claim to include full execution of welding, electrical or chemical work. D1, D2 and L include practice modules described in the development documentation.
06 / INSPECCIÓN Y LOGÍSTICA|||06 / INSPECTION AND LOGISTICS
Prácticas específicas.|||Focused training modules.
Los módulos de dron interior y exterior incluyen mando RTF virtual, cámara, telemetría, captura de objetivos y evaluación de colisiones y pérdida de contacto visual estimado. Se simulan condiciones de señal y ambiente.|||The indoor and outdoor drone modules include a virtual ready-to-fly controller, camera, telemetry, target capture and assessment of collisions and estimated loss of visual contact. Signal and environmental conditions are simulated.
En logística se practica la preparación de pedidos colocando cajas en posiciones indicadas. Estas tareas pueden integrarse a la visita o iniciarse como prácticas rápidas.|||In logistics, participants practice picking orders by placing boxes in marked positions. These tasks can be part of the visit or launched as quick exercises.
Funciones documentadas con pruebas en Play Mode; pendientes de verificación de interacción y rendimiento en Quest.|||Features documented through Play Mode tests; interaction and performance on Quest still require verification.
Vista aérea del predio industrial · Artbook de desarrollo|||Aerial view of the industrial site · Development artbook
07 / SIMULACIÓN SENSORIAL|||07 / SENSORY SIMULATION
Un entorno configurable.|||A configurable environment.
Horario, clima, iluminación y frecuencia de incidentes permiten variar las sesiones. La simulación incluye efectos periféricos de gafas y respirador, atenuación de ambiente con protectores auditivos y detector multigás con autodiagnóstico, alarmas y batería simulados.|||Time of day, weather, lighting and incident frequency can vary between sessions. The simulation includes peripheral effects from goggles and a respirator, ambient sound attenuation from hearing protectors, and a multi-gas detector with simulated self-test, alarms and battery.
No representa mediciones atmosféricas reales ni certifica la capacidad protectora de los EPP.|||It does not represent real atmospheric measurements or certify the protective performance of PPE.
Estación de equipos rígidos · Artbook de desarrollo|||Hard equipment station · Development artbook
08 / EVALUACIÓN|||08 / ASSESSMENT
Aprender de las decisiones.|||Learn from decisions.
El resultado reúne la preparación de EPP, hallazgos, respuestas de la hoja ATS simulada y decisión final. En órdenes con ejecución se combina la evaluación previa con el resultado de la práctica. El reinicio permite repetir el entrenamiento con nuevas condiciones.|||The result combines PPE preparation, findings, answers on the simulated JSA sheet and the final decision. For work orders with an execution module, the preliminary assessment is combined with the practice result. Participants can restart training under new conditions.
Las fotografías y resultados descritos se mantienen temporalmente durante la sesión. Las ponderaciones son provisionales y requieren validación pedagógica.|||The described photos and results are kept temporarily during the session. Scoring is provisional and requires educational validation.
Recorrido del pañol · Artbook de desarrollo|||Equipment room tour · Development artbook
VIDEO / DESARROLLO ACTUAL|||VIDEO / CURRENT DEVELOPMENT
SafeVR en acción.|||SafeVR in action.
Recorridos y prácticas del simulador.|||Simulator visits and training exercises.
Portada del video de visitas de SafeVR|||Cover image for the SafeVR visits video
Portada del video de tareas de SafeVR|||Cover image for the SafeVR tasks video
SafeVR: evaluación de la visita.|||SafeVR: visit assessment.
Demostración del prototipo y de la evaluación del participante.|||Demonstration of the prototype and participant assessment.
Reproducir evaluación|||Play assessment video
Video de evaluación · 12,9 MB aproximadamente. Se descarga únicamente al pulsar reproducir; puede consumir datos móviles.|||Assessment video · Approximately 12.9 MB. It downloads only when you press play; mobile data charges may apply.
MÁS VIDEOS|||MORE VIDEOS
Visitas y tareas de SafeVR.|||SafeVR visits and tasks.
Se carga el reproductor de YouTube únicamente al pulsar reproducir.|||The YouTube player loads only when you press play.
Safe VR — Visitas|||Safe VR — Visits
Safe VR — Tareas|||Safe VR — Tasks
Reproducir visitas|||Play visits
Reproducir tareas|||Play tasks
▶ Reproducir visitas|||▶ Play visits
▶ Reproducir tareas|||▶ Play tasks
Abrir en YouTube ↗|||Open on YouTube ↗
Activá JavaScript para cargar el video.|||Enable JavaScript to load the video.
09 / GALERÍA|||09 / GALLERY
El entorno de SafeVR.|||The SafeVR environment.
Capturas de Unity y vistas de modelos 3D extraídas del artbook. Seleccioná una imagen para ampliarla. No se utilizan recreaciones generativas del entorno.|||Unity screenshots and 3D model views from the artbook. Select an image to enlarge it. The environment is not represented with generated imagery.
Llegada y bienvenida · Artbook de desarrollo|||Arrival and welcome · Development artbook
Recepción del predio · Artbook de desarrollo|||Site reception · Development artbook
Pañol industrial · Artbook de desarrollo|||Industrial equipment room · Development artbook
Equipamiento rígido · Artbook de desarrollo|||Hard equipment · Development artbook
Equipamiento blando · Artbook de desarrollo|||Soft equipment · Development artbook
Tablet y espejo virtual · Artbook de desarrollo|||Tablet and virtual mirror · Development artbook
Mesa de inspección y rezago · Artbook de desarrollo|||Inspection and disposal table · Development artbook
Arco de validación y molinete · Artbook de desarrollo|||Validation gate and turnstile · Development artbook
Taller de trabajo · Artbook de desarrollo|||Workshop · Development artbook
Pasarela industrial · modelo 3D · Artbook de desarrollo|||Industrial walkway · 3D model · Development artbook
Lector, semáforo y botonera · modelos 3D · Artbook de desarrollo|||Reader, signal light and buttons · 3D models · Development artbook
Vista aérea del entorno · Artbook de desarrollo|||Aerial view of the environment · Development artbook
10 / TECNOLOGÍA|||10 / TECHNOLOGY
Diseñado para VR standalone.|||Designed for standalone VR.
Desarrollo en Unity con Meta XR SDK, orientado a Meta Quest 3S, con interacciones mediante manos y controladores, interfaces dentro del entorno y locomoción confortable.|||Developed in Unity with Meta XR SDK for Meta Quest 3S, with hand and controller interactions, in-world interfaces and comfortable locomotion.
Plataforma objetivo|||Target platform
Motor de desarrollo|||Development engine
Objetivo técnico, pendiente de validación|||Technical target, pending validation
12 familias de EPP|||12 PPE categories
Catálogo de entrenamiento|||Training catalog
11 / CONTACTO|||11 / CONTACT
Consultas y soporte|||Questions and support
Enviá comentarios, consultas o reportes sobre SafeVR.|||Send feedback, questions or issue reports about SafeVR.
Abrir soporte externo ↗|||Open external support ↗
Entrenamiento inmersivo en seguridad industrial.|||Immersive industrial safety training.
Política de privacidad|||Privacy policy
Soporte externo|||External support
Términos de servicio|||Terms of service
INFORMACIÓN LEGAL / PRIVACY POLICY|||LEGAL INFORMATION / PRIVACY POLICY
Versión preliminar · 4 de diciembre de 2026. Debe ser aprobada por el responsable institucional y contrastada con la build efectiva antes de una publicación comercial o envío a revisión.|||Preliminary version · December 4, 2026. The responsible organization must approve it and verify it against the actual build before commercial release or submission for review.
1. Responsable y alcance|||1. Controller and scope
Esta política corresponde exclusivamente a SafeVR, proyecto de C&S Comunicación y Sistemas S.A., Argentina. Contacto de privacidad:|||This policy applies exclusively to SafeVR, a project by C&S Comunicación y Sistemas S.A., Argentina. Privacy contact:
2. Datos de la aplicación VR|||2. VR application data
SafeVR se diseña para procesar las entradas necesarias para la interacción virtual, como poses del visor, manos o controladores, y estados del ejercicio. El alcance previsto es procesamiento local durante la sesión; no se ha confirmado aún si la versión distribuida conserva reportes, usa servicios de plataforma o transmite telemetría. Esta política deberá actualizarse con los datos efectivamente tratados, sus destinos, finalidad y conservación antes de distribuir esa versión. No se afirma que la aplicación final no recolecte datos sin una auditoría de la build.|||SafeVR is designed to process the inputs needed for virtual interaction, such as headset, hand or controller poses and exercise states. The intended scope is local processing during the session; it has not yet been confirmed whether the distributed version stores reports, uses platform services or transmits telemetry. This policy must be updated to reflect the data actually processed, its recipients, purposes and retention before that version is distributed. We do not claim that the final application collects no data without auditing the build.
3. Sitio web y soporte|||3. Website and support
Este sitio estático no incorpora formularios enviados a un servidor propio, cookies de seguimiento ni herramientas de analítica añadidas por SafeVR. El formulario compone un texto en el navegador y permite copiarlo, guardarlo o abrir el cliente de correo. No envía información automáticamente. Si decidís enviar un correo, recibiremos los datos que incluyas voluntariamente, como dirección de respuesta, descripción, versión de la aplicación y modelo de visor. Se utilizarán para responder y gestionar la consulta o incidencia.|||This static website has no forms submitted to our own server, tracking cookies or analytics tools added by SafeVR. The form composes text in your browser and lets you copy or save it, or open your email client. It does not send information automatically. If you choose to send an email, we receive the information you voluntarily provide, such as your reply address, description, application version and headset model. We use it to respond to and manage your request or issue.
4. Servicios de terceros|||4. Third-party services
El alojamiento mediante GitHub Pages y los servicios de correo y Meta pueden tratar datos conforme a sus propias políticas. Consultá la|||GitHub Pages hosting, email services and Meta may process data under their respective policies. See the
política de GitHub|||GitHub privacy policy
y la|||and the
política de Meta|||Meta privacy policy
. No se incorporan scripts externos de analítica en este sitio. La página principal incluye dos videos de YouTube con portadas alojadas aquí. El reproductor externo se carga únicamente al pulsar reproducir; YouTube puede tratar datos conforme a su política de privacidad.|||. No external analytics scripts are included on this site. The home page includes two YouTube videos with cover images hosted here. The external player loads only when you press play; YouTube may process data under its privacy policy.
5. Conservación y seguridad|||5. Retention and security
Los correos de soporte se conservarán durante el tiempo necesario para gestionar la consulta y cumplir obligaciones aplicables. El plazo y las medidas de conservación de eventuales datos de la app deben definirse antes de su publicación. Evitá enviar contraseñas, datos médicos, identificadores de clientes o información confidencial.|||Support emails are retained for as long as necessary to handle the request and comply with applicable obligations. The retention period and safeguards for any application data must be defined before release. Avoid sending passwords, medical data, client identifiers or confidential information.
6. Derechos y eliminación de datos|||6. Rights and data deletion
Podés solicitar acceso, rectificación o eliminación de datos personales tratados por el responsable escribiendo a|||You can request access to, correction of or deletion of personal data processed by the controller by writing to
, con el asunto “SafeVR – Solicitud de privacidad”. Indicá los datos o el reporte al que se refiere tu solicitud sin incluir credenciales. Se gestionará conforme a la normativa aplicable y a las obligaciones de conservación que correspondan.|||, with the subject “SafeVR – Privacy request”. Identify the data or report concerned without including credentials. Your request will be handled under applicable law and relevant retention obligations.
7. Cambios y contacto|||7. Changes and contact
La política se actualizará cuando cambie el tratamiento de datos o el alcance de SafeVR. Para consultas, utilizá el contacto anterior o la|||This policy will be updated if SafeVR's data processing or scope changes. For questions, use the contact above or the
página de soporte|||support page
EXTERNAL SUPPORT / VR LAB|||EXTERNAL SUPPORT / VR LAB
Soporte SafeVR|||SafeVR support
Generá un reporte para enviar al equipo de desarrollo. También podés escribir directamente a|||Prepare a report to send to the development team. You can also write directly to
El reporte se prepara localmente. No se envía hasta que lo hagas desde tu correo. Si tu dispositivo no tiene cliente de correo configurado, copiá el reporte o guardalo como TXT y envialo manualmente.|||The report is prepared locally. It is not sent until you send it from your email client. If your device has no email client set up, copy or save the report as TXT and send it manually.
Tipo de consulta|||Request type
Consulta general|||General question
Reporte de falla|||Bug report
Sugerencia|||Suggestion
Problema de instalación|||Installation issue
Accesibilidad|||Accessibility
Versión de SafeVR|||SafeVR version
Dispositivo|||Device
Otro / no aplica|||Other / not applicable
Correo de respuesta (opcional)|||Reply email (optional)
Asunto|||Subject
Descripción|||Description
Pasos para reproducir (opcional)|||Steps to reproduce (optional)
No incluyas contraseñas, datos sensibles ni información confidencial. Consultá nuestra|||Do not include passwords, sensitive data or confidential information. Read our
política de privacidad|||privacy policy
Generar reporte|||Prepare report
Reporte preparado|||Report prepared
Texto del reporte|||Report text
Abrir correo|||Open email
Copiar reporte|||Copy report
Guardar TXT|||Save TXT
DOCUMENTACIÓN / PDF|||DOCUMENTATION / PDF
Manuales y guías de SafeVR.|||SafeVR manuals and guides.
Descargá la documentación en español. Las versiones en inglés se incorporarán cuando estén disponibles.|||Download the Spanish documentation. English editions will be added when available.
Manuales y guías disponibles en español e inglés.|||Manuals and guides available in Spanish and English.
42 PÁGINAS · PDF · ES|||42 PAGES · PDF · ES
1 PÁGINA · PDF · ES|||1 PAGE · PDF · ES
7 PÁGINAS · PDF · ES|||7 PAGES · PDF · ES
42 PÁGINAS · PDF · ES/EN|||42 PAGES · PDF · ES/EN
1 PÁGINA · PDF · ES/EN|||1 PAGE · PDF · ES/EN
7 PÁGINAS · PDF · ES/EN|||7 PAGES · PDF · ES/EN
Manual de usuario|||User manual
Visita, órdenes de trabajo, prácticas y evaluación. Para participantes, instructores y equipos de implementación.|||Visit, work orders, exercises and assessment. For participants, instructors and implementation teams.
Descargar manual ↓|||Download Spanish manual ↓
Ficha del instructor|||Instructor sheet
Hoja imprimible de observación y seguimiento de la sesión.|||Printable observation and session tracking sheet.
Descargar ficha ↓|||Download Spanish sheet ↓
Guía comercial|||Commercial guide
Recorrido sugerido para una demostración breve de SafeVR.|||Suggested walkthrough for a brief SafeVR demonstration.
Descargar guía ↓|||Download Spanish guide ↓
Descargar ES ↓|||Download ES ↓
Descargar EN ↓|||Download EN ↓
INFORMACIÓN LEGAL / TERMS OF SERVICE|||LEGAL INFORMATION / TERMS OF SERVICE
Borrador para revisión institucional y legal · 4 de diciembre de 2026.|||Draft for institutional and legal review · December 4, 2026.
1. Alcance|||1. Scope
SafeVR es un proyecto de simulación educativa de C&S Comunicación y Sistemas S.A. Las funciones y condiciones de acceso dependen de la versión disponible y de los acuerdos aplicables a cada usuario u organización.|||SafeVR is an educational simulation project by C&S Comunicación y Sistemas S.A. Features and access conditions depend on the available version and agreements applicable to each user or organization.
2. Uso autorizado|||2. Authorized use
El uso está destinado a actividades de entrenamiento y evaluación simulada. Se deben respetar los derechos de propiedad intelectual, las licencias aplicables y las condiciones de la plataforma de distribución. No se autoriza redistribuir recursos del producto sin permiso del titular correspondiente.|||Use is intended for simulated training and assessment. Intellectual property rights, applicable licenses and distribution platform terms must be respected. Product assets may not be redistributed without the relevant rights holder's permission.
3. Limitaciones pedagógicas|||3. Training limitations
SafeVR no sustituye la capacitación presencial, la supervisión profesional, la inspección de equipos reales, los procedimientos de la empresa ni los requisitos legales de seguridad e higiene. Un resultado satisfactorio dentro del simulador no certifica competencia ni habilita por sí mismo el ingreso a una instalación real.|||SafeVR does not replace in-person training, professional supervision, inspection of real equipment, company procedures or occupational safety requirements. A satisfactory result in the simulator does not certify competence or, on its own, authorize entry to a real facility.
4. Uso seguro del visor|||4. Safe headset use
Respetá las indicaciones del fabricante del visor, utilizá un área libre de obstáculos y suspendé la sesión si experimentás malestar. La organización usuaria debe determinar las condiciones adecuadas de entrenamiento y supervisión.|||Follow the headset manufacturer's instructions, use a clear play area and stop the session if you feel unwell. The user organization must determine suitable training and supervision conditions.
5. Versiones y disponibilidad|||5. Versions and availability
El proyecto está en desarrollo. Las funciones, compatibilidad y contenidos pueden cambiar. Las imágenes preliminares no constituyen una garantía de funcionalidades finales. Las condiciones comerciales y de soporte se definirán en los acuerdos aplicables.|||The project is in development. Features, compatibility and content may change. Preliminary images do not guarantee final features. Commercial and support terms will be defined in the applicable agreements.
6. Privacidad y soporte|||6. Privacy and support
Consultá la|||See the
y el|||and
soporte externo|||external support
. Contacto institucional:|||. Institutional contact:
7. Derechos y normativa|||7. Rights and applicable law
Estas condiciones no limitan derechos irrenunciables reconocidos por la legislación aplicable. Las condiciones definitivas, licencias de uso y jurisdicción deberán ser aprobadas institucionalmente antes de la comercialización.|||These terms do not limit non-waivable rights under applicable law. Final terms, use licenses and jurisdiction must be approved by the organization before commercialization.
Navegación principal|||Main navigation
Información legal|||Legal information
Idioma y apariencia|||Language and appearance
Idioma|||Language
Activar modo diurno|||Switch to light theme
Activar modo nocturno|||Switch to dark theme
Cerrar vista|||Close view
Guía virtual de SafeVR frente a recepción, captura real de Unity|||SafeVR virtual guide at reception, actual Unity screenshot
Vista cenital del predio|||Overhead view of the site
Ampliar vista general del complejo|||Enlarge site overview
Llegada y recorrido guiado.|||Arrival and guided visit.
Acreditación virtual.|||Virtual check-in.
Selección y preparación de EPP.|||PPE selection and preparation.
Revisión y descarte.|||Inspection and disposal.
Validación y circulación interior.|||Validation and indoor movement.
Entorno de preparación de pedidos y carga.|||Order picking and loading area.
Entorno de trabajo y circulación.|||Work area and circulation.
Vista del tanque y sus protecciones.|||View of the tank and its guards.
Circulación vertical.|||Vertical circulation.
Ejemplo de incidente simulado; ubicación ilustrativa.|||Example of a simulated incident; illustrative location.
Mi equipo en la tablet|||My equipment on the tablet
Validación y control de acceso|||Validation and access control
Estación de inspección|||Inspection station
Vista aérea del predio industrial|||Aerial view of the industrial site
Estación de equipos rígidos|||Hard equipment station
Recorrido del pañol|||Equipment room tour
Llegada y bienvenida|||Arrival and welcome
Recepción del predio|||Site reception
Pañol industrial|||Industrial equipment room
Equipamiento rígido|||Hard equipment
Equipamiento blando|||Soft equipment
Tablet y espejo virtual|||Tablet and virtual mirror
Mesa de inspección y rezago|||Inspection and disposal table
Arco de validación y molinete|||Validation gate and turnstile
Taller de trabajo|||Workshop
Pasarela industrial · modelo 3D|||Industrial walkway · 3D model
Lector, semáforo y botonera · modelos 3D|||Reader, signal light and buttons · 3D models
Vista aérea del entorno|||Aerial view of the environment
Guía en la nave industrial|||Guide inside the industrial building
Preparación del equipo de protección|||Preparing personal protective equipment
Control de acceso a la nave|||Access control at the industrial building
Simulación de incendio en la nave|||Simulated fire inside the industrial building
Práctica con autoelevador|||Forklift training exercise
Dron de inspección exterior|||Outdoor inspection drone
Inspección aérea del depósito|||Aerial inspection of the warehouse
Protecciones del tanque|||Tank safety barriers
Resultado de la evaluación|||Assessment result
Guía en la nave industrial · Artbook actualizado|||Guide inside the industrial building · Updated artbook
Preparación del equipo de protección · Artbook actualizado|||Preparing personal protective equipment · Updated artbook
Control de acceso a la nave · Artbook actualizado|||Access control at the industrial building · Updated artbook
Simulación de incendio en la nave · Artbook actualizado|||Simulated fire inside the industrial building · Updated artbook
Práctica con autoelevador · Artbook actualizado|||Forklift training exercise · Updated artbook
Dron de inspección exterior · Artbook actualizado|||Outdoor inspection drone · Updated artbook
Inspección aérea del depósito · Artbook actualizado|||Aerial inspection of the warehouse · Updated artbook
Protecciones del tanque · Artbook actualizado|||Tank safety barriers · Updated artbook
Resultado de la evaluación · Artbook actualizado|||Assessment result · Updated artbook
124 PÁGINAS · PDF · 31 MB|||124 PAGES · PDF · 31 MB
Artbook de desarrollo|||Development artbook
Capturas del entorno, equipamiento, prácticas e interfaces del simulador.|||Screenshots of the simulator environment, equipment, exercises and interfaces.
Archivo pesado (31 MB). Recomendamos descargarlo en una PC conectada a Wi‑Fi.|||Large file (31 MB). We recommend downloading it on a PC connected to Wi‑Fi.
Ver y descargar artbook ↗|||View and download artbook ↗
Nuevo guía virtual en el entorno real de SafeVR|||New virtual guide in the actual SafeVR environment
Contacto y generación de reportes de SafeVR.|||SafeVR support and issue reports.
Política de privacidad de SafeVR.|||SafeVR privacy policy.
Condiciones de uso de SafeVR.|||SafeVR terms of use.
Ej. 0.1.0|||E.g. 0.1.0
Resumen breve|||Brief summary
¿Qué sucedió o qué querés consultar?|||What happened or what would you like to ask?
1. Abrí...&#10;2. Seleccioné...|||1. Opened...&#10;2. Selected...
Innová en seguridad industrial con realidad virtual.|||Explore a new way to learn industrial safety in VR.
Recorré una planta virtual, prepará tu equipo y enfrentá desafíos de inspección, prevención y logística. Una puerta de entrada a la industria para desarrollar criterio y confianza sin exponerte a los peligros de una planta real.|||Explore a virtual industrial site, prepare your equipment and take on inspection, prevention and logistics challenges. A first step into industry that helps build judgment and confidence without exposure to the hazards of a real facility.
Captura tomada dentro del simulador SafeVR.|||Screenshot captured inside the SafeVR simulator.
Elegí un sector del mapa y descubrí los espacios y actividades que vas a encontrar durante tu visita.|||Choose a sector on the map and discover the places and activities you will find during your visit.
Tocá un pictograma para conocer el sector; volvé a tocarlo para cerrar la vista.|||Select an icon to explore a sector; select it again to close the view.
Empezá tu recorrido por la industria.|||Start your journey through industry.
Acompañá al guía virtual desde el ingreso. Escuchalo atentamente, seguí sus indicaciones y elegí tu rol o actividad. La tablet y el plano te ayudan a orientarte mientras descubrís la planta.|||Follow the virtual guide from the entrance. Listen closely, follow the directions and choose your role or activity. The tablet and map help you find your way as you explore the site.
Conocé cómo se organiza el trabajo industrial y empezá a tomar decisiones en un entorno que invita a explorar, preguntar y volver a intentar.|||Discover how industrial work is organized and start making decisions in an environment where you can explore, ask questions and try again.
Prepará tu equipo antes de entrar.|||Get your equipment ready before entering.
Elegí entre doce familias de elementos de protección personal. Tomá cada pieza con las manos o usá los controles, colocala y comprobá tu preparación en la tablet y el espejo virtual.|||Choose from twelve categories of personal protective equipment. Pick up each item with your hands or controllers, put it on and check your setup on the tablet and virtual mirror.
Observá el estado de cada elemento, detectá defectos, separá lo que no corresponde y completá los ajustes antes de avanzar.|||Inspect each item, spot defects, set aside unsuitable equipment and complete the checks before moving on.
Comprobá tu preparación para avanzar.|||Check your preparation before moving on.
Antes de ingresar a la nave, el control de acceso revisa tu equipo según la tarea elegida. Si falta algo, la tablet te ayuda a identificarlo y corregirlo.|||Before entering the industrial building, the access checkpoint reviews your equipment for the chosen task. If something is missing, the tablet helps you find and fix it.
Aprendé a revisar tu preparación y a resolver los detalles que hacen la diferencia.|||Practice checking your preparation and resolving the details that make a difference.
Detectá riesgos y decidí cómo actuar.|||Spot risks and decide what to do.
Recorré el depósito con atención: puede haber obstrucciones, fugas, vapor, humo o un principio de incendio. Detectá hallazgos y registralos con reportes y fotografías cuando la tarea lo pida.|||Explore the warehouse carefully: you may encounter obstructions, leaks, steam, smoke or an emerging fire. Spot findings and document them with reports and photos when the task calls for it.
Usá la hoja de análisis de trabajo seguro (ATS) del ejercicio para decidir si la tarea puede comenzar, debe pausarse o requiere evacuar. Cada escenario te invita a razonar antes de actuar.|||Use the exercise job safety analysis (JSA) sheet to decide whether work can begin, must pause or requires evacuation. Each scenario encourages you to think before acting.
Diez desafíos para aprender haciendo.|||Ten challenges for hands-on learning.
Elegí una orden y avanzá desde la recepción hasta la preparación y la toma de decisiones. La mayoría suma una práctica específica para aplicar lo aprendido.|||Choose a work order and move from reception to preparation and decision-making. Most also include a focused exercise to apply what you have learned.
Pilotá, inspeccioná y resolvé.|||Fly, inspect and solve.
Pilotá un dron dentro de la nave o al aire libre, observá la imagen de cámara y buscá objetivos de inspección. La señal, el entorno y la distancia forman parte del desafío.|||Fly a drone inside the building or outdoors, use its camera view and find inspection targets. Signal, surroundings and distance are part of the challenge.
En logística, prepará pedidos y ubicá cajas en los lugares indicados. Podés practicar estas actividades durante la visita o como sesiones rápidas.|||In logistics, pick orders and place boxes in the marked locations. You can practice these activities during the visit or as quick sessions.
Un mismo lugar, nuevos desafíos.|||One site, new challenges each time.
Cambiá el horario, el clima y la frecuencia de incidentes para vivir recorridos diferentes. Gafas, respirador, protectores auditivos y un detector multigás con alarmas simuladas modifican lo que ves y escuchás.|||Change the time of day, weather and incident frequency for a different visit each time. Goggles, a respirator, hearing protection and a simulated multi-gas detector alter what you see and hear.
Cada intento te ayuda a mejorar.|||Learn from every attempt.
Al terminar, revisá cómo preparaste tu equipo, qué hallazgos registraste y por qué tomaste cada decisión. Volvé a intentarlo con nuevas condiciones para comparar tus resultados.|||At the end, review how you prepared your equipment, what you found and why you made each decision. Try again under new conditions and compare your results.
Conocé una visita guiada y algunas de las tareas que podés practicar.|||See a guided visit and some of the tasks you can practice.
Descubrí los espacios, equipos y situaciones de SafeVR a través de capturas del simulador y vistas de su artbook. Tocá una imagen para ampliarla.|||Discover SafeVR spaces, equipment and scenarios through simulator screenshots and views from its artbook. Select an image to enlarge it.
Entrá a la experiencia con Meta Quest.|||Step into the experience with Meta Quest.
Desarrollado en Unity para Meta Quest 3S. Interactuá con las manos o los controladores, consultá interfaces dentro del entorno y movete por el predio a tu ritmo.|||Built in Unity for Meta Quest 3S. Interact with your hands or controllers, use interfaces inside the environment and explore the site at your own pace.
Profundizá en el recorrido y las actividades con los manuales y guías en español e inglés.|||Explore the visit and activities in more detail with manuals and guides in Spanish and English.
¿Querés conocer más o compartir una idea para SafeVR? Escribinos.|||Want to learn more or share an idea for SafeVR? Get in touch.
Empezá tu visita y conocé al guía.|||Start your visit and meet the guide.
Elegí tu rol o actividad antes de avanzar.|||Choose your role or activity before moving on.
Elegí y prepará tu equipo de protección.|||Choose and prepare your protective equipment.
Detectá defectos y decidí qué elementos retirar.|||Spot defects and decide which items to set aside.
Comprobá tu equipo para ingresar a la nave.|||Check your equipment before entering the industrial building.
Prepará pedidos y explorá la logística.|||Pick orders and explore logistics.
Recorré los puestos y desafíos de la planta.|||Explore work areas and challenges across the site.
Inspeccioná el tanque y sus protecciones.|||Inspect the tank and its safety barriers.
Explorá la nave desde otra altura.|||Explore the building from a different height.
Observá y respondé a situaciones inesperadas.|||Observe and respond to unexpected situations.
SafeVR: explorá una planta industrial en realidad virtual, prepará EPP y entrená decisiones de prevención, inspección y logística en Meta Quest.|||SafeVR: explore an industrial site in virtual reality, prepare PPE and practice prevention, inspection and logistics decisions on Meta Quest.
"""
TRANSLATIONS = dict(line.split("|||", 1) for line in PAIRS.strip().splitlines())
TRANSLATIONS.update({"Manos y controladores": "Hands and controllers",
                     "Dos formas de interactuar": "Two ways to interact"})
TRANSLATIONS["1. Abrí...\n2. Seleccioné..."] = "1. Opened...\n2. Selected..."
UNCHANGED = {"SAFE", "VR", "Video", "×", "A", "B", "C", "D1", "D2", "D3", "T", "F", "X",
             "L", "Meta Quest 3S", "Meta Quest 3", "Meta Quest 2",
             "Unity 6", "72 FPS", "C&S Comunicación y Sistemas S.A. · VR Lab",
             "info@cyssa.com.ar", "vrlab.cys@gmail.com", ".",
             "EXTERNAL SUPPORT / VR LAB", "Sugerencia", "SafeVR", "☀", "Diurno",
             "ES", "EN", "YouTube"}

def translated(text, missing):
    if not text or not text.strip():
        return text
    value = text.strip()
    if value in TRANSLATIONS:
        return text.replace(value, TRANSLATIONS[value], 1)
    if value not in UNCHANGED:
        missing.add(value)
    return text

def build(page):
    source = Path(page + ".html")
    doc = html.parse(str(source))
    missing = set()
    for el in doc.iter():
        if el.tag in ("script", "style"):
            continue
        el.text = translated(el.text, missing)
        el.tail = translated(el.tail, missing)
        for attr in ("alt", "aria-label", "placeholder", "data-title", "data-video-title", "data-description", "title", "content"):
            if attr in el.attrib and (attr != "content" or
                    el.get("name") in ("description", "twitter:title", "twitter:description") or
                    el.get("property") in ("og:title", "og:description", "og:image:alt")):
                el.set(attr, translated(el.get(attr), missing))
        for attr in ("href",):
            if attr in el.attrib and el.get(attr).startswith(("index.html", "support.html", "privacy.html", "terms.html")):
                el.set(attr, el.get(attr).replace(".html", ".en.html", 1))
    if missing:
        raise ValueError(f"{source}: missing translations: {sorted(missing)}")
    root = doc.getroot()
    root.set("lang", "en")
    root.set("data-language", "en")
    for link in root.xpath("//*[@data-lang-link='es']"):
        link.set("href", page + ".html")
        link.attrib.pop("aria-current", None)
    for link in root.xpath("//*[@data-lang-link='en']"):
        link.set("href", page + ".en.html")
        link.set("aria-current", "page")
    for downloads in root.xpath("//*[contains(concat(' ', normalize-space(@class), ' '), ' document-downloads ')]"):
        spanish = downloads.xpath("./a[@hreflang='es']")[0]
        english = downloads.xpath("./a[@hreflang='en']")[0]
        downloads.remove(english)
        downloads.insert(0, english)
        english.set("class", "btn")
        spanish.set("class", "secondary")
    root.xpath("//link[@rel='canonical']")[0].set("href", f"https://mpiccolidev.github.io/SafeVR/{page}.en.html")
    if page == "index":
        root.xpath("//meta[@property='og:locale']")[0].set("content", "en_US")
        root.xpath("//meta[@property='og:url']")[0].set("content", "https://mpiccolidev.github.io/SafeVR/index.en.html")
        for script in root.xpath("//script[@type='application/ld+json']"):
            import json
            data = json.loads(script.text)
            for item in data["@graph"]:
                item["url"] = "https://mpiccolidev.github.io/SafeVR/index.en.html"
                item["inLanguage"] = "en"
                if "description" in item:
                    item["description"] = TRANSLATIONS.get(item["description"], item["description"])
            script.text = json.dumps(data, ensure_ascii=False)
    Path(page + ".en.html").write_bytes(b"<!doctype html>\n" + html.tostring(root, encoding="utf-8", method="html"))

for name in PAGES:
    build(name)
