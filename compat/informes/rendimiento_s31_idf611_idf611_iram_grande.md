# Rendimiento en placa: s31, idf611 frente a idf611_iram_grande

- idf611: 2026-12-08 12:36, [   51] === boot ESP32-S31 === | [  346] boot: imagen de DOS nucleos
- idf611_iram_grande: 2026-12-08 13:37, [   51] === boot ESP32-S31 === | [  406] boot: imagen de DOS nucleos
- cada programa, 2 veces; los tiempos son la media; «idf611 → idf611_iram_grande» y el cambio (negativo = idf611_iram_grande más rápido)

| programa | lo que mide | idf611 | idf611_iram_grande | cambio |
|---|---|---|---|---|
| arraybench | bubbleSort( #  elems)    no-native: # s   sum = # | 412.0 ms | 404.0 ms | -2 % |
| arraybench | bubbleSortNative( #  elems)  native: # s   sum = # | 412.0 ms | 403.5 ms | -2 % |
| arraybench | **el RUN entero** | 834 ms | 815 ms | -2 % |
| fibobench | fibo(#)*#      no-native: # s  total = # | 14805.0 ms | 15118.0 ms | +2 % |
| fibobench | fiboNative(#)*#    native: # s  total = # | 14810.5 ms | 15117.0 ms | +2 % |
| fibobench | **el RUN entero** | 29620 ms | 30238 ms | +2 % |
| floatbench | piLeibniz( # )    no-native: # s   π ≈ # | 1676.5 ms | 1660.5 ms | -1 % |
| floatbench | piLeibnizNative( # )  native: # s   π ≈ # | 1678.0 ms | 1665.5 ms | -1 % |
| floatbench | **el RUN entero** | 3358 ms | 3328 ms | -1 % |
| intbench | intOps(#) x #         no-native: # s  result = # | 811.0 ms | 821.0 ms | +1 % |
| intbench | intOpsNative(#) x #        native: # s  result = # | 812.0 ms | 823.0 ms | +1 % |
| intbench | **el RUN entero** | 1628 ms | 1647 ms | +1 % |
| sortbench | bubble    no-native: # s   a[#..#]= # # # | 928.0 ms | 907.0 ms | -2 % |
| sortbench | bubble       native: # s   a[#..#]= # # # | 927.0 ms | 906.5 ms | -2 % |
| sortbench | insertion no-native: # s   a[#..#]= # # # | 515.5 ms | 503.5 ms | -2 % |
| sortbench | insertion    native: # s   a[#..#]= # # # | 513.0 ms | 503.0 ms | -2 % |
| sortbench | selection no-native: # s   a[#..#]= # # # | 382.5 ms | 378.0 ms | -1 % |
| sortbench | selection    native: # s   a[#..#]= # # # | 383.0 ms | 378.5 ms | -1 % |
| sortbench | **el RUN entero** | 3666 ms | 3591 ms | -2 % |
| stringbench | strScan       x #   no-native: # s  result = # | 110749.5 ms | 113423.5 ms | +2 % |
| stringbench | strScanNative x #      native: # s  result = # | 110891.0 ms | 113504.5 ms | +2 % |
| stringbench | **el RUN entero** | 221644 ms | 226930 ms | +2 % |
| sumbench | sumArray( # ) x #       no-native: # s   sum = # | 1589.0 ms | 1588.5 ms | -0 % |
| sumbench | sumArrayNative( # ) x #     native: # s   sum = # | 1587.0 ms | 1582.5 ms | -0 % |
| sumbench | timedSumNative self-measured: # s | 1587.0 ms | 1583.0 ms | -0 % |
| sumbench | **el RUN entero** | 4800 ms | 4788 ms | -0 % |
| Bench | fib(#) interp =  #  in  #  ms | 5665.5 ms | 5765.5 ms | +2 % |
| Bench | fib(#) AOT    =  #  in  #  ms | 5666.0 ms | 5765.5 ms | +2 % |
| Bench | **el RUN entero** | 11336 ms | 11534 ms | +2 % |
| AllocBench | RESULTADO asignaciones:  # ; vivos:  # ; tiempo:  #  ms; vueltas:  # | 2795.5 ms | 1013.0 ms | -64 % |
| AllocBench | **el RUN entero** | 2824 ms | 1026 ms | -64 % |
| PrintBench | RESULTADO sin print:  #  ms; con print:  #  ms; lineas:  # ; suma:  # | 10.0 ms | 9.5 ms | -5 % |
| PrintBench | **el RUN entero** | 20927 ms | 20925 ms | -0 % |
| VivoLargo | vivo  # :  #  ms | 961.5 ms | 961.0 ms | -0 % |
| VivoLargo | vivo  # :  #  ms | 1926.5 ms | 1922.5 ms | -0 % |
| VivoLargo | vivo  # :  #  ms | 2890.0 ms | 2883.0 ms | -0 % |
| VivoLargo | vivo  # :  #  ms | 3859.5 ms | 3843.5 ms | -0 % |
| VivoLargo | vivo  # :  #  ms | 4830.0 ms | 4805.0 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 5799.0 ms | 5765.5 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 6767.5 ms | 6726.5 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 7733.5 ms | 7689.5 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 8699.0 ms | 8652.0 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 9667.5 ms | 9612.5 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 10635.0 ms | 10574.0 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 11600.5 ms | 11534.5 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 12566.0 ms | 12496.0 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 13533.5 ms | 13459.0 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 14500.0 ms | 14422.0 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 15469.0 ms | 15384.0 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 16432.5 ms | 16345.0 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 17395.5 ms | 17306.0 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 18363.0 ms | 18266.5 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 19330.0 ms | 19226.5 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 20296.0 ms | 20188.0 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 21257.0 ms | 21150.5 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 22221.5 ms | 22111.0 ms | -0 % |
| VivoLargo | vivo  # :  #  ms | 23186.5 ms | 23072.0 ms | -0 % |
| VivoLargo | vivo  # :  #  ms | 24156.5 ms | 24033.5 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 25125.0 ms | 24994.0 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 26094.5 ms | 25954.0 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 27064.0 ms | 26914.5 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 28035.0 ms | 27875.5 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 29000.5 ms | 28837.5 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 29971.0 ms | 29796.5 ms | -1 % |
| VivoLargo | **el RUN entero** | 30003 ms | 30002 ms | -0 % |
| BenchMem | secuencial  #  lecturas =  #  ms  (suma  # ) | 3761.0 ms | 3729.0 ms | -1 % |
| BenchMem | disperso    #  lecturas =  #  ms  (suma  # ) | 4062.5 ms | 3989.5 ms | -2 % |
| BenchMem | **el RUN entero** | 8016 ms | 7906 ms | -1 % |
