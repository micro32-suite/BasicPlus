# Rendimiento en placa: s31, idf611 frente a idf611_qio_minimo

- idf611: 2026-12-08 12:36, [   51] === boot ESP32-S31 === | [  346] boot: imagen de DOS nucleos
- idf611_qio_minimo: 2026-12-08 14:34, [   51] === boot ESP32-S31 === | [  335] boot: imagen de DOS nucleos
- cada programa, 2 veces; los tiempos son la media; «idf611 → idf611_qio_minimo» y el cambio (negativo = idf611_qio_minimo más rápido)

| programa | lo que mide | idf611 | idf611_qio_minimo | cambio |
|---|---|---|---|---|
| arraybench | bubbleSort( #  elems)    no-native: # s   sum = # | 412.0 ms | 392.0 ms | -5 % |
| arraybench | bubbleSortNative( #  elems)  native: # s   sum = # | 412.0 ms | 392.0 ms | -5 % |
| arraybench | **el RUN entero** | 834 ms | 792 ms | -5 % |
| fibobench | fibo(#)*#      no-native: # s  total = # | 14805.0 ms | 14568.5 ms | -2 % |
| fibobench | fiboNative(#)*#    native: # s  total = # | 14810.5 ms | 14554.0 ms | -2 % |
| fibobench | **el RUN entero** | 29620 ms | 29126 ms | -2 % |
| floatbench | piLeibniz( # )    no-native: # s   π ≈ # | 1676.5 ms | 1602.0 ms | -4 % |
| floatbench | piLeibnizNative( # )  native: # s   π ≈ # | 1678.0 ms | 1603.5 ms | -4 % |
| floatbench | **el RUN entero** | 3358 ms | 3208 ms | -4 % |
| intbench | intOps(#) x #         no-native: # s  result = # | 811.0 ms | 798.0 ms | -2 % |
| intbench | intOpsNative(#) x #        native: # s  result = # | 812.0 ms | 800.0 ms | -1 % |
| intbench | **el RUN entero** | 1628 ms | 1600 ms | -2 % |
| sortbench | bubble    no-native: # s   a[#..#]= # # # | 928.0 ms | 881.0 ms | -5 % |
| sortbench | bubble       native: # s   a[#..#]= # # # | 927.0 ms | 881.5 ms | -5 % |
| sortbench | insertion no-native: # s   a[#..#]= # # # | 515.5 ms | 488.5 ms | -5 % |
| sortbench | insertion    native: # s   a[#..#]= # # # | 513.0 ms | 487.0 ms | -5 % |
| sortbench | selection no-native: # s   a[#..#]= # # # | 382.5 ms | 367.0 ms | -4 % |
| sortbench | selection    native: # s   a[#..#]= # # # | 383.0 ms | 367.0 ms | -4 % |
| sortbench | **el RUN entero** | 3666 ms | 3486 ms | -5 % |
| stringbench | strScan       x #   no-native: # s  result = # | 110749.5 ms | 108435.0 ms | -2 % |
| stringbench | strScanNative x #      native: # s  result = # | 110891.0 ms | 108648.5 ms | -2 % |
| stringbench | **el RUN entero** | 221644 ms | 217086 ms | -2 % |
| sumbench | sumArray( # ) x #       no-native: # s   sum = # | 1589.0 ms | 1528.0 ms | -4 % |
| sumbench | sumArrayNative( # ) x #     native: # s   sum = # | 1587.0 ms | 1526.5 ms | -4 % |
| sumbench | timedSumNative self-measured: # s | 1587.0 ms | 1527.0 ms | -4 % |
| sumbench | **el RUN entero** | 4800 ms | 4615 ms | -4 % |
| Bench | fib(#) interp =  #  in  #  ms | 5665.5 ms | 5575.0 ms | -2 % |
| Bench | fib(#) AOT    =  #  in  #  ms | 5666.0 ms | 5576.0 ms | -2 % |
| Bench | **el RUN entero** | 11336 ms | 11154 ms | -2 % |
| AllocBench | RESULTADO asignaciones:  # ; vivos:  # ; tiempo:  #  ms; vueltas:  # | 2795.5 ms | 1362.0 ms | -51 % |
| AllocBench | **el RUN entero** | 2824 ms | 1378 ms | -51 % |
| PrintBench | RESULTADO sin print:  #  ms; con print:  #  ms; lineas:  # ; suma:  # | 10.0 ms | 9.0 ms | -10 % |
| PrintBench | **el RUN entero** | 20927 ms | 20926 ms | -0 % |
| VivoLargo | vivo  # :  #  ms | 961.5 ms | 963.5 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 1926.5 ms | 1934.0 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 2890.0 ms | 2899.0 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 3859.5 ms | 3863.5 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 4830.0 ms | 4828.5 ms | -0 % |
| VivoLargo | vivo  # :  #  ms | 5799.0 ms | 5792.0 ms | -0 % |
| VivoLargo | vivo  # :  #  ms | 6767.5 ms | 6759.0 ms | -0 % |
| VivoLargo | vivo  # :  #  ms | 7733.5 ms | 7725.5 ms | -0 % |
| VivoLargo | vivo  # :  #  ms | 8699.0 ms | 8694.5 ms | -0 % |
| VivoLargo | vivo  # :  #  ms | 9667.5 ms | 9666.5 ms | -0 % |
| VivoLargo | vivo  # :  #  ms | 10635.0 ms | 10634.0 ms | -0 % |
| VivoLargo | vivo  # :  #  ms | 11600.5 ms | 11600.0 ms | -0 % |
| VivoLargo | vivo  # :  #  ms | 12566.0 ms | 12566.0 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 13533.5 ms | 13533.5 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 14500.0 ms | 14501.5 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 15469.0 ms | 15461.5 ms | -0 % |
| VivoLargo | vivo  # :  #  ms | 16432.5 ms | 16431.0 ms | -0 % |
| VivoLargo | vivo  # :  #  ms | 17395.5 ms | 17403.0 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 18363.0 ms | 18372.5 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 19330.0 ms | 19337.5 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 20296.0 ms | 20304.5 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 21257.0 ms | 21274.5 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 22221.5 ms | 22246.5 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 23186.5 ms | 23216.5 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 24156.5 ms | 24185.5 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 25125.0 ms | 25156.0 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 26094.5 ms | 26123.0 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 27064.0 ms | 27095.0 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 28035.0 ms | 28065.5 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 29000.5 ms | 29031.5 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 29971.0 ms | 29988.0 ms | +0 % |
| VivoLargo | **el RUN entero** | 30003 ms | 30002 ms | -0 % |
| BenchMem | secuencial  #  lecturas =  #  ms  (suma  # ) | 3761.0 ms | 3610.0 ms | -4 % |
| BenchMem | disperso    #  lecturas =  #  ms  (suma  # ) | 4062.5 ms | 3880.5 ms | -4 % |
| BenchMem | **el RUN entero** | 8016 ms | 7672 ms | -4 % |
