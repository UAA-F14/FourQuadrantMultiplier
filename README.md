# Four Quadrant Multiplier

Four Quadrant Multiplier is a project that implements a four-quadrant multiplier circuit using operational amplifiers. The design allows for the multiplication of two input signals, producing an output that can be used in various applications such as signal processing and modulation

# Output Single Ended


asdasdsadsad

<table>
  <tr>
    <th align="center">Schematic Render</th>
    <th align="center">PCB 3D Render</th>
    <th align="center">Top Copper</th>
  </tr>
  <tr>
    <td align="center">
      <img src="design/Output_SE/exports/Output_SE_schematic.png" width="280" alt="KiCad schematic">
    </td>
    <td align="center">
      <img src="design/Output_SE/exports/Output_SE_3D.png" width="280" alt="KiCad PCB 3D render">
    </td>
    <td align="center">
      <img src="design/Output_SE/exports/Output_SE_top.svg" width="280" alt="Top copper routing">
    </td>
  </tr>
</table>

# Output Differential


<table>
  <tr>
    <th align="center">Schematic Render</th>
    <th align="center">PCB 3D Render</th>
    <th align="center">Top Copper</th>
  </tr>
  <tr>
    <td align="center">
      <img src="design/Output_Diff/exports/Output_Diff_schematic.png" width="280" alt="KiCad schematic">
    </td>
    <td align="center">
      <img src="design/Output_Diff/exports/Output_Diff_3D.png" width="280" alt="KiCad PCB 3D render">
    </td>
    <td align="center">
      <img src="design/Output_Diff/exports/Output_Diff_top.svg" width="280" alt="Top copper routing">
    </td>
  </tr>
</table>


## Directory structure
```
├── design
│   ├── KicadLib
│   ├── Output_Diff
│   │   ├── exports
│   │   │   ├── Output_Diff_3D.png
│   │   │   ├── Output_Diff_schematic.pdf
│   │   ├── Output_Diff.kicad_pcb
│   │   ├── Output_Diff.kicad_pro
│   │   ├── Output_Diff.kicad_sch
│   ├── Output_SE
│   │   ├── exports
│   │   │   ├── Output_SE_3D.png
│   │   │   ├── Output_SE_schematic.pdf
│   │   ├── Output_SE.kicad_pcb
│   │   ├── Output_SE.kicad_pro
│   │   ├── Output_SE.kicad_sch
│   └── Xport.py
├── doc
├── README.md
└── src


```
- `Output_SE.kicad_sch` / `.kicad_pcb` / `.kicad_pro` — KiCad design for single-ended output
- `Output_Diff.kicad_sch` / `.kicad_pcb` / `.kicad_pro` — KiCad design for differential output
- `Xport.py` — Python script for exporting KiCad files to images and PDFs


## Credit
Built as coursework with 
- [Das Reyes (DasReyxr)](https://github.com/DasReyxr) 
- [Kevin Lara (Gyonyu)](https://github.com/Gyonyu) 
- [Iker Garcia (IKGB105)](https://github.com/IKGB105)


## Template
```
mkdir code design doc scripts sim src
```

```
tree >> README.md
```
