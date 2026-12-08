# Rendimiento en placa: s31, idf61 frente a idf611

- idf61: 2026-12-08 12:05, [   51] === boot ESP32-S31 === | [  367] boot: imagen de DOS nucleos
- idf611: 2026-12-08 12:36, [   51] === boot ESP32-S31 === | [  346] boot: imagen de DOS nucleos
- cada programa, 2 veces; los tiempos son la media; «idf61 → idf611» y el cambio (negativo = idf611 más rápido)

| programa | lo que mide | idf61 | idf611 | cambio |
|---|---|---|---|---|
| arraybench | bubbleSort( #  elems)    no-native: # s   sum = # | 590.5 ms | 412.0 ms | -30 % |
| arraybench | bubbleSortNative( #  elems)  native: # s   sum = # | 589.5 ms | 412.0 ms | -30 % |
| arraybench | **el RUN entero** | 1192 ms | 834 ms | -30 % |
| fibobench | fibo(#)*#      no-native: # s  total = # | 21378.0 ms | 14805.0 ms | -31 % |
| fibobench | fiboNative(#)*#    native: # s  total = # | 21360.0 ms | 14810.5 ms | -31 % |
| fibobench | **el RUN entero** | 42743 ms | 29620 ms | -31 % |
| floatbench | piLeibniz( # )    no-native: # s   π ≈ # | 2392.5 ms | 1676.5 ms | -30 % |
| floatbench | piLeibnizNative( # )  native: # s   π ≈ # | 2382.5 ms | 1678.0 ms | -30 % |
| floatbench | **el RUN entero** | 4780 ms | 3358 ms | -30 % |
| intbench | intOps(#) x #         no-native: # s  result = # | 1181.0 ms | 811.0 ms | -31 % |
| intbench | intOpsNative(#) x #        native: # s  result = # | 1179.0 ms | 812.0 ms | -31 % |
| intbench | **el RUN entero** | 2364 ms | 1628 ms | -31 % |
| sortbench | bubble    no-native: # s   a[#..#]= # # # | 1328.5 ms | 928.0 ms | -30 % |
| sortbench | bubble       native: # s   a[#..#]= # # # | 1324.0 ms | 927.0 ms | -30 % |
| sortbench | insertion no-native: # s   a[#..#]= # # # | 729.0 ms | 515.5 ms | -29 % |
| sortbench | insertion    native: # s   a[#..#]= # # # | 730.5 ms | 513.0 ms | -30 % |
| sortbench | selection no-native: # s   a[#..#]= # # # | 544.0 ms | 382.5 ms | -30 % |
| sortbench | selection    native: # s   a[#..#]= # # # | 545.5 ms | 383.0 ms | -30 % |
| sortbench | **el RUN entero** | 5223 ms | 3666 ms | -30 % |
| stringbench | strScan       x #   no-native: # s  result = # | 161916.0 ms | 110749.5 ms | -32 % |
| stringbench | strScanNative x #      native: # s  result = # | 162155.5 ms | 110891.0 ms | -32 % |
| stringbench | **el RUN entero** | 324075 ms | 221644 ms | -32 % |
| sumbench | sumArray( # ) x #       no-native: # s   sum = # | 2290.5 ms | 1589.0 ms | -31 % |
| sumbench | sumArrayNative( # ) x #     native: # s   sum = # | 2281.0 ms | 1587.0 ms | -30 % |
| sumbench | timedSumNative self-measured: # s | 2281.5 ms | 1587.0 ms | -30 % |
| sumbench | **el RUN entero** | 6904 ms | 4800 ms | -30 % |
| Bench | fib(#) interp =  #  in  #  ms | 8128.5 ms | 5665.5 ms | -30 % |
| Bench | fib(#) AOT    =  #  in  #  ms | 8119.5 ms | 5666.0 ms | -30 % |
| Bench | **el RUN entero** | 16251 ms | 11336 ms | -30 % |
| AllocBench | RESULTADO asignaciones:  # ; vivos:  # ; tiempo:  #  ms; vueltas:  # | 3093.0 ms | 2795.5 ms | -10 % |
| AllocBench | **el RUN entero** | 3121 ms | 2824 ms | -10 % |
| PrintBench | RESULTADO sin print:  #  ms; con print:  #  ms; lineas:  # ; suma:  # | 14.0 ms | 10.0 ms | -29 % |
| PrintBench | **el RUN entero** | 20931 ms | 20927 ms | -0 % |
| VivoLargo | vivo  # :  #  ms | 2388.5 ms | 961.5 ms | -60 % |
| VivoLargo | vivo  # :  #  ms | 4779.5 ms | 1926.5 ms | -60 % |
| VivoLargo | vivo  # :  #  ms | 7170.0 ms | 2890.0 ms | -60 % |
| VivoLargo | vivo  # :  #  ms | 9563.5 ms | 3859.5 ms | -60 % |
| VivoLargo | vivo  # :  #  ms | 11958.0 ms | 4830.0 ms | -60 % |
| VivoLargo | vivo  # :  #  ms | 14351.0 ms | 5799.0 ms | -60 % |
| VivoLargo | vivo  # :  #  ms | 16744.0 ms | 6767.5 ms | -60 % |
| VivoLargo | vivo  # :  #  ms | 19137.0 ms | 7733.5 ms | -60 % |
| VivoLargo | vivo  # :  #  ms | 21529.5 ms | 8699.0 ms | -60 % |
| VivoLargo | vivo  # :  #  ms | 23920.5 ms | 9667.5 ms | -60 % |
| VivoLargo | vivo  # :  #  ms | 26312.5 ms | 10635.0 ms | -60 % |
| VivoLargo | vivo  # :  #  ms | 28702.5 ms | 11600.5 ms | -60 % |
| VivoLargo | **el RUN entero** | 30004 ms | 30003 ms | -0 % |
| BenchMem | secuencial  #  lecturas =  #  ms  (suma  # ) | 5367.5 ms | 3761.0 ms | -30 % |
| BenchMem | disperso    #  lecturas =  #  ms  (suma  # ) | 5695.5 ms | 4062.5 ms | -29 % |
| BenchMem | **el RUN entero** | 11328 ms | 8016 ms | -29 % |
