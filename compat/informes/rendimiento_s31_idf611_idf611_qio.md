# Rendimiento en placa: s31, idf611 frente a idf611_qio

- idf611: 2026-12-08 12:36, [   51] === boot ESP32-S31 === | [  346] boot: imagen de DOS nucleos
- idf611_qio: 2026-12-08 14:07, [   51] === boot ESP32-S31 === | [  395] boot: imagen de DOS nucleos
- cada programa, 2 veces; los tiempos son la media; «idf611 → idf611_qio» y el cambio (negativo = idf611_qio más rápido)

| programa | lo que mide | idf611 | idf611_qio | cambio |
|---|---|---|---|---|
| arraybench | bubbleSort( #  elems)    no-native: # s   sum = # | 412.0 ms | 404.0 ms | -2 % |
| arraybench | bubbleSortNative( #  elems)  native: # s   sum = # | 412.0 ms | 403.5 ms | -2 % |
| arraybench | **el RUN entero** | 834 ms | 816 ms | -2 % |
| fibobench | fibo(#)*#      no-native: # s  total = # | 14805.0 ms | 14571.0 ms | -2 % |
| fibobench | fiboNative(#)*#    native: # s  total = # | 14810.5 ms | 14559.0 ms | -2 % |
| fibobench | **el RUN entero** | 29620 ms | 29133 ms | -2 % |
| floatbench | piLeibniz( # )    no-native: # s   π ≈ # | 1676.5 ms | 1620.5 ms | -3 % |
| floatbench | piLeibnizNative( # )  native: # s   π ≈ # | 1678.0 ms | 1621.5 ms | -3 % |
| floatbench | **el RUN entero** | 3358 ms | 3246 ms | -3 % |
| intbench | intOps(#) x #         no-native: # s  result = # | 811.0 ms | 801.0 ms | -1 % |
| intbench | intOpsNative(#) x #        native: # s  result = # | 812.0 ms | 802.5 ms | -1 % |
| intbench | **el RUN entero** | 1628 ms | 1606 ms | -1 % |
| sortbench | bubble    no-native: # s   a[#..#]= # # # | 928.0 ms | 901.0 ms | -3 % |
| sortbench | bubble       native: # s   a[#..#]= # # # | 927.0 ms | 900.0 ms | -3 % |
| sortbench | insertion no-native: # s   a[#..#]= # # # | 515.5 ms | 500.5 ms | -3 % |
| sortbench | insertion    native: # s   a[#..#]= # # # | 513.0 ms | 498.0 ms | -3 % |
| sortbench | selection no-native: # s   a[#..#]= # # # | 382.5 ms | 373.0 ms | -2 % |
| sortbench | selection    native: # s   a[#..#]= # # # | 383.0 ms | 373.0 ms | -3 % |
| sortbench | **el RUN entero** | 3666 ms | 3562 ms | -3 % |
| stringbench | strScan       x #   no-native: # s  result = # | 110749.5 ms | 110088.5 ms | -1 % |
| stringbench | strScanNative x #      native: # s  result = # | 110891.0 ms | 110131.0 ms | -1 % |
| stringbench | **el RUN entero** | 221644 ms | 220223 ms | -1 % |
| sumbench | sumArray( # ) x #       no-native: # s   sum = # | 1589.0 ms | 1549.5 ms | -2 % |
| sumbench | sumArrayNative( # ) x #     native: # s   sum = # | 1587.0 ms | 1548.0 ms | -2 % |
| sumbench | timedSumNative self-measured: # s | 1587.0 ms | 1548.0 ms | -2 % |
| sumbench | **el RUN entero** | 4800 ms | 4680 ms | -3 % |
| Bench | fib(#) interp =  #  in  #  ms | 5665.5 ms | 5576.0 ms | -2 % |
| Bench | fib(#) AOT    =  #  in  #  ms | 5666.0 ms | 5569.5 ms | -2 % |
| Bench | **el RUN entero** | 11336 ms | 11148 ms | -2 % |
| AllocBench | RESULTADO asignaciones:  # ; vivos:  # ; tiempo:  #  ms; vueltas:  # | 2795.5 ms | 2009.0 ms | -28 % |
| AllocBench | **el RUN entero** | 2824 ms | 2030 ms | -28 % |
| PrintBench | RESULTADO sin print:  #  ms; con print:  #  ms; lineas:  # ; suma:  # | 10.0 ms | 9.5 ms | -5 % |
| PrintBench | **el RUN entero** | 20927 ms | 20926 ms | -0 % |
| VivoLargo | vivo  # :  #  ms | 961.5 ms | 950.5 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 1926.5 ms | 1907.0 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 2890.0 ms | 2856.0 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 3859.5 ms | 3809.0 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 4830.0 ms | 4757.5 ms | -2 % |
| VivoLargo | vivo  # :  #  ms | 5799.0 ms | 5708.5 ms | -2 % |
| VivoLargo | vivo  # :  #  ms | 6767.5 ms | 6665.0 ms | -2 % |
| VivoLargo | vivo  # :  #  ms | 7733.5 ms | 7617.5 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 8699.0 ms | 8573.0 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 9667.5 ms | 9528.5 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 10635.0 ms | 10485.0 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 11600.5 ms | 11435.5 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 12566.0 ms | 12391.5 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 13533.5 ms | 13350.0 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 14500.0 ms | 14307.5 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 15469.0 ms | 15256.5 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 16432.5 ms | 16213.0 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 17395.5 ms | 17164.0 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 18363.0 ms | 18116.5 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 19330.0 ms | 19067.5 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 20296.0 ms | 20022.0 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 21257.0 ms | 20980.0 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 22221.5 ms | 21932.5 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 23186.5 ms | 22889.5 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 24156.5 ms | 23844.5 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 25125.0 ms | 24799.5 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 26094.5 ms | 25760.5 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 27064.0 ms | 26717.5 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 28035.0 ms | 27671.0 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 29000.5 ms | 28631.0 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 29971.0 ms | 29592.0 ms | -1 % |
| VivoLargo | **el RUN entero** | 30003 ms | 30002 ms | -0 % |
| BenchMem | secuencial  #  lecturas =  #  ms  (suma  # ) | 3761.0 ms | 3654.0 ms | -3 % |
| BenchMem | disperso    #  lecturas =  #  ms  (suma  # ) | 4062.5 ms | 3948.5 ms | -3 % |
| BenchMem | **el RUN entero** | 8016 ms | 7788 ms | -3 % |
