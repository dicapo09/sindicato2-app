#!/usr/bin/env python3
"""Genera el proyecto de la APK DEMO de Base Sindical (para mostrar a posibles clientes).

Uso:  python3 tools/make_demo.py <carpeta-del-repo>

Parte de la app real (app.html) y del proyecto Android, y deja:
  - assets/index.html  -> demo autónoma: sin el nombre ni el logo del Sindicato N°2, con datos ficticios
  - ícono genérico de Base Sindical (docs/basesindical/logo-512.png)
  - otro nombre de paquete (cl.basesindical.demo): se instala junto a la app real sin pisarla
  - sin autoactualización (no descarga nada del repositorio de la app real)
  - sin bloqueo de pantallazos, para poder grabar o fotografiar la demo
NO modifica app.html, version.json ni contenido.json: la app real de los socios no se ve afectada.
"""
import base64, os, re, sys

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else '.')
P = lambda *a: os.path.join(ROOT, *a)

def rd(path):
    with open(path, encoding='utf-8') as f:
        return f.read()

def wr(path, txt):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(txt)

def sub(txt, old, new, count=1):
    """Reemplazo que falla en voz alta si el texto esperado ya no existe (la app cambió)."""
    n = txt.count(old)
    if n < 1 or (count and n != count):
        raise SystemExit('make_demo: no se encontró %d vez/veces: %r (encontrado %d)' % (count, old[:90], n))
    return txt.replace(old, new)

AZUL, AZUL2 = '#23407a', '#3561ad'
CONTACTO_WA = '56920557434'
CONTACTO_MAIL = 'dicapo9@gmail.com'

# ------------------------------------------------------------------ 1. contenido ficticio
DEMO_CONTENT = r"""function demoContent(){var d=function(n){var x=new Date();x.setDate(x.getDate()+n);return iso(x)};
 return {actualizado:today(),demo:true,sindicato:{nombre:TEN_DEMO.nombre,empresa:TEN_DEMO.empresa,sector:TEN_DEMO.sector,sede:'Av. Ejemplo 123, oficina 4',horario:'Lunes a viernes, 9:00 a 13:00 y 15:00 a 18:00',telefono:'',whatsapp:'__WA__',email:'__MAIL__',radio:'',radioNombre:''},
 informativos:[
  {id:'dm-i1',fecha:d(0),categoria:'Citación',fijado:true,titulo:'Citación a asamblea general ordinaria',resumen:'Este jueves 18:30 en la sede: cuenta de la directiva y negociación colectiva.',cuerpo:'Estimados socios y socias:\n\nSe cita a asamblea general ordinaria para el jueves a las 18:30 horas en la sede sindical.\n\nTabla:\n1. Lectura del acta anterior\n2. Cuenta de la directiva\n3. Avance de la negociación colectiva\n4. Varios\n\nSu asistencia es muy importante. La asistencia se registra directamente en la app.'},
  {id:'dm-i2',fecha:d(-1),categoria:'Urgente',titulo:'Cambio de horario de buses de acercamiento',resumen:'Desde el lunes el bus de la mañana sale 20 minutos antes.',cuerpo:'La empresa informó un ajuste en el horario del bus de acercamiento: desde el lunes la salida de la mañana será a las 05:40 hrs. desde la plaza. La directiva solicitó mantener el horario anterior y informará cualquier cambio por este medio.'},
  {id:'dm-i3',fecha:d(-2),categoria:'Informativo',titulo:'Nuevo convenio con óptica para socios',resumen:'30% de descuento en lentes ópticos para socios y cargas.',cuerpo:'La directiva firmó un convenio con una óptica de la ciudad: 30% de descuento en lentes ópticos y examen visual gratuito para socios y sus cargas. Presenta tu credencial digital de la app.'},
  {id:'dm-i4',fecha:d(-6),categoria:'Acuerdo',titulo:'Acuerdo sobre bono de término de faena',resumen:'Resumen de lo conversado con la empresa en la mesa de trabajo.',cuerpo:'En la mesa de trabajo del viernes se acordó revisar el bono de término de faena en la próxima negociación. La directiva informará los avances por este medio.'},
  {id:'dm-i5',fecha:d(-9),categoria:'Informativo',titulo:'Operativo de vacunación en la sede',resumen:'Vacuna contra la influenza para socios y familias, sin costo.',cuerpo:'Junto al consultorio local realizaremos un operativo de vacunación contra la influenza. Puedes venir con tu familia. Lleva tu cédula de identidad.'},
  {id:'dm-i6',fecha:d(-15),categoria:'Informativo',titulo:'Rendición de cuentas del último trimestre',resumen:'Ingresos, gastos y saldo del fondo de bienestar.',cuerpo:'La tesorería publicó la rendición de cuentas del trimestre. El documento completo está en la Biblioteca, carpeta Actas y balances.'}],
 noticias:[
  {id:'dm-n1',fecha:d(-1),titulo:'El cobre se mantiene sobre los US$4 la libra',resumen:'Ejemplo de noticia del sector minero publicada por la directiva.',cuerpo:'Las noticias pueden escribirse en la app o enlazar a medios externos. Cada socio las ve en su teléfono apenas se publican.',enlace:''},
  {id:'dm-n2',fecha:d(-3),titulo:'Nueva ley de pensiones: lo que debes saber',resumen:'Resumen simple de los cambios que afectan a los trabajadores.',cuerpo:'Resumen de los puntos principales de la reforma previsional, explicado en lenguaje simple por la directiva.',enlace:''},
  {id:'dm-n3',fecha:d(-7),titulo:'Seguridad en faena: cero accidentes este trimestre',resumen:'Reconocimiento a los equipos de trabajo por el resultado.',cuerpo:'Felicitamos a todos los equipos por completar el trimestre sin accidentes con tiempo perdido. Seguimos cuidándonos entre todos.',enlace:''}],
 eventos:[
  {id:'dm-e1',fecha:d(3),hora:'18:30',titulo:'Asamblea general ordinaria',lugar:'Sede sindical',detalle:'Cuenta de la directiva y negociación colectiva.'},
  {id:'dm-e2',fecha:d(6),hora:'09:00',titulo:'Operativo de vacunación',lugar:'Sede sindical',detalle:'Influenza, sin costo, para socios y familias.'},
  {id:'dm-e3',fecha:d(10),hora:'10:00',titulo:'Operativo de salud visual',lugar:'Sede sindical',detalle:'Examen visual gratuito con la óptica en convenio.'},
  {id:'dm-e4',fecha:d(14),hora:'19:00',titulo:'Reunión de la directiva con la empresa',lugar:'Oficinas de la faena',detalle:'Mesa de trabajo por bonos y turnos.'},
  {id:'dm-e5',fecha:d(20),hora:'16:00',titulo:'Taller de finanzas familiares',lugar:'Sede sindical',detalle:'Ahorro, deudas y presupuesto. Cupos limitados.'},
  {id:'dm-e6',fecha:d(24),hora:'20:00',titulo:'Fiesta de fin de año',lugar:'Club deportivo',detalle:'Para socios y familias.'},
  {id:'dm-e7',fecha:d(35),hora:'11:00',titulo:'Campeonato de baby fútbol',lugar:'Gimnasio municipal',detalle:'Inscripciones en la directiva.'}],
 encuestas:[
  {id:'dm-p1',titulo:'Prioridad para la negociación',pregunta:'¿Qué tema debe ser la prioridad en la próxima negociación colectiva?',opciones:['Reajuste de sueldo base','Bono de término de faena','Turnos y descanso','Beneficios de salud'],cierre:d(14),enlace:''},
  {id:'dm-p2',titulo:'Fiesta de fin de año',pregunta:'¿Qué día prefieres para la fiesta de fin de año?',opciones:['Viernes en la noche','Sábado en la tarde','Domingo al almuerzo'],cierre:d(7),enlace:''}],
 beneficios:[
  {id:'dm-b1',categoria:'Salud',titulo:'Convenio óptico',descripcion:'30% de descuento en lentes y examen visual gratuito.',requisitos:'Ser socio activo.',vigencia:'Todo el año',contacto:''},
  {id:'dm-b2',categoria:'Salud',titulo:'Convenio dental',descripcion:'Limpieza gratis y 25% de descuento en tratamientos.',requisitos:'Presentar la credencial digital.',vigencia:'Todo el año',contacto:''},
  {id:'dm-b3',categoria:'Bienestar',titulo:'Aporte por nacimiento',descripcion:'Aporte del fondo de bienestar por nacimiento de hijo o hija.',requisitos:'Certificado de nacimiento.',vigencia:'Permanente',contacto:''},
  {id:'dm-b4',categoria:'Bienestar',titulo:'Ayuda por fallecimiento',descripcion:'Apoyo económico a la familia del socio o de sus cargas.',requisitos:'Certificado de defunción.',vigencia:'Permanente',contacto:''},
  {id:'dm-b5',categoria:'Educación',titulo:'Beca escolar',descripcion:'Beca anual para hijos de socios con buen rendimiento.',requisitos:'Promedio 6,0 o superior.',vigencia:'Postulación en marzo',contacto:''},
  {id:'dm-b6',categoria:'Recreación',titulo:'Cabañas del sindicato',descripcion:'Arriendo de cabañas a precio de socio en la costa.',requisitos:'Reserva con la directiva.',vigencia:'Enero a marzo',contacto:''}],
 documentos:[
  {id:'dm-d1',carpeta:'Estatutos',titulo:'Estatutos del sindicato',descripcion:'Documento de ejemplo',enlace:'',fecha:d(-40)},
  {id:'dm-d2',carpeta:'Contrato colectivo',titulo:'Contrato colectivo vigente',descripcion:'Documento de ejemplo',enlace:'',fecha:d(-90)},
  {id:'dm-d3',carpeta:'Actas y balances',titulo:'Acta asamblea de octubre',descripcion:'Documento de ejemplo',enlace:'',fecha:d(-5)},
  {id:'dm-d4',carpeta:'Actas y balances',titulo:'Rendición de cuentas del trimestre',descripcion:'Documento de ejemplo',enlace:'',fecha:d(-12)},
  {id:'dm-d5',carpeta:'Formularios',titulo:'Formulario beca escolar',descripcion:'Documento de ejemplo',enlace:'',fecha:d(-12)},
  {id:'dm-d6',carpeta:'Formularios',titulo:'Solicitud de aporte por nacimiento',descripcion:'Documento de ejemplo',enlace:'',fecha:d(-30)}],
 directiva:[
  {cargo:'Presidente',nombre:'Juan Pérez (ejemplo)',telefono:''},
  {cargo:'Vicepresidente',nombre:'Ana Rojas (ejemplo)',telefono:''},
  {cargo:'Secretaria',nombre:'María González (ejemplo)',telefono:''},
  {cargo:'Tesorero',nombre:'Pedro Soto (ejemplo)',telefono:''},
  {cargo:'Director de bienestar',nombre:'Luis Muñoz (ejemplo)',telefono:''},
  {cargo:'Directora de comunicaciones',nombre:'Carolina Vera (ejemplo)',telefono:''}]}}""".replace('__WA__', CONTACTO_WA).replace('__MAIL__', CONTACTO_MAIL)

# Asistencia de ejemplo (la real necesita cuentas de socio en la nube)
DEMO_ASIS = r"""function renderAsis(){if(TEN&&TEN.demo){var _d=function(n){var x=new Date();x.setDate(x.getDate()+n);return iso(x)};
 var _L=[['Asamblea general ordinaria',_d(3),'18:30',1,null,0],['Asamblea de octubre',_d(-5),'18:30',0,41,1],['Reunión con la empresa',_d(-19),'19:00',0,12,1],['Asamblea extraordinaria',_d(-34),'18:30',0,57,0]];
 $('asisAdmin').innerHTML='';$('asisList').innerHTML='<div class="card" style="text-align:center"><div class="meta">Mi asistencia</div><div style="font-size:30px;font-weight:800;color:var(--brand2)">67%</div><div class="meta">2 de 3 reuniones cerradas</div></div>'+
  _L.map(function(r){return '<div class="card"><div>'+(r[3]?'<span class="pill teal">🟢 Registro abierto</span>':'<span class="pill grey">🔒 Cerrada</span>')+(r[5]?'<span class="pill gold">✔ Asististe</span>':'')+'</div><h3>'+r[0]+'</h3><div class="meta">'+fd(r[1])+' · '+r[2]+' hrs. · Sede sindical</div>'+(r[4]!=null?'<p><b>'+r[4]+'</b> socio(s) asistieron</p>':'')+'<div class="acts">'+(r[3]?'<button class="btn green sm" onclick="toast(\'Demo: aquí el socio marca su asistencia con el código de la reunión\')">✋ Marcar mi asistencia</button>':'')+'</div></div>'}).join('');return}
 if(!FB){"""


def build_app_html():
    h = rd(P('app.html'))

    # 1) contenido de la demo, asistencia y datos precargados
    i = h.index('function demoContent(){')
    j = h.index('\n/* panel de plataforma', i)  # la función termina justo antes de este comentario
    h = h[:i] + DEMO_CONTENT + h[j:]
    h = sub(h, "function renderAsis(){if(!FB){", DEMO_ASIS)

    # 2) sin autoactualización ni noticias externas (no descarga nada de la app real)
    h = sub(h, "window.checkUpdate=function(manual){var st=$('updStatus');", "window.checkUpdate=function(manual){return;var st=$('updStatus');")
    h = sub(h, "function fetchExtNews(force){", "function fetchExtNews(force){return Promise.resolve();")
    h = sub(h, "var IG_EMPRESA='https://www.instagram.com/minerapacificodelsur/';", "var IG_EMPRESA='';")

    # 3) Firebase de la app real: no va en la demo
    h = re.sub(r'var FIREBASE_CONFIG=\{[^}]*\};', 'var FIREBASE_CONFIG={};', h, count=1)
    if 'sindicato2-pds' in h.replace('dicapo09/sindicato2-app', ''):
        raise SystemExit('make_demo: quedó una referencia al Firebase de la app real')

    # 4) logo genérico de Base Sindical (las personas en mesa) en vez del escudo con picota y «N°2»
    svg = rd(P('docs', 'basesindical', 'logo.svg'))
    inner = re.search(r'<svg[^>]*>(.*)</svg>', svg, re.S).group(1)
    inner = re.sub(r'<!--.*?-->', '', inner, flags=re.S)
    inner = inner.replace('id="g"', 'id="bsg"').replace('url(#g)', 'url(#bsg)')
    k0 = h.index('<symbol id="logo"')
    k1 = h.index('</symbol>', k0) + len('</symbol>')
    h = h[:k0] + '<symbol id="logo" viewBox="0 0 512 512">' + inner + '</symbol>' + h[k1:]

    # 5) barra inferior de la demo: invitación a contratar
    h = sub(h, 'MODO DEMO · datos ficticios · <a href="#" onclick="tenSwitch();return false" style="color:#3a2a00">salir</a>',
            'DEMO de Base Sindical · datos ficticios · <a href="#" onclick="tenContact();return false" style="color:#3a2a00;text-decoration:underline">Quiero esta app</a>')

    # 6) Ayuda: tarjeta comercial
    h = sub(h, "$('helpBox').innerHTML='<div class=\"card\"><h3>¿Cómo funciona?</h3>",
            "$('helpBox').innerHTML=(TEN&&TEN.demo?'<div class=\"card\" style=\"border:2px solid var(--brand2)\"><h3>🚀 ¿Quieres esta app para tu sindicato?</h3><p>Base Sindical es la app de tu sindicato en el bolsillo de cada socio: informativos, citaciones con aviso al teléfono, encuestas, asistencia, calendario, turnos, credencial digital, beneficios y biblioteca. Con el nombre y el logo de tu organización.</p><p class=\"meta\">Todo lo que ves aquí es de ejemplo.</p><button class=\"btn\" onclick=\"tenContact()\">Escríbenos por WhatsApp</button></div>':'')+'<div class=\"card\"><h3>¿Cómo funciona?</h3>")

    # 7) datos precargados al abrir la demo: turno 10x10 y indicadores
    pre = ("if(!load('sin2_turno',null)){var _t=new Date();_t.setDate(_t.getDate()-13);store('sin2_turno',{txt:'10D 10L 10N 10L',nombre:'Minería 10x10 día/noche',inicio:iso(_t),hD:'07:00-19:00',hN:'19:00-07:00',hT:'15:00-23:00'})}"
           "if(!load('sin2_ind',null))store('sin2_ind',{uf:41590.13,dolar:1012.7,euro:1084.96,utm:72802,cobre:5.25,ipc:0.6,ipcMes:'nov',oro:3657.75,plata:42.91,zinc:3536.5,t:0});")
    h = sub(h, "name:'Socio Demo',rut:'111111111',num:'0001'})}", "name:'Socio Demo',rut:'111111111',num:'0001',area:'Operaciones mina · Turno A'})}" + pre)

    # 7b) colores: todo el verde azulado del Sindicato N°2 pasa al azul de Base Sindical
    for a, b in [('#0f4643', AZUL), ('#14625a', AZUL2), ('#1b6d61 60%,#2a8a73', '#2c5497 60%,#3d6fbf'), ('#0b3b3640', '#0b1f4a40')]:
        h = h.replace(a, b)

    # 8) marca: ninguna mención al Sindicato N°2 ni a Minera Pacífico del Sur
    for a, b in [
        ('MINERA PACÍFICO DEL SUR SpA', 'MINERA LOS ANDES (FICTICIA)'),
        ('Minera Pacífico del Sur SpA', 'Minera Los Andes (ficticia)'),
        ('Sindicato N°2 Pacífico del Sur', 'Sindicato Demo'),
        ('SINDICATO N°2', 'SINDICATO DEMO'),
        ('Sindicato N°2', 'Sindicato Demo'),
        ('Minera Pacífico del Sur', 'Minera Los Andes'),
        ('Pacífico del Sur', 'Los Andes'),
        ('Alto Mañihuales, Región de Aysén', 'Región de ejemplo'),
        ('Alto Mañihuales', 'Faena de ejemplo'),
        ('minerapacificodelsur', 'demo'),
    ]:
        h = h.replace(a, b)
    return h


def build_loader(app_html):
    b64 = base64.b64encode(app_html.encode('utf-8')).decode()
    return '''<!doctype html>
<html lang="es-CL"><head><meta charset="utf-8"/><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"/>
<title>Base Sindical Demo</title><style>html,body{margin:0;background:%s;height:100%%}</style></head>
<body>
<script>
/* Demo de Base Sindical: abre siempre la app incluida en este APK, en modo demo, sin descargar nada. */
(function(){
  var B64="%s";
  try{localStorage.setItem('sin2_tenant',JSON.stringify({id:'demo'}));localStorage.setItem('sin2_multi','1');localStorage.setItem('sin2_apk_ver','999');var CH=window.AndroidApp&&AndroidApp.canal&&AndroidApp.canal();if(CH)localStorage.setItem('sin2_canal',CH)}catch(e){}
  var bin=atob(B64),u=new Uint8Array(bin.length);for(var i=0;i<bin.length;i++)u[i]=bin.charCodeAt(i);
  var h=new TextDecoder('utf-8').decode(u);
  setTimeout(function(){document.open();document.write(h);document.close()},0);
})();
</script></body></html>
''' % (AZUL, b64)


def patch_android():
    g = P('android', 'app', 'build.gradle')
    t = rd(g)
    t = sub(t, "applicationId 'cl.sindicato.pacificodelsur'", "applicationId 'cl.basesindical.demo'")
    wr(g, t)

    m = P('android', 'app', 'src', 'main', 'AndroidManifest.xml')
    t = rd(m)
    t = sub(t, 'android:label="Sindicato N°2"', 'android:label="Base Sindical Demo"')
    wr(m, t)

    ma = P('android', 'app', 'src', 'main', 'java', 'cl', 'sindicato', 'pacificodelsur', 'MainActivity.java')
    t = rd(ma)
    t = sub(t, "getWindow().setFlags(WindowManager.LayoutParams.FLAG_SECURE, WindowManager.LayoutParams.FLAG_SECURE);", "// demo: pantallazos permitidos")
    t = sub(t, 'web.setBackgroundColor(0xFF0F4643);', 'web.setBackgroundColor(0xFF23407A);')
    t = sub(t, 'App del Sindicato N°2', 'App DEMO de Base Sindical') if 'App del Sindicato N°2' in t else t
    wr(ma, t)

    for f in ('colors.xml', 'themes.xml'):
        pth = P('android', 'app', 'src', 'main', 'res', 'values', f)
        t = rd(pth)
        t = sub(t, '#FF0F4643', '#FF23407A')
        wr(pth, t)

    # ícono genérico
    from PIL import Image
    logo = Image.open(P('docs', 'basesindical', 'logo-512.png')).convert('RGBA')
    for dens, px in (('mdpi', 48), ('hdpi', 72), ('xhdpi', 96), ('xxhdpi', 144), ('xxxhdpi', 192)):
        d = P('android', 'app', 'src', 'main', 'res', 'mipmap-' + dens)
        os.makedirs(d, exist_ok=True)
        logo.resize((px, px), Image.LANCZOS).save(os.path.join(d, 'ic_launcher.png'))


def main():
    app = build_app_html()
    out = P('android', 'app', 'src', 'main', 'assets', 'index.html')
    wr(out, build_loader(app))
    wr(P('demo-build', 'app-demo.html'), app)  # copia legible, útil para revisar
    patch_android()
    print('demo ok: app %d bytes, loader %d bytes' % (len(app), os.path.getsize(out)))


if __name__ == '__main__':
    main()
