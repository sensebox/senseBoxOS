# displayBitmap Command Documentation

## Übersicht

Der Befehl `displayBitmap(bitmapString)` ermöglicht es, ein Muster aus gefüllten Rechtecken auf das Display zu zeichnen. Die Bitmap wird als String von 64 Zeichen definiert, wobei jedes Zeichen entweder '0' (nicht zeichnen) oder '1' (Rechteck zeichnen) ist.

## Format

```
displayBitmap("bitmapstring")
```

Wobei `bitmapstring` genau **64 Zeichen** lang sein muss (0 oder 1).

## Grid-Layout

Die Bitmap ist ein **8×8 Grid** mit festen Dimensionen:
- Jede Zelle im Grid ist **16×8 Pixel** groß
- Das Display ist **128×64 Pixel** groß
- Das ergibt genau ein 8×8 Grid auf dem Display

### Position-Berechnung

Für Position `i` in der Bitmap-Zeichenkette:

```
row = i / 8          (Ganzzahldivision)
col = i % 8          (Modulo)
x = col * 16
y = row * 8
```

### Beispiele für Position → Koordinaten

| String-Pos | Zeichen | Row | Col | X | Y |
|------------|---------|-----|-----|---|---|
| 0          | [0]     | 0   | 0   | 0 | 0 |
| 1          | [1]     | 0   | 1   | 16| 0 |
| 2          | [2]     | 0   | 2   | 32| 0 |
| 7          | [7]     | 0   | 7   | 112| 0 |
| 8          | [8]     | 1   | 0   | 0 | 8 |
| 9          | [9]     | 1   | 1   | 16| 8 |
| 16         | [16]    | 2   | 0   | 0 | 16|
| 63         | [63]    | 7   | 7   | 112| 56|

## Beispiele

### Beispiel 1: Horizontale Linie

Erste Reihe komplett ausfüllen:

```
displayBitmap("1111111100000000000000000000000000000000000000000000000000000000")
```

Ergebnis: Eine horizontale weiße Linie über die gesamte Breite des Displays (oben).

### Beispiel 2: Vertikale Linie

Erste Spalte ausfüllen:

```
displayBitmap("1000000010000000100000001000000010000000100000001000000010000000")
```

Ergebnis: Eine vertikale weiße Linie über die gesamte Höhe des Displays (links).

### Beispiel 3: Diagonale

```
displayBitmap("1000000001000000001000000001000000001000000001000000001000000001")
```

Ergebnis: Eine diagonale Linie von oben-links nach unten-rechts.

### Beispiel 4: Rahmen

```
displayBitmap("1111111110000001100000011000000110000001100000011111111100000000")
```

Ergebnis: Ein Rahmen um die oberen und unteren Kanten sowie die Seitenkanten.

### Beispiel 5: Smiley-Gesicht

```
displayBitmap("0111111100100000101000001010000010101111101000000010000001111111")
```

Ergebnis: Eine smiley-ähnliche Figur.

## Verwendung im Blockly-Code

```
clearDisplay()
displayBitmap("1000000001000000001000000001010000000000000000000000000000000000")
```

Dies zeichnet zwei vertikale Linien und ein paar Punkte.

## Interne Funktionsweise

Die Funktion `displayBitmap()`:

1. Validiert, dass die Zeichenkette genau 64 Zeichen lang ist
2. Iteriert durch jeden Character der Zeichenkette
3. Für jede '1' wird die entsprechende Position (row, col) berechnet
4. Ruft `displayPrintRect(x, y)` auf, um ein 16×8 Pixel-Rechteck zu zeichnen
5. Aktualisiert das Display mit `oled.display()`

Logging-Ausgabe (Beispiel):

```
[DISPLAYBITMAP] Processing bitmap string (64 chars): 1000000001000000...
[DISPLAYBITMAP] Position 0 -> Row: 0, Col: 0 -> X: 0, Y: 0
[DISPLAYBITMAP] Position 9 -> Row: 1, Col: 1 -> X: 16, Y: 8
...
[DISPLAYBITMAP] Bitmap drawn and display refreshed
```

## Fehlerbehandlung

Wenn die Zeichenkette nicht genau 64 Zeichen lang ist, gibt die Funktion eine Fehlermeldung aus:

```
[DISPLAYBITMAP] Error: Bitmap string must be exactly 64 characters, got 32
```

## Blockly Block

Für die Blockly-Integration kann ein neuer Block erstellt werden:

```xml
<block type="display_bitmap">
  <value name="BITMAP">
    <shadow type="text">
      <field name="TEXT">0000000000000000000000000000000000000000000000000000000000000000</field>
    </shadow>
  </value>
</block>
```

Blockly JavaScript Definition:

```javascript
Blockly.Blocks['display_bitmap'] = {
  init: function() {
    this.appendValueInput('BITMAP')
        .setCheck('String')
        .appendField('Display Bitmap:');
    this.setPreviousStatement(true, null);
    this.setNextStatement(true, null);
    this.setColour('#40B0D0');
    this.setTooltip('Draws a bitmap pattern (64 char string of 0s and 1s)');
  }
};

Blockly.Arduino['display_bitmap'] = function(block) {
  var bitmap = Blockly.Arduino.valueToCode(block, 'BITMAP', 
               Blockly.Arduino.ORDER_ATOMIC);
  var code = 'displayBitmap(' + bitmap + ');\n';
  return code;
};
```

## Performance-Hinweise

- Jede '1' ruft `displayPrintRect()` auf, was eine Rechteck-Zeichnung ist
- Das Display wird nach allen Zeichnungen mit `oled.display()` aktualisiert
- Für 64 '1'en werden 64 Rechtecke gezeichnet
- Die Funktion gibt ausführliches Logging aus - für Production kann dies deaktiviert werden

## Erweiterungsmöglichkeiten

Zukünftig könnte die Funktion erweitert werden um:

1. **Verschiedene Größen**: Parameter für die Größe der Rechtecke
2. **Verschiedene Farben**: Parameter für Farbe (schwarz/weiß oder RGB)
3. **Verschiedene Grids**: Parameter für unterschiedliche Grid-Größen
4. **Animation**: Mehrere Bitmaps in Sequenz mit Verzögerung zeichnen
