# Rendimiento en placa: s31, idf611 frente a idf611_iram_pequeno

- idf611: 2026-12-08 12:36, [   51] === boot ESP32-S31 === | [  346] boot: imagen de DOS nucleos
- idf611_iram_pequeno: 2026-12-08 13:23, [   51] === boot ESP32-S31 === | [  396] boot: imagen de DOS nucleos
- cada programa, 2 veces; los tiempos son la media; «idf611 → idf611_iram_pequeno» y el cambio (negativo = idf611_iram_pequeno más rápido)

| programa | lo que mide | idf611 | idf611_iram_pequeno | cambio |
|---|---|---|---|---|
| arraybench | bubbleSort( #  elems)    no-native: # s   sum = # | 412.0 ms | 392.5 ms | -5 % |
| arraybench | bubbleSortNative( #  elems)  native: # s   sum = # | 412.0 ms | 393.0 ms | -5 % |
| arraybench | **el RUN entero** | 834 ms | 794 ms | -5 % |
| fibobench | fibo(#)*#      no-native: # s  total = # | 14805.0 ms | 14720.5 ms | -1 % |
| fibobench | fiboNative(#)*#    native: # s  total = # | 14810.5 ms | 14715.0 ms | -1 % |
| fibobench | **el RUN entero** | 29620 ms | 29438 ms | -1 % |
| floatbench | piLeibniz( # )    no-native: # s   π ≈ # | 1676.5 ms | 1598.5 ms | -5 % |
| floatbench | piLeibnizNative( # )  native: # s   π ≈ # | 1678.0 ms | 1604.5 ms | -4 % |
| floatbench | **el RUN entero** | 3358 ms | 3207 ms | -5 % |
| intbench | intOps(#) x #         no-native: # s  result = # | 811.0 ms | 806.0 ms | -1 % |
| intbench | intOpsNative(#) x #        native: # s  result = # | 812.0 ms | 805.0 ms | -1 % |
| intbench | **el RUN entero** | 1628 ms | 1614 ms | -1 % |
| sortbench | bubble    no-native: # s   a[#..#]= # # # | 928.0 ms | 884.0 ms | -5 % |
| sortbench | bubble       native: # s   a[#..#]= # # # | 927.0 ms | 883.0 ms | -5 % |
| sortbench | insertion no-native: # s   a[#..#]= # # # | 515.5 ms | 488.0 ms | -5 % |
| sortbench | insertion    native: # s   a[#..#]= # # # | 513.0 ms | 486.5 ms | -5 % |
| sortbench | selection no-native: # s   a[#..#]= # # # | 382.5 ms | 368.0 ms | -4 % |
| sortbench | selection    native: # s   a[#..#]= # # # | 383.0 ms | 367.5 ms | -4 % |
| sortbench | **el RUN entero** | 3666 ms | 3491 ms | -5 % |
| stringbench | strScan       x #   no-native: # s  result = # | 110749.5 ms | 109099.5 ms | -1 % |
| stringbench | strScanNative x #      native: # s  result = # | 110891.0 ms | 109369.5 ms | -1 % |
| stringbench | **el RUN entero** | 221644 ms | 218472 ms | -1 % |
| sumbench | sumArray( # ) x #       no-native: # s   sum = # | 1589.0 ms | 1535.0 ms | -3 % |
| sumbench | sumArrayNative( # ) x #     native: # s   sum = # | 1587.0 ms | 1532.0 ms | -3 % |
| sumbench | timedSumNative self-measured: # s | 1587.0 ms | 1532.0 ms | -3 % |
| sumbench | **el RUN entero** | 4800 ms | 4633 ms | -3 % |
| Bench | fib(#) interp =  #  in  #  ms | 5665.5 ms | 5632.5 ms | -1 % |
| Bench | fib(#) AOT    =  #  in  #  ms | 5666.0 ms | 5636.5 ms | -1 % |
| Bench | **el RUN entero** | 11336 ms | 11272 ms | -1 % |
| AllocBench | RESULTADO asignaciones:  # ; vivos:  # ; tiempo:  #  ms; vueltas:  # | 2795.5 ms | 991.0 ms | -65 % |
| AllocBench | **el RUN entero** | 2824 ms | 1004 ms | -64 % |
| PrintBench | RESULTADO sin print:  #  ms; con print:  #  ms; lineas:  # ; suma:  # | 10.0 ms | 9.0 ms | -10 % |
| PrintBench | **el RUN entero** | 20927 ms | 20926 ms | -0 % |
| VivoLargo | vivo  # :  #  ms | 961.5 ms | 931.0 ms | -3 % |
| VivoLargo | vivo  # :  #  ms | 1926.5 ms | 1865.5 ms | -3 % |
| VivoLargo | vivo  # :  #  ms | 2890.0 ms | 2801.5 ms | -3 % |
| VivoLargo | vivo  # :  #  ms | 3859.5 ms | 3734.5 ms | -3 % |
| VivoLargo | vivo  # :  #  ms | 4830.0 ms | 4671.5 ms | -3 % |
| VivoLargo | vivo  # :  #  ms | 5799.0 ms | 5608.0 ms | -3 % |
| VivoLargo | vivo  # :  #  ms | 6767.5 ms | 6548.0 ms | -3 % |
| VivoLargo | vivo  # :  #  ms | 7733.5 ms | 7485.5 ms | -3 % |
| VivoLargo | vivo  # :  #  ms | 8699.0 ms | 8425.5 ms | -3 % |
| VivoLargo | vivo  # :  #  ms | 9667.5 ms | 9364.5 ms | -3 % |
| VivoLargo | vivo  # :  #  ms | 10635.0 ms | 10301.5 ms | -3 % |
| VivoLargo | vivo  # :  #  ms | 11600.5 ms | 11234.5 ms | -3 % |
| VivoLargo | vivo  # :  #  ms | 12566.0 ms | 12169.5 ms | -3 % |
| VivoLargo | vivo  # :  #  ms | 13533.5 ms | 13106.0 ms | -3 % |
| VivoLargo | vivo  # :  #  ms | 14500.0 ms | 14040.5 ms | -3 % |
| VivoLargo | vivo  # :  #  ms | 15469.0 ms | 14980.5 ms | -3 % |
| VivoLargo | vivo  # :  #  ms | 16432.5 ms | 15915.0 ms | -3 % |
| VivoLargo | vivo  # :  #  ms | 17395.5 ms | 16853.5 ms | -3 % |
| VivoLargo | vivo  # :  #  ms | 18363.0 ms | 17787.5 ms | -3 % |
| VivoLargo | vivo  # :  #  ms | 19330.0 ms | 18721.0 ms | -3 % |
| VivoLargo | vivo  # :  #  ms | 20296.0 ms | 19661.0 ms | -3 % |
| VivoLargo | vivo  # :  #  ms | 21257.0 ms | 20598.5 ms | -3 % |
| VivoLargo | vivo  # :  #  ms | 22221.5 ms | 21533.0 ms | -3 % |
| VivoLargo | vivo  # :  #  ms | 23186.5 ms | 22464.5 ms | -3 % |
| VivoLargo | vivo  # :  #  ms | 24156.5 ms | 23397.5 ms | -3 % |
| VivoLargo | vivo  # :  #  ms | 25125.0 ms | 24333.0 ms | -3 % |
| VivoLargo | vivo  # :  #  ms | 26094.5 ms | 25269.0 ms | -3 % |
| VivoLargo | vivo  # :  #  ms | 27064.0 ms | 26203.5 ms | -3 % |
| VivoLargo | vivo  # :  #  ms | 28035.0 ms | 27138.0 ms | -3 % |
| VivoLargo | vivo  # :  #  ms | 29000.5 ms | 28071.5 ms | -3 % |
| VivoLargo | vivo  # :  #  ms | 29971.0 ms | 29004.0 ms | -3 % |
| VivoLargo | **el RUN entero** | 30003 ms | 30002 ms | -0 % |
| BenchMem | secuencial  #  lecturas =  #  ms  (suma  # ) | 3761.0 ms | 3602.5 ms | -4 % |
| BenchMem | disperso    #  lecturas =  #  ms  (suma  # ) | 4062.5 ms | 3894.5 ms | -4 % |
| BenchMem | **el RUN entero** | 8016 ms | 7680 ms | -4 % |
