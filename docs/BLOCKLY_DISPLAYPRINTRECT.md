# Blockly Integration: displayPrintRect Block

## Übersicht
Dieser Block ermöglicht es Blockly-Benutzer, gefüllte Rechtecke auf dem Display zu zeichnen. Das Rechteck hat eine fixe Größe von 16x8 Pixeln.

## Block-Definition (XML)

```xml
<block type="display_print_rect">
  <field name="TYPE">displayPrintRect</field>
  <value name="X">
    <shadow type="math_number">
      <field name="NUM">0</field>
    </shadow>
  </value>
  <value name="Y">
    <shadow type="math_number">
      <field name="NUM">0</field>
    </shadow>
  </value>
</block>
```

## Blockly Definition (JavaScript)

```javascript
Blockly.Blocks['display_print_rect'] = {
  init: function() {
    this.appendValueInput('X')
        .setCheck('Number')
        .appendField('Display Print Rectangle at X:');
    this.appendValueInput('Y')
        .setCheck('Number')
        .appendField('Y:');
    this.setInputsInline(true);
    this.setPreviousStatement(true, null);
    this.setNextStatement(true, null);
    this.setColour(180); // Blau-Cyan für Display-Befehle
    this.setTooltip('Zeichnet ein 16x8 Pixel großes Rechteck an Position (X, Y)');
    this.setHelpUrl('');
  }
};
```

## Code Generator (JavaScript)

```javascript
Blockly.JavaScript['display_print_rect'] = function(block) {
  var x = Blockly.JavaScript.valueToCode(block, 'X', Blockly.JavaScript.ORDER_ATOMIC);
  var y = Blockly.JavaScript.valueToCode(block, 'Y', Blockly.JavaScript.ORDER_ATOMIC);
  var code = 'displayPrintRect(' + x + ', ' + y + ');\n';
  return code;
};
```

Oder für Arduino-ähnliche Generierung:

```javascript
Blockly.Arduino['display_print_rect'] = function(block) {
  var x = Blockly.Arduino.valueToCode(block, 'X', Blockly.Arduino.ORDER_ATOMIC);
  var y = Blockly.Arduino.valueToCode(block, 'Y', Blockly.Arduino.ORDER_ATOMIC);
  var code = 'displayPrintRect(' + x + ', ' + y + ');\n';
  return code;
};
```

## Beispiel-Verwendung in Blockly

Der Block nimmt zwei Parameter auf:
- **X**: X-Koordinate (0-127 für 128px breites Display)
- **Y**: Y-Koordinate (0-56 für 64px hohes Display)

### Generierter Code-Output:
```cpp
displayPrintRect(0, 0);
displayPrintRect(17, 0);
```

## Integration in senseBox Blockly

Wenn Sie dies in die senseBox Blockly-Umgebung integrieren möchten:

1. **Block-Definition hinzufügen** in der Blockly-Blockdefinitionsdatei
2. **Generator-Funktion definieren** für C++ oder Arduino-Code-Generierung
3. **Toolbox aktualisieren** um den Block unter der Display-Kategorie anzuzeigen
4. **Tests schreiben** um sicherzustellen, dass der generierte Code korrekt ist

## Block-Kategorie
- **Kategorie**: Display
- **Farbe**: Cyan/Blau (RGB: 64, 168, 184 oder Ähnlich)
- **Symbol**: Kleine Rechteck-Form

## Verwandte Blöcke
- `display` - Text auf Display anzeigen
- `clearDisplay` - Display löschen
- `drawPixel` - Einzelnes Pixel zeichnen
- `drawBitmap` - Bitmap auf Display zeichnen
