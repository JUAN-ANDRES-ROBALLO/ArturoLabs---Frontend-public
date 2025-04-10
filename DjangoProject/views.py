from django.shortcuts import render
from django.http import HttpResponse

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
