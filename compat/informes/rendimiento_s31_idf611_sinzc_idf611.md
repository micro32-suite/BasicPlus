# Rendimiento en placa: s31, idf611_sinzc frente a idf611

- idf611_sinzc: 2026-12-08 13:09, [   51] === boot ESP32-S31 === | [  377] boot: imagen de DOS nucleos
- idf611: 2026-12-08 12:36, [   51] === boot ESP32-S31 === | [  346] boot: imagen de DOS nucleos
- cada programa, 2 veces; los tiempos son la media; «idf611_sinzc → idf611» y el cambio (negativo = idf611 más rápido)

| programa | lo que mide | idf611_sinzc | idf611 | cambio |
|---|---|---|---|---|
| arraybench | bubbleSort( #  elems)    no-native: # s   sum = # | 400.5 ms | 412.0 ms | +3 % |
| arraybench | bubbleSortNative( #  elems)  native: # s   sum = # | 400.0 ms | 412.0 ms | +3 % |
| arraybench | **el RUN entero** | 810 ms | 834 ms | +3 % |
| fibobench | fibo(#)*#      no-native: # s  total = # | 15035.5 ms | 14805.0 ms | -2 % |
| fibobench | fiboNative(#)*#    native: # s  total = # | 15035.5 ms | 14810.5 ms | -1 % |
| fibobench | **el RUN entero** | 30076 ms | 29620 ms | -2 % |
| floatbench | piLeibniz( # )    no-native: # s   π ≈ # | 1667.5 ms | 1676.5 ms | +1 % |
| floatbench | piLeibnizNative( # )  native: # s   π ≈ # | 1674.0 ms | 1678.0 ms | +0 % |
| floatbench | **el RUN entero** | 3346 ms | 3358 ms | +0 % |
| intbench | intOps(#) x #         no-native: # s  result = # | 817.0 ms | 811.0 ms | -1 % |
| intbench | intOpsNative(#) x #        native: # s  result = # | 818.0 ms | 812.0 ms | -1 % |
| intbench | **el RUN entero** | 1639 ms | 1628 ms | -1 % |
| sortbench | bubble    no-native: # s   a[#..#]= # # # | 899.5 ms | 928.0 ms | +3 % |
| sortbench | bubble       native: # s   a[#..#]= # # # | 900.0 ms | 927.0 ms | +3 % |
| sortbench | insertion no-native: # s   a[#..#]= # # # | 501.0 ms | 515.5 ms | +3 % |
| sortbench | insertion    native: # s   a[#..#]= # # # | 496.0 ms | 513.0 ms | +3 % |
| sortbench | selection no-native: # s   a[#..#]= # # # | 375.0 ms | 382.5 ms | +2 % |
| sortbench | selection    native: # s   a[#..#]= # # # | 374.5 ms | 383.0 ms | +2 % |
| sortbench | **el RUN entero** | 3562 ms | 3666 ms | +3 % |
| stringbench | strScan       x #   no-native: # s  result = # | 112010.5 ms | 110749.5 ms | -1 % |
| stringbench | strScanNative x #      native: # s  result = # | 112389.5 ms | 110891.0 ms | -1 % |
| stringbench | **el RUN entero** | 224404 ms | 221644 ms | -1 % |
| sumbench | sumArray( # ) x #       no-native: # s   sum = # | 1583.0 ms | 1589.0 ms | +0 % |
| sumbench | sumArrayNative( # ) x #     native: # s   sum = # | 1575.0 ms | 1587.0 ms | +1 % |
| sumbench | timedSumNative self-measured: # s | 1577.5 ms | 1587.0 ms | +1 % |
| sumbench | **el RUN entero** | 4771 ms | 4800 ms | +1 % |
| Bench | fib(#) interp =  #  in  #  ms | 5745.5 ms | 5665.5 ms | -1 % |
| Bench | fib(#) AOT    =  #  in  #  ms | 5746.0 ms | 5666.0 ms | -1 % |
| Bench | **el RUN entero** | 11496 ms | 11336 ms | -1 % |
| AllocBench | RESULTADO asignaciones:  # ; vivos:  # ; tiempo:  #  ms; vueltas:  # | 3401.0 ms | 2795.5 ms | -18 % |
| AllocBench | **el RUN entero** | 3427 ms | 2824 ms | -18 % |
| PrintBench | RESULTADO sin print:  #  ms; con print:  #  ms; lineas:  # ; suma:  # | 10.0 ms | 10.0 ms | +0 % |
| PrintBench | **el RUN entero** | 20926 ms | 20927 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 958.0 ms | 961.5 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 1920.5 ms | 1926.5 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 2885.5 ms | 2890.0 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 3847.0 ms | 3859.5 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 4809.0 ms | 4830.0 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 5770.5 ms | 5799.0 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 6731.0 ms | 6767.5 ms | +1 % |
| VivoLargo | vivo  # :  #  ms | 7696.5 ms | 7733.5 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 8662.0 ms | 8699.0 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 9626.0 ms | 9667.5 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 10591.0 ms | 10635.0 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 11556.0 ms | 11600.5 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 12520.5 ms | 12566.0 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 13484.5 ms | 13533.5 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 14450.0 ms | 14500.0 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 15414.0 ms | 15469.0 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 16377.5 ms | 16432.5 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 17339.5 ms | 17395.5 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 18302.0 ms | 18363.0 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 19265.5 ms | 19330.0 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 20231.5 ms | 20296.0 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 21196.0 ms | 21257.0 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 22160.5 ms | 22221.5 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 23120.5 ms | 23186.5 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 24079.5 ms | 24156.5 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 25038.0 ms | 25125.0 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 26000.5 ms | 26094.5 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 26961.0 ms | 27064.0 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 27923.0 ms | 28035.0 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 28889.0 ms | 29000.5 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 29855.0 ms | 29971.0 ms | +0 % |
| VivoLargo | **el RUN entero** | 30004 ms | 30003 ms | -0 % |
| BenchMem | secuencial  #  lecturas =  #  ms  (suma  # ) | 3718.0 ms | 3761.0 ms | +1 % |
| BenchMem | disperso    #  lecturas =  #  ms  (suma  # ) | 3981.5 ms | 4062.5 ms | +2 % |
| BenchMem | **el RUN entero** | 7886 ms | 8016 ms | +2 % |
