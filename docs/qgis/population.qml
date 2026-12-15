<!DOCTYPE qgis PUBLIC 'http://mrcc.com/qgis.dtd' 'SYSTEM'>
<qgis version="3.40" styleCategories="Symbology">
  <renderer-v2 type="graduatedSymbol" attr="population" symbollevels="0" enableorderby="0">
    <ranges>
      <range lower="0" upper="50000" label="Até 50 mil" symbol="0" render="true"/>
      <range lower="50000" upper="150000" label="50–150 mil" symbol="1" render="true"/>
      <range lower="150000" upper="500000" label="150–500 mil" symbol="2" render="true"/>
      <range lower="500000" upper="1000000" label="500 mil–1 milhão" symbol="3" render="true"/>
      <range lower="1000000" upper="20000000" label="Acima de 1 milhão" symbol="4" render="true"/>
    </ranges>
    <symbols>
      <symbol type="fill" name="0"><layer class="SimpleFill"><Option type="Map"><Option name="color" type="QString" value="57,86,74,255"/></Option></layer></symbol>
      <symbol type="fill" name="1"><layer class="SimpleFill"><Option type="Map"><Option name="color" type="QString" value="88,129,120,255"/></Option></layer></symbol>
      <symbol type="fill" name="2"><layer class="SimpleFill"><Option type="Map"><Option name="color" type="QString" value="135,173,136,255"/></Option></layer></symbol>
      <symbol type="fill" name="3"><layer class="SimpleFill"><Option type="Map"><Option name="color" type="QString" value="196,221,145,255"/></Option></layer></symbol>
      <symbol type="fill" name="4"><layer class="SimpleFill"><Option type="Map"><Option name="color" type="QString" value="215,236,172,255"/></Option></layer></symbol>
    </symbols>
  </renderer-v2>
</qgis>
