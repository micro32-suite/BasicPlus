# Rendimiento en placa: esp32c5, idf611 frente a idf611_qio

- idf611: 2026-12-19 13:13, 
- idf611_qio: 2026-12-19 13:40, [   71] === boot ESP32-C5 (ensayo) === | [   71] === boot ESP32-C5 (ensayo) ===
- cada programa, 2 veces; los tiempos son la media; «idf611 → idf611_qio» y el cambio (negativo = idf611_qio más rápido)

| programa | lo que mide | idf611 | idf611_qio | cambio |
|---|---|---|---|---|
| arraybench | bubbleSort( #  elems)    no-native: # s   sum = # | 822.5 ms | 818.5 ms | -0 % |
| arraybench | bubbleSortNative( #  elems)  native: # s   sum = # | 822.5 ms | 818.5 ms | -0 % |
| arraybench | **el RUN entero** | 1670 ms | 1660 ms | -1 % |
| fibobench | fibo(#)*#      no-native: # s  total = # | 30135.5 ms | 29946.0 ms | -1 % |
| fibobench | fiboNative(#)*#    native: # s  total = # | 30128.5 ms | 29944.5 ms | -1 % |
| fibobench | **el RUN entero** | 60278 ms | 59902 ms | -1 % |
| floatbench | piLeibniz( # )    no-native: # s   π ≈ # | 3586.5 ms | 3569.0 ms | -0 % |
| floatbench | piLeibnizNative( # )  native: # s   π ≈ # | 3575.0 ms | 3554.5 ms | -1 % |
| floatbench | **el RUN entero** | 7174 ms | 7136 ms | -1 % |
| intbench | intOps(#) x #         no-native: # s  result = # | 1682.5 ms | 1665.5 ms | -1 % |
| intbench | intOpsNative(#) x #        native: # s  result = # | 1683.0 ms | 1667.0 ms | -1 % |
| intbench | **el RUN entero** | 3378 ms | 3344 ms | -1 % |
| sortbench | bubble    no-native: # s   a[#..#]= # # # | 1852.0 ms | 1841.5 ms | -1 % |
| sortbench | bubble       native: # s   a[#..#]= # # # | 1851.0 ms | 1840.5 ms | -1 % |
| sortbench | insertion no-native: # s   a[#..#]= # # # | 1020.0 ms | 1012.5 ms | -1 % |
| sortbench | insertion    native: # s   a[#..#]= # # # | 1019.5 ms | 1014.0 ms | -1 % |
| sortbench | selection no-native: # s   a[#..#]= # # # | 770.5 ms | 764.5 ms | -1 % |
| sortbench | selection    native: # s   a[#..#]= # # # | 768.0 ms | 765.5 ms | -0 % |
| sortbench | **el RUN entero** | 7321 ms | 7277 ms | -1 % |
| stringbench | strScan       x #   no-native: # s  result = # | 216319.5 ms | 215147.5 ms | -1 % |
| stringbench | strScanNative x #      native: # s  result = # | 216802.5 ms | 215637.0 ms | -1 % |
| stringbench | **el RUN entero** | 433136 ms | 430797 ms | -1 % |
| sumbench | sumArray( # ) x #       no-native: # s   sum = # | 3278.5 ms | 3243.0 ms | -1 % |
| sumbench | sumArrayNative( # ) x #     native: # s   sum = # | 3261.5 ms | 3233.5 ms | -1 % |
| sumbench | timedSumNative self-measured: # s | 3267.0 ms | 3235.5 ms | -1 % |
| sumbench | **el RUN entero** | 9886 ms | 9790 ms | -1 % |
| Bench | fib(#) interp =  #  in  #  ms | 11534.5 ms | 11466.0 ms | -1 % |
| Bench | fib(#) AOT    =  #  in  #  ms | 11537.0 ms | 11468.0 ms | -1 % |
| Bench | **el RUN entero** | 23085 ms | 22946 ms | -1 % |
| AllocBench | RESULTADO asignaciones:  # ; vivos:  # ; tiempo:  #  ms; vueltas:  # | 2291.0 ms | 2004.5 ms | -13 % |
| AllocBench | **el RUN entero** | 2320 ms | 2030 ms | -13 % |
| PrintBench | RESULTADO sin print:  #  ms; con print:  #  ms; lineas:  # ; suma:  # | 20.0 ms | 19.5 ms | -2 % |
| PrintBench | **el RUN entero** | 326 ms | 324 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 1780.0 ms | 1776.5 ms | -0 % |
| VivoLargo | vivo  # :  #  ms | 3565.0 ms | 3549.5 ms | -0 % |
| VivoLargo | vivo  # :  #  ms | 5345.5 ms | 5321.5 ms | -0 % |
| VivoLargo | vivo  # :  #  ms | 7129.0 ms | 7094.0 ms | -0 % |
| VivoLargo | vivo  # :  #  ms | 8912.0 ms | 8867.0 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 10693.0 ms | 10640.5 ms | -0 % |
| VivoLargo | vivo  # :  #  ms | 12477.0 ms | 12413.5 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 14260.5 ms | 14185.5 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 16040.5 ms | 15960.0 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 17820.5 ms | 17734.0 ms | -0 % |
| VivoLargo | vivo  # :  #  ms | 19603.5 ms | 19507.5 ms | -0 % |
| VivoLargo | vivo  # :  #  ms | 21384.0 ms | 21284.0 ms | -0 % |
| VivoLargo | vivo  # :  #  ms | 23169.0 ms | 23056.0 ms | -0 % |
| VivoLargo | vivo  # :  #  ms | 24949.0 ms | 24829.5 ms | -0 % |
| VivoLargo | vivo  # :  #  ms | 26730.5 ms | 26601.5 ms | -0 % |
| VivoLargo | vivo  # :  #  ms | 28510.5 ms | 28374.5 ms | -0 % |
| VivoLargo | **el RUN entero** | 30012 ms | 30011 ms | -0 % |
| BenchMem | secuencial  #  lecturas =  #  ms  (suma  # ) | 7703.5 ms | 7635.5 ms | -1 % |
| BenchMem | disperso    #  lecturas =  #  ms  (suma  # ) | 8524.0 ms | 8352.0 ms | -2 % |
| BenchMem | **el RUN entero** | 16622 ms | 16376 ms | -1 % |
