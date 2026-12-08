# Rendimiento en placa: s31, idf611 frente a idf611_iram_minimo

- idf611: 2026-12-08 12:36, [   51] === boot ESP32-S31 === | [  346] boot: imagen de DOS nucleos
- idf611_iram_minimo: 2026-12-08 13:51, [   51] === boot ESP32-S31 === | [  426] boot: imagen de DOS nucleos
- cada programa, 2 veces; los tiempos son la media; «idf611 → idf611_iram_minimo» y el cambio (negativo = idf611_iram_minimo más rápido)

| programa | lo que mide | idf611 | idf611_iram_minimo | cambio |
|---|---|---|---|---|
| arraybench | bubbleSort( #  elems)    no-native: # s   sum = # | 412.0 ms | 391.0 ms | -5 % |
| arraybench | bubbleSortNative( #  elems)  native: # s   sum = # | 412.0 ms | 391.5 ms | -5 % |
| arraybench | **el RUN entero** | 834 ms | 792 ms | -5 % |
| fibobench | fibo(#)*#      no-native: # s  total = # | 14805.0 ms | 14568.0 ms | -2 % |
| fibobench | fiboNative(#)*#    native: # s  total = # | 14810.5 ms | 14558.5 ms | -2 % |
| fibobench | **el RUN entero** | 29620 ms | 29130 ms | -2 % |
| floatbench | piLeibniz( # )    no-native: # s   π ≈ # | 1676.5 ms | 1600.5 ms | -5 % |
| floatbench | piLeibnizNative( # )  native: # s   π ≈ # | 1678.0 ms | 1602.0 ms | -5 % |
| floatbench | **el RUN entero** | 3358 ms | 3206 ms | -5 % |
| intbench | intOps(#) x #         no-native: # s  result = # | 811.0 ms | 797.5 ms | -2 % |
| intbench | intOpsNative(#) x #        native: # s  result = # | 812.0 ms | 798.0 ms | -2 % |
| intbench | **el RUN entero** | 1628 ms | 1598 ms | -2 % |
| sortbench | bubble    no-native: # s   a[#..#]= # # # | 928.0 ms | 881.0 ms | -5 % |
| sortbench | bubble       native: # s   a[#..#]= # # # | 927.0 ms | 881.5 ms | -5 % |
| sortbench | insertion no-native: # s   a[#..#]= # # # | 515.5 ms | 489.0 ms | -5 % |
| sortbench | insertion    native: # s   a[#..#]= # # # | 513.0 ms | 486.5 ms | -5 % |
| sortbench | selection no-native: # s   a[#..#]= # # # | 382.5 ms | 367.0 ms | -4 % |
| sortbench | selection    native: # s   a[#..#]= # # # | 383.0 ms | 367.0 ms | -4 % |
| sortbench | **el RUN entero** | 3666 ms | 3488 ms | -5 % |
| stringbench | strScan       x #   no-native: # s  result = # | 110749.5 ms | 108373.5 ms | -2 % |
| stringbench | strScanNative x #      native: # s  result = # | 110891.0 ms | 108553.5 ms | -2 % |
| stringbench | **el RUN entero** | 221644 ms | 216930 ms | -2 % |
| sumbench | sumArray( # ) x #       no-native: # s   sum = # | 1589.0 ms | 1530.0 ms | -4 % |
| sumbench | sumArrayNative( # ) x #     native: # s   sum = # | 1587.0 ms | 1527.0 ms | -4 % |
| sumbench | timedSumNative self-measured: # s | 1587.0 ms | 1528.5 ms | -4 % |
| sumbench | **el RUN entero** | 4800 ms | 4618 ms | -4 % |
| Bench | fib(#) interp =  #  in  #  ms | 5665.5 ms | 5581.0 ms | -1 % |
| Bench | fib(#) AOT    =  #  in  #  ms | 5666.0 ms | 5582.0 ms | -1 % |
| Bench | **el RUN entero** | 11336 ms | 11166 ms | -2 % |
| AllocBench | RESULTADO asignaciones:  # ; vivos:  # ; tiempo:  #  ms; vueltas:  # | 2795.5 ms | 1540.0 ms | -45 % |
| AllocBench | **el RUN entero** | 2824 ms | 1558 ms | -45 % |
| PrintBench | RESULTADO sin print:  #  ms; con print:  #  ms; lineas:  # ; suma:  # | 10.0 ms | 9.0 ms | -10 % |
| PrintBench | **el RUN entero** | 20927 ms | 20926 ms | -0 % |
| VivoLargo | vivo  # :  #  ms | 961.5 ms | 981.5 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 1926.5 ms | 1965.5 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 2890.0 ms | 2949.5 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 3859.5 ms | 3934.0 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 4830.0 ms | 4917.0 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 5799.0 ms | 5901.5 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 6767.5 ms | 6888.5 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 7733.5 ms | 7875.0 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 8699.0 ms | 8861.0 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 9667.5 ms | 9846.5 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 10635.0 ms | 10828.0 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 11600.5 ms | 11810.0 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 12566.0 ms | 12789.5 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 13533.5 ms | 13769.5 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 14500.0 ms | 14752.5 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 15469.0 ms | 15735.5 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 16432.5 ms | 16716.0 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 17395.5 ms | 17697.5 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 18363.0 ms | 18679.5 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 19330.0 ms | 19662.5 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 20296.0 ms | 20648.0 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 21257.0 ms | 21626.5 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 22221.5 ms | 22604.5 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 23186.5 ms | 23592.5 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 24156.5 ms | 24574.5 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 25125.0 ms | 25556.0 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 26094.5 ms | 26540.5 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 27064.0 ms | 27524.5 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 28035.0 ms | 28511.0 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 29000.5 ms | 29495.5 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 29971.0 ms | — | — |
| VivoLargo | **el RUN entero** | 30003 ms | 30002 ms | -0 % |
| BenchMem | secuencial  #  lecturas =  #  ms  (suma  # ) | 3761.0 ms | 3606.5 ms | -4 % |
| BenchMem | disperso    #  lecturas =  #  ms  (suma  # ) | 4062.5 ms | 3884.5 ms | -4 % |
| BenchMem | **el RUN entero** | 8016 ms | 7672 ms | -4 % |
