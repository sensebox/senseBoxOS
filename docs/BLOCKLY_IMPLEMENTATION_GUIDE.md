# Blockly-Generierung für displayPrintRect

## Kurzbeschreibung
Die Blockly-Generierung ermöglicht es visuellen Programmierer, den neuen `displayPrintRect(x, y)` Befehl zu verwenden, ohne Code schreiben zu müssen.

## Befehlsformat
```
displayPrintRect(x, y)
```

Wobei:
- `x`: X-Koordinate des Rechtecks (0-112, da das Rechteck 16px breit ist)
- `y`: Y-Koordinate des Rechtecks (0-56, da das Rechteck 8px hoch ist)

Das Rechteck hat eine **feste Größe von 16×8 Pixeln** und ist immer **gefüllt** (weiß).

## Blockly Block - Kategorisierung

### Platzierung
- **Kategorie**: Display (oder Display Output)
- **Farbe**: Blauton (ähnlich wie andere Display-Blöcke: `drawPixel`, `display`, etc.)
- **Form**: Statement Block (mit Eingangsverbindung oben und unten)

### Eingabeparameter
| Parameter | Typ | Standard | Wertebereich |
|-----------|-----|---------|-------------|
| X | Number | 0 | 0-112 |
| Y | Number | 0 | 0-56 |

## Blockly Definition (XML-Format)

```xml
<block type="display_print_rect">
  <field name="TYPE">displayPrintRect</field>
  <comment pinned="false">Draws a filled 16x8 pixel rectangle at the specified position</comment>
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

## Blockly Block-Definition (JavaScript)

Füge diesen Code in die Blockly-Definitionsdatei ein:

```javascript
Blockly.Blocks['display_print_rect'] = {
  init: function() {
    this.appendValueInput('X')
        .setCheck('Number')
        .appendField('Display Rectangle at X:');
    
    this.appendValueInput('Y')
        .setCheck('Number')
        .appendField('Y:');
    
    this.setInputsInline(true);
    this.setPreviousStatement(true, null);
    this.setNextStatement(true, null);
    
    // Farbe sollte ähnlich wie andere Display-Blöcke sein (z.B. #40B0D0)
    this.setColour('#40B0D0');
    
    this.setTooltip('Draws a filled 16×8 pixel rectangle at position (X, Y)');
    this.setHelpUrl('');
  }
};
```

## Code-Generator-Definition

### Für Arduino/C++ Generierung:

```javascript
Blockly.Arduino['display_print_rect'] = function(block) {
  var x = Blockly.Arduino.valueToCode(block, 'X', 
          Blockly.Arduino.ORDER_ATOMIC);
  var y = Blockly.Arduino.valueToCode(block, 'Y', 
          Blockly.Arduino.ORDER_ATOMIC);
  
  var code = 'displayPrintRect(' + x + ', ' + y + ');\n';
  return code;
};
```

### Für Pseudocode/Interpreter-Generierung:

```javascript
Blockly.Interpreter['display_print_rect'] = function(block) {
  var x = Blockly.Interpreter.valueToCode(block, 'X', 
          Blockly.Interpreter.ORDER_ATOMIC);
  var y = Blockly.Interpreter.valueToCode(block, 'Y', 
          Blockly.Interpreter.ORDER_ATOMIC);
  
  var code = 'displayPrintRect(' + x + ', ' + y + ');\n';
  return code;
};
```

## Toolbox-Konfiguration

Füge den Block zur Display-Kategorie in der Toolbox hinzu:

```xml
<category name="Display" colour="#40B0D0">
  <!-- Andere Display-Blöcke -->
  <block type="display"></block>
  <block type="clear_display"></block>
  <block type="draw_pixel"></block>
  
  <!-- Neuer Block -->
  <block type="display_print_rect">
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
  
  <block type="draw_bitmap"></block>
</category>
```

## Beispiele - Generierter Code

### Beispiel 1: Zwei Rechtecke nebeneinander
**Blockly-Anordnung:**
- Display Rectangle at X: 0, Y: 0
- Display Rectangle at X: 17, Y: 0

**Generierter Code:**
```cpp
displayPrintRect(0, 0);
displayPrintRect(17, 0);
```

### Beispiel 2: Rechtecke mit Variablen
**Blockly-Anordnung:**
- set x to 0
- Display Rectangle at X: x, Y: 0
- set x to 17
- Display Rectangle at X: x, Y: 0

**Generierter Code:**
```cpp
x = 0;
displayPrintRect(x, 0);
x = 17;
displayPrintRect(x, 0);
```

### Beispiel 3: Raster von Rechtecken (mit Loop)
**Blockly-Anordnung:**
- repeat 8 times
  - Display Rectangle at X: 0, Y: index * 8

**Generierter Code:**
```cpp
for(i = 0; i < 8; i++) {
  displayPrintRect(0, i * 8);
}
```

## Validierung und Fehlerbehandlung

Der Block sollte folgende Validierungen durchführen:

1. **X-Koordinate**: Warnung wenn X > 112 (da Rechteck 16px breit ist)
2. **Y-Koordinate**: Warnung wenn Y > 56 (da Rechteck 8px hoch ist)
3. **Datentypen**: Beide Eingaben müssen Zahlen sein

Optional können diese Validierungen im Block-Initialisierer oder Validator implementiert werden:

```javascript
// Validator hinzufügen (optional)
this.setOnChange(function(changeEvent) {
  var xInput = this.getInputTargetBlock('X');
  var yInput = this.getInputTargetBlock('Y');
  
  // Validierungslogik hier
});
```

## Integration mit senseBox Blockly Editor

1. Kopiere die Block-Definition und den Generator-Code in die jeweiligen Dateien
2. Aktualisiere die Toolbox-Konfiguration
3. Teste mit verschiedenen Eingabewerten
4. Verifiziere, dass der generierte Code korrekt in den Interpreter übernommen wird

## Verwandte Blöcke

- **Display**: Text auf Display anzeigen
- **Clear Display**: Display löschen
- **Draw Pixel**: Einzelnes Pixel an Position (x, y) zeichnen
- **Draw Bitmap**: Bitmap an Position (x, y) zeichnen
- **Display Matrix**: 8×8 Grid auf Display zeichnen
