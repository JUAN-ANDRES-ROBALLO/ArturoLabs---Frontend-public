from django.shortcuts import render
from django.http import HttpResponse
from datetime import datetime
from xml.sax.saxutils import escape

def nacido_vivo(request):
    if request.method == 'POST':
        d = request.POST

        xml = f'''<?xml version="1.0" encoding="UTF-8"?>
<ClinicalDocument xmlns="urn:hl7-org:v3"
    xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
  <recordTarget>
    <patientRole>
      <patient>
        <name>
          <given>{d.get("nombre", "")}</given>
          <family>{d.get("apellido", "")}</family>
        </name>
        <administrativeGenderCode code="{d.get("sexo", "")}" />
        <birthTime value="{d.get("fecha_nacimiento", "")}" />
      </patient>
    </patientRole>
  </recordTarget>
  <component>
    <structuredBody>
      <component>
        <section>
          <title>DATOS DEL RECIÉN NACIDO</title>
          <entry>
            <observation classCode="OBS" moodCode="EVN">
              <code displayName="Peso al nacer" code="364589006" codeSystem="2.16.840.1.113883.6.96" />
              <value xsi:type="PQ" unit="g" value="{d.get("peso", "")}" />
            </observation>
          </entry>
          <entry>
            <observation classCode="OBS" moodCode="EVN">
              <code displayName="Semanas de gestación" code="412726003" codeSystem="2.16.840.1.113883.6.96" />
              <value xsi:type="PQ" unit="wk" value="{d.get("semanas", "")}" />
            </observation>
          </entry>
          <entry>
            <observation classCode="OBS" moodCode="EVN">
              <code displayName="APGAR 1" code="169895004" codeSystem="2.16.840.1.113883.6.96" />
              <value xsi:type="INT" value="{d.get("apgar1", "")}" />
            </observation>
          </entry>
          <entry>
            <observation classCode="OBS" moodCode="EVN">
              <code displayName="APGAR 2" code="169909004" codeSystem="2.16.840.1.113883.6.96" />
              <value xsi:type="INT" value="{d.get("apgar5", "")}" />
            </observation>
          </entry>
        </section>
      </component>
    </structuredBody>
  </component>
</ClinicalDocument>
'''

        return HttpResponse(xml, content_type='application/xml')

    return render(request, "nacidovivo.html")

def form_hc_nino(request):
    if request.method == 'POST':
        d = request.POST
        now = datetime.now().strftime('%Y%m%d%H%M%S')
        xml = f'''<?xml version="1.0" encoding="UTF-8"?>
<ClinicalDocument xmlns="urn:hl7-org:v3" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
  <recordTarget>
    <patientRole>
      <patient>
        <name>
          <given>{escape(d.get("nombre", ""))}</given>
          <family>{escape(d.get("apellido", ""))}</family>
        </name>
        <administrativeGenderCode code="{escape(d.get("sexo", ""))}" />
        <birthTime value="{d.get("fecha_nacimiento", "").replace('-', '')}" />
      </patient>
    </patientRole>
  </recordTarget>
  <component>
    <structuredBody>

      <!-- Motivo de consulta -->
      <component>
        <section>
          <title>Motivos de consulta</title>
          <text><p>{escape(d.get("motivo_consulta", ""))}</p></text>
        </section>
      </component>

      <!-- Consulta actual -->
      <component>
        <section>
          <title>Consulta actual</title>
          <text><p>{escape(d.get("consulta_actual", ""))}</p></text>
        </section>
      </component>

      <!-- Diagnóstico -->
      <component>
        <section>
          <title>Diagnósticos</title>
          <text>
            <p>Descripción: {escape(d.get("diagnostico", ""))}</p>
            <p>Tipo: {escape(d.get("tipo_diagnostico", ""))}</p>
            <p>Es problema: {d.get("es_problema", "")}</p>
            <p>Es alerta: {d.get("es_alerta", "")}</p>
            <p>Estado del problema: {escape(d.get("estado_problema", ""))}</p>
            <p>Grado de certeza: {escape(d.get("grado_certeza", ""))}</p>
          </text>
        </section>
      </component>

      <!-- Control de desarrollo -->
      <component>
        <section>
          <title>Control de desarrollo</title>
          <text>
            <p>Área motora:</p>
            <ul>
              <li>Mantiene cabeza: {d.get("mantiene_cabeza", "")}</li>
              <li>Palanca: {d.get("palanca", "")}</li>
              <li>Sentado con apoyo: {d.get("sentado_apoyo", "")}</li>
              <li>Alcanza objeto: {d.get("alcanza_objeto", "")}</li>
              <li>Se traslada: {d.get("se_traslada", "")}</li>
            </ul>

            <p>Área coordinación:</p>
            <ul>
              <li>Juega con manos: {d.get("juega_manos", "")}</li>
              <li>Prensión: {d.get("prension", "")}</li>
              <li>Prensión global: {d.get("prension_global", "")}</li>
              <li>Pinza inferior: {d.get("pinza_inferior", "")}</li>
            </ul>

            <p>Área lenguaje:</p>
            <ul>
              <li>Reacciona al sonido: {d.get("estimulo_sonoro", "")}</li>
              <li>Emite sonidos: {d.get("emite_sonidos", "")}</li>
              <li>Gira cabeza: {d.get("gira_cabeza", "")}</li>
              <li>Consonantes + vocales: {d.get("consonantes", "")}</li>
              <li>Responde \"no\": {d.get("responde_no", "")}</li>
              <li>Mira lo señalado: {d.get("mira_objetos", "")}</li>
              <li>Responde a su nombre: {d.get("responde_nombre", "")}</li>
            </ul>

            <p>Área social:</p>
            <ul>
              <li>Espejo: {d.get("espejo", "")}</li>
              <li>Juego \"está-no está\": {d.get("juego_estanoesta", "")}</li>
              <li>Anticipa rutinas: {d.get("anticipa_rutinas", "")}</li>
              <li>Distingue personas: {d.get("distingue_personas", "")}</li>
              <li>Encuentra objetos: {d.get("encuentra_objetos", "")}</li>
              <li>Juego interactivo: {d.get("juego_adulto", "")}</li>
            </ul>

            <p>Otros controles:</p>
            <ul>
              <li>Organicidad: {d.get("organicidad", "")}</li>
              <li>Signos de alerta: {d.get("signos_alerta", "")}</li>
              <li>Retrocesos: {d.get("retrocesos", "")}</li>
            </ul>
          </text>
        </section>
      </component>

      <!-- Resultado y conducta -->
      <component>
        <section>
          <title>Resultado de las conductas</title>
          <text>
            <p>Motor: {d.get("pasa_motor", "")}</p>
            <p>Coordinación: {d.get("pasa_coordinacion", "")}</p>
            <p>Lenguaje: {d.get("pasa_lenguaje", "")}</p>
            <p>Social: {d.get("pasa_social", "")}</p>
            <p>Resultado general: {d.get("resultado_conductas", "")}</p>
            <p>Flujograma: {escape(d.get("flujograma", ""))}</p>
          </text>
        </section>
      </component>

      <!-- Observaciones -->
      <component>
        <section>
          <title>Observaciones</title>
          <text>{escape(d.get("observaciones", ""))}</text>
        </section>
      </component>

    </structuredBody>
  </component>
</ClinicalDocument>
'''
        return HttpResponse(xml, content_type='application/xml')

    return render(request, 'hcniño.html')